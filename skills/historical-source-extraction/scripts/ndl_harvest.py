#!/usr/bin/env python3
"""Download the bibliographic data, full text with coordinates and layout text of items in the
National Diet Library's Next Digital Library (lab.ndl.go.jp).

    python3 ndl_harvest.py list --keyword 銀行総覧 --out ndl/
    python3 ndl_harvest.py download --out ndl/ --pid 986296
    python3 ndl_harvest.py all --keyword 銀行総覧 --out ndl/ --limit 5

  list      search by keyword and write manifest.csv (PID, volume, era year and Western year)
  download  for each PID: meta.json, fulltext.json.gz (text and coordinates per frame), layout.zip
  all       both

Before use, read NDL's conditions: https://lab.ndl.go.jp/service/tsugidigi/ . When checked in
December 2026 they allowed use of the API without application, except for use that is both
commercial and continuous. The OCR text was made by machine for searching and contains errors.

One request at a time, about 4 seconds apart, with longer waits after 429 or 5xx. Do not run
several copies at once. Finished items are skipped, so it can be stopped and resumed. Fetch
only the volumes you need: use --pid or --limit.

Requires: requests
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import logging
import os
import random
import re
import stat
import sys
import time
from pathlib import Path
from typing import Iterable
from urllib.parse import quote

import requests

API = "https://lab.ndl.go.jp/dl/api"
IIIF = "https://dl.ndl.go.jp/api/iiif"
VOLUME_RE = re.compile(r"(明治|大正|昭和|平成|令和)(元|\d+)年(?:\s*(\d+)月)?")
ERA_BASE = {"明治": 1867, "大正": 1911, "昭和": 1925, "平成": 1988, "令和": 2018}

DELAY = 4.0
JITTER = 1.0
TIMEOUT = 90
UA = "historical-source-extraction/0.1 (research use)"
CONN_BACKOFFS = (2, 5, 10)
HTTP_BACKOFFS = (30, 60, 120)

FIELDNAMES = [
    "pid", "title", "volume", "era", "era_year", "western_year", "month", "year_month",
    "pages", "publisher", "responsibility", "published", "publishyear", "bibId", "callNo",
    "url", "iiif_manifest", "status", "notes",
]


def make_session() -> requests.Session:
    s = requests.Session()
    s.headers.clear()
    s.headers["User-Agent"] = UA
    s.headers["Accept"] = "application/json, */*"
    s.headers["Accept-Encoding"] = "gzip, deflate"
    return s


def polite_sleep() -> None:
    time.sleep(DELAY + random.uniform(-JITTER, JITTER))


def fetch(session: requests.Session, url: str) -> requests.Response:
    if not url.startswith("https://"):
        raise ValueError(f"refusing non-HTTPS URL: {url}")
    last_exc: Exception | None = None
    for attempt in range(4):
        try:
            r = session.get(url, timeout=TIMEOUT, cookies={}, allow_redirects=True)
        except requests.RequestException as exc:
            last_exc = exc
            if attempt < 3:
                wait = CONN_BACKOFFS[min(attempt, len(CONN_BACKOFFS) - 1)]
                logging.warning("connection error on %s: %s, retry in %ss", url, exc, wait)
                time.sleep(wait)
            continue
        if r.status_code == 200:
            return r
        if r.status_code == 429 or 500 <= r.status_code < 600:
            last_exc = requests.HTTPError(f"{r.status_code} for {url}")
            if attempt < 3:
                wait = HTTP_BACKOFFS[min(attempt, len(HTTP_BACKOFFS) - 1)]
                logging.warning("HTTP %s on %s, retry in %ss", r.status_code, url, wait)
                time.sleep(wait)
            continue
        r.raise_for_status()
    raise last_exc if last_exc else RuntimeError(f"unknown failure for {url}")


def fetch_json(session: requests.Session, url: str) -> dict:
    data = fetch(session, url).json()
    if not isinstance(data, dict):
        raise RuntimeError(f"non-object response for {url}")
    return data


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)


def parse_volume(volume: str | None) -> dict[str, str]:
    volume = volume or ""
    m = VOLUME_RE.search(volume)
    if not m:
        return {"era": "", "era_year": "", "western_year": "", "month": "", "year_month": ""}
    era, ey_raw, month_raw = m.groups()
    era_year = 1 if ey_raw == "元" else int(ey_raw)
    western_year = ERA_BASE[era] + era_year
    month = int(month_raw) if month_raw else None
    year_month = f"{western_year:04d}-{month:02d}" if month else f"{western_year:04d}"
    return {
        "era": era,
        "era_year": str(era_year),
        "western_year": str(western_year),
        "month": str(month) if month else "",
        "year_month": year_month,
    }


def row_from_item(item: dict) -> dict[str, str]:
    pid = str(item.get("id") or "")
    parsed = parse_volume(item.get("volume"))
    return {
        "pid": pid,
        "title": item.get("title") or "",
        "volume": item.get("volume") or "",
        **parsed,
        "pages": str(item.get("page") or ""),
        "publisher": item.get("publisher") or "",
        "responsibility": item.get("responsibility") or "",
        "published": str(item.get("published") or ""),
        "publishyear": str(item.get("publishyear") or ""),
        "bibId": item.get("bibId") or "",
        "callNo": item.get("callNo") or "",
        "url": f"https://lab.ndl.go.jp/dl/book/{pid}",
        "iiif_manifest": f"{IIIF}/{pid}/manifest.json",
        "status": "listed",
        "notes": "",
    }


def phase_list(session: requests.Session, out: Path, keyword: str, title_re: re.Pattern) -> list[dict[str, str]]:
    rows_by_pid: dict[str, dict[str, str]] = {}
    frm = 0
    hit = None
    while True:
        url = (
            f"{API}/book/search?keyword={quote(keyword)}&searchfield=metaonly"
            f"&size=50&from={frm}&withouthighlight=true"
        )
        data = fetch_json(session, url)
        hit = int(data.get("hit") or 0)
        items = data.get("list") or []
        if not items:
            break
        for item in items:
            title = item.get("title") or ""
            if not title_re.search(title):
                continue
            row = row_from_item(item)
            if row["pid"]:
                rows_by_pid[row["pid"]] = row
        logging.info("list from=%d hit=%s collected=%d", frm, hit, len(rows_by_pid))
        frm += 50
        if frm >= hit:
            break
        polite_sleep()

    rows = sorted(
        rows_by_pid.values(),
        key=lambda r: (
            int(r["western_year"] or 9999),
            int(r["month"] or 99),
            int(r["pid"] or 0),
        ),
    )
    manifest = out / "manifest.csv"
    out.mkdir(parents=True, exist_ok=True)
    with manifest.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        w.writerows(rows)
    logging.info("wrote %d rows -> %s", len(rows), manifest)
    return rows


def read_manifest(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        sys.exit(f"missing {path}; run list first")
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_manifest(path: Path, rows: Iterable[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        for row in rows:
            w.writerow({k: row.get(k, "") for k in FIELDNAMES})


def target_rows(rows: list[dict[str, str]], pid: str | None, limit: int | None) -> list[dict[str, str]]:
    selected = rows
    if pid:
        wanted = {p.strip() for p in pid.split(",") if p.strip()}
        selected = [r for r in selected if r.get("pid") in wanted]
    if limit is not None:
        selected = selected[:limit]
    return selected


def download_one(session: requests.Session, out: Path, row: dict[str, str], overwrite: bool) -> str:
    pid = row["pid"]
    d = out / "downloads" / pid
    d.mkdir(parents=True, exist_ok=True)

    files = {
        "meta": d / "meta.json",
        "fulltext": d / "fulltext.json.gz",
        "layout": d / "layout.zip",
    }
    if all(p.exists() and p.stat().st_size > 0 for p in files.values()) and not overwrite:
        return "downloaded"

    meta = fetch_json(session, f"{API}/book/{pid}")
    atomic_write_text(files["meta"], json.dumps(meta, ensure_ascii=False, indent=1))
    polite_sleep()

    if overwrite or not files["fulltext"].exists() or files["fulltext"].stat().st_size == 0:
        fulltext = fetch_json(session, f"{API}/book/fulltext-json/{pid}")
        tmp = files["fulltext"].with_suffix(files["fulltext"].suffix + ".tmp")
        with gzip.open(tmp, "wt", encoding="utf-8") as g:
            json.dump(fulltext, g, ensure_ascii=False)
        os.replace(tmp, files["fulltext"])
        os.chmod(files["fulltext"], stat.S_IRUSR | stat.S_IWUSR)
        polite_sleep()

    if overwrite or not files["layout"].exists() or files["layout"].stat().st_size == 0:
        blob = fetch(session, f"{API}/book/layouttext/{pid}").content
        tmp = files["layout"].with_suffix(files["layout"].suffix + ".tmp")
        tmp.write_bytes(blob)
        os.replace(tmp, files["layout"])
        os.chmod(files["layout"], stat.S_IRUSR | stat.S_IWUSR)
        polite_sleep()

    return "downloaded"


def phase_download(session: requests.Session, out: Path, pid: str | None, limit: int | None, overwrite: bool) -> None:
    manifest = out / "manifest.csv"
    rows = read_manifest(manifest)
    selected = target_rows(rows, pid, limit)
    if not selected:
        sys.exit("no matching rows to download")
    errors = out / "errors.log"
    errors.touch(exist_ok=True)
    os.chmod(errors, stat.S_IRUSR | stat.S_IWUSR)

    by_pid = {r["pid"]: r for r in rows}
    for i, row in enumerate(selected, 1):
        pid0 = row["pid"]
        logging.info("download %d/%d pid=%s %s %s", i, len(selected), pid0, row.get("year_month"), row.get("volume"))
        try:
            status = download_one(session, out, row, overwrite=overwrite)
            by_pid[pid0]["status"] = status
            by_pid[pid0]["notes"] = ""
        except Exception as exc:  # noqa: BLE001
            by_pid[pid0]["status"] = "error"
            by_pid[pid0]["notes"] = f"{type(exc).__name__}: {exc}"
            with errors.open("a", encoding="utf-8") as f:
                f.write(f"download\t{pid0}\t{type(exc).__name__}\t{exc}\n")
            logging.warning("FAIL pid=%s: %s", pid0, exc)
            polite_sleep()
        write_manifest(manifest, [by_pid[r["pid"]] for r in rows])


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("phase", choices=("list", "download", "all"))
    p.add_argument("--keyword", help="search keyword; required for list/all")
    p.add_argument("--title-re", help="regex to filter result titles (default: keyword as literal substring)")
    p.add_argument("--out", default="downloads_ndl", help="output directory")
    p.add_argument("--pid", help="comma-separated PID(s) for download phase")
    p.add_argument("--limit", type=int, default=None, help="limit rows downloaded")
    p.add_argument("--overwrite", action="store_true", help="overwrite existing downloaded files")
    p.add_argument("--verbose", action="store_true")
    args = p.parse_args(argv)

    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    out = Path(args.out)
    session = make_session()

    if args.phase in ("list", "all"):
        if not args.keyword:
            p.error("--keyword is required for list/all")
        title_re = re.compile(args.title_re) if args.title_re else re.compile(re.escape(args.keyword))
        phase_list(session, out, args.keyword, title_re)
    if args.phase in ("download", "all"):
        phase_download(session, out, args.pid, args.limit, args.overwrite)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

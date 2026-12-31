#!/usr/bin/env python3
"""
Read pages with the hosted PaddleOCR-VL service (asynchronous job API) and keep the raw answer.

    export PADDLEOCR_ACCESS_TOKEN=...        # from your Baidu AI Studio account
    python3 paddle_vl.py read page1.jpg page2.jpg --out ocr/
    python3 paddle_vl.py read https://example.org/page3.jpg --name vol1_p003 --out ocr/
    python3 paddle_vl.py read page4.jpg --out ocr/ --orient      # page may be printed sideways
    python3 paddle_vl.py collect --out ocr/                      # fetch jobs that were still queued
    python3 paddle_vl.py sideways ocr/*.jsonl                    # pages probably read lying down

This sends the image, or its address, to a server run by Baidu. Do not send material you are
not allowed to pass on. `paddleocr doc_parser` reads pages on your own computer instead.

For each page: NAME.jsonl (raw answer) and NAME.md (text). The job number is written to
jobs.csv as soon as a page is accepted, so a slow queue or a closed terminal loses nothing and
no page is sent twice. To send a failed page again, delete its line from jobs.csv. The run fails if fewer results come back than pages went out.

Settings: PADDLEOCR_ACCESS_TOKEN (required), PADDLEOCR_JOB_URL and --model if the service moves
or you want another version. Limits seen in the service's guide in December 2026: 50 MB per
upload, 200 MB per address, 1000 PDF pages per job, and a daily page quota.

Requires: requests
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import os
import sys
import time
from pathlib import Path

import requests

JOB_URL = os.environ.get("PADDLEOCR_JOB_URL", "https://paddleocr.aistudio-app.com/api/v2/ocr/jobs").rstrip("/")
MODEL = "PaddleOCR-VL-1.8"
FIELDS = ["name", "source", "model", "options", "job_id"]


class ServiceError(RuntimeError):
    pass


def call(method: str, url: str, **kw) -> dict:
    token = os.environ.get("PADDLEOCR_ACCESS_TOKEN")
    if not token:
        raise SystemExit("set PADDLEOCR_ACCESS_TOKEN first")
    r = requests.request(method, url, headers={"Authorization": f"bearer {token}"}, timeout=120, **kw)
    if r.status_code != 200:
        raise ServiceError(f"HTTP {r.status_code}: {r.text[:300]}")
    body = r.json()
    if body.get("code"):
        raise ServiceError(f"code {body['code']}: {body.get('msg')}")
    return body["data"]


def submit(source: str, model: str, options: dict) -> str:
    if source.startswith(("http://", "https://")):
        return call("POST", JOB_URL, json={"fileUrl": source, "model": model, "optionalPayload": options})["jobId"]
    with open(source, "rb") as f:
        return call("POST", JOB_URL, files={"file": f},
                    data={"model": model, "optionalPayload": json.dumps(options)})["jobId"]


def jobs(out: Path) -> list[dict]:
    path = out / "jobs.csv"
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def record(out: Path, row: dict) -> None:
    path = out / "jobs.csv"
    new = not path.exists()
    with path.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def fetch(url: str) -> list[dict]:
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    # Split on "\n" only: splitlines() also breaks at U+2028 and U+0085 inside the text.
    return [json.loads(line) for line in r.content.decode("utf-8").split("\n") if line.strip()]


def pages(line: dict) -> list[dict]:
    return line["result"]["layoutParsingResults"]


def save(out: Path, row: dict, lines: list[dict]) -> None:
    text = "\n\n".join(p["markdown"]["text"] for line in lines for p in pages(line))
    if not lines or not text.strip():
        raise ServiceError("empty answer; a page that was not read is not a blank page")
    note = {k: row[k] for k in ("source", "model", "options", "job_id")}
    for suffix, content in ((".md", text), (".jsonl", "".join(
            json.dumps({**line, "_provenance": note}, ensure_ascii=False) + "\n" for line in lines))):
        tmp = out / (row["name"] + suffix + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(out / (row["name"] + suffix))


def collect(out: Path, wait: float, interval: float = 5.0) -> int:
    """Fetch every recorded job that has no result yet. Returns the number still missing."""
    todo = [r for r in jobs(out) if not (out / f"{r['name']}.jsonl").exists()]
    failed, deadline = [], time.time() + wait
    while todo:
        waiting = []
        for row in todo:
            try:
                job = call("GET", f"{JOB_URL}/{row['job_id']}")
                if job["state"] == "done":
                    save(out, row, fetch(job["resultUrl"]["jsonUrl"]))
                elif job["state"] == "failed":
                    raise ServiceError(job.get("errorMsg") or "job failed")
                else:
                    waiting.append(row)
            except (ServiceError, requests.RequestException) as err:
                failed.append(row["name"])
                print(f"{row['name']}: {err}", file=sys.stderr)
        todo = waiting
        if not todo or time.time() >= deadline:
            break
        time.sleep(interval)
    total = len(jobs(out))
    missing = len(todo) + len(failed)
    print(f"submitted {total}  results {total - missing}  still queued {len(todo)}  failed {len(failed)}")
    return missing


def sideways(path: str) -> bool:
    """For horizontally printed pages: most text boxes taller than wide means the page was read lying down."""
    tall = wide = 0
    with (gzip.open if path.endswith(".gz") else open)(path, "rt", encoding="utf-8") as f:
        for line in f:
            for page in pages(json.loads(line)):
                for b in page.get("prunedResult", {}).get("parsing_res_list", []):
                    x0, y0, x1, y1 = b["block_bbox"]
                    if b["block_label"] != "table" and len((b["block_content"] or "").strip()) >= 5:
                        tall += y1 - y0 > 2.5 * (x1 - x0)
                        wide += x1 - x0 > 2.5 * (y1 - y0)
    return tall > wide


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("read")
    r.add_argument("sources", nargs="+", help="image or PDF files, or their addresses")
    r.add_argument("--name", nargs="+", help="names for the results (default: file names without suffix)")
    r.add_argument("--out", type=Path, required=True)
    r.add_argument("--model", default=MODEL)
    r.add_argument("--orient", action="store_true", help="let the service turn pages upright first")
    r.add_argument("--wait", type=float, default=600, help="seconds to wait for results")
    c = sub.add_parser("collect")
    c.add_argument("--out", type=Path, required=True)
    c.add_argument("--wait", type=float, default=600)
    s = sub.add_parser("sideways")
    s.add_argument("results", nargs="+")
    a = ap.parse_args()

    if a.cmd == "sideways":
        found = [p for p in a.results if sideways(p)]
        print(*found, f"sideways {len(found)} / {len(a.results)}", sep="\n")
        return 0
    if a.cmd == "collect":
        return int(collect(a.out, a.wait) > 0)

    names = a.name or [Path(s.split("?")[0]).stem for s in a.sources]
    if len(names) != len(a.sources) or len(set(names)) != len(names) or any(Path(n).name != n for n in names):
        ap.error("each source needs one unique, plain name; use --name")
    a.out.mkdir(parents=True, exist_ok=True)
    options = {"useDocOrientationClassify": a.orient, "useDocUnwarping": False, "useChartRecognition": False}
    sent = {r["name"] for r in jobs(a.out)}
    rejected = 0
    for name, source in zip(names, a.sources):
        if name in sent:
            print(f"{name}: already submitted, not sent again")
            continue
        try:
            job = submit(source, a.model, options)
        except (ServiceError, OSError) as err:      # requests' errors are OSErrors too
            rejected += 1
            print(f"{name}: no job number received: {err}", file=sys.stderr)
            continue
        record(a.out, {"name": name, "source": source, "model": a.model,
                       "options": json.dumps(options), "job_id": job})
    return int(collect(a.out, a.wait) + rejected > 0)


if __name__ == "__main__":
    raise SystemExit(main())

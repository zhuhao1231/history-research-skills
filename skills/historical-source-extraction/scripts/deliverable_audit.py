#!/usr/bin/env python3
"""Check a finished table for errors that row and column totals do not show. Read-only; results
go to --out as CSV files.

    python3 deliverable_audit.py --csv table.csv --period month --value value [--series item] \
        [--group direction] [--qty quantity --unit unit] [--source source] [--prev last.csv] [--out DIR]

The table must be long: one row per series and period. --period is YYYY, YYYY-MM or YYYY-Qn;
its first four characters are taken as the year. Omit --series for a single series.

  0_coverage.csv           rows whose value is not a number, or whose key appears twice
  1_series_span.csv        first and last year, number of periods, years missing in between
  2_same_value.csv         the same value in the same period under two names
  3_cumulative.csv         years in which values only rise: running totals taken as monthly
  4_unit_price.csv         value / quantity at least 10 times off the median (series of 24+ rows)
  5_other_sources.csv      values from a secondary source far from the main source's median
  6_changed.csv            every cell that differs from the previous version

Blanks are counted, not reported: say in another column whether a blank was printed blank, not
printed, or not read. Exit code 1 if 0_coverage.csv has any row. The other files are leads to
look at on the page, not errors.

Requires: pandas
"""
import argparse, collections, itertools, math
from pathlib import Path
import pandas as pd


def cum_like(values, slack=2, ratio=4):
    """Values that (almost) only rise within a year and end far above the start: probably running totals."""
    v = [x for x in values if x == x]
    return (len(v) >= 6 and v[0] > 0 and sum(b >= a for a, b in zip(v, v[1:])) >= len(v) - 1 - slack
            and v[-1] > ratio * v[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ('csv', 'period', 'value'): ap.add_argument('--' + a, required=True)
    for a in ('series', 'group', 'qty', 'unit', 'source', 'prev'): ap.add_argument('--' + a)
    ap.add_argument('--out', default='deliverable_audit'); ap.add_argument('--min-value', type=float, default=1000)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

    def account(path):
        d = pd.read_csv(path, dtype=str, keep_default_na=False)
        raw = d[a.value].str.strip()
        num = pd.to_numeric(raw.where(raw != ''), errors='coerce')
        bad = (raw != '') & num.isna()
        key = [c for c in (a.series, a.group, a.period, a.unit) if c]
        dup = d.duplicated(key, keep=False)
        print(f'rows {len(d)}  numbers {int(num.notna().sum())} (zeros {int((num == 0).sum())})'
              f'  blank {int((raw == "").sum())}  not a number {int(bad.sum())}  repeated key {int(dup.sum())}')
        rows = d[bad | dup].copy()
        rows.insert(0, 'line', rows.index + 2)
        rows.insert(1, 'problem', ['not a number' if b else 'repeated key' for b in bad[bad | dup]])
        rows.to_csv(out / '0_coverage.csv', index=False, encoding='utf-8-sig')
        for _, r in rows.head(5).iterrows():
            print(f'  line {r["line"]} {r["problem"]}: {a.value}={r[a.value]!r}')
        return int(bad.sum()) + int(dup.sum())

    def load(path):
        d = pd.read_csv(path, dtype=str)
        t = pd.DataFrame({'series': d[a.series] if a.series else 'all', 'period': d[a.period], 'v': pd.to_numeric(d[a.value], errors='coerce'),
                          'grp': d[a.group] if a.group else '', 'q': pd.to_numeric(d[a.qty], errors='coerce') if a.qty else float('nan'),
                          'unit': d[a.unit] if a.unit else '', 'src': d[a.source] if a.source else ''})
        t = t[t.v.notna() | t.q.notna()].copy(); t['y'] = t.period.str[:4].astype(int)
        return t
    problems = account(a.csv)
    t = load(a.csv); key = ['series', 'grp']
    print(f'checks below use the {len(t)} rows with a number  series x group {t.groupby(key).ngroups}  negative {(t.v < 0).sum()}')

    # 1 spans: many series starting or ending in one year point to a change of headings; very short ones are often misfiled
    cov = t.groupby(key).agg(periods=('period', 'nunique'), first=('y', 'min'), last=('y', 'max'), years=('y', 'nunique')).reset_index()
    cov['years_missing'] = cov['last'] - cov['first'] + 1 - cov['years']
    cov.to_csv(out / '1_series_span.csv', index=False, encoding='utf-8-sig')
    print('years per series', cov['years'].describe()[['min', '25%', '50%', '75%', 'max']].round(0).to_dict())
    print(' common first years', cov['first'].value_counts().head(6).to_dict(), ' last years', cov['last'].value_counts().head(6).to_dict())

    # 2 one value under two names: one is misfiled, or one thing has two names (a parent equal to its only child is fine)
    pairs = collections.defaultdict(list)
    for (g, p, v), x in t[t.v >= a.min_value].groupby(['grp', 'period', 'v']):
        for s1, s2 in itertools.combinations(sorted(x.series.unique()), 2): pairs[(g, s1, s2)].append(p)
    pd.DataFrame([(g, s1, s2, len(m), min(m), max(m)) for (g, s1, s2), m in pairs.items() if len(m) >= 2],
                 columns=['group', 'name_a', 'name_b', 'periods', 'first', 'last']).sort_values('periods', ascending=False) \
        .to_csv(out / '2_same_value.csv', index=False, encoding='utf-8-sig')
    print('pairs of names sharing values in 2+ periods', sum(len(m) >= 2 for m in pairs.values()))

    # 3 running totals among period values
    rows = [(s, g, y, round(x.v.sum()), cum_like(x.sort_values('period').v.tolist())) for (s, g, y), x in t.groupby(key + ['y'])]
    c = pd.DataFrame(rows, columns=['series', 'group', 'year', 'year_sum', 'maybe_cumulative'])
    c.to_csv(out / '3_cumulative.csv', index=False, encoding='utf-8-sig')  # compare year_sum with printed annual figures
    print('maybe cumulative', int(c['maybe_cumulative'].sum()), '/', len(c), 'series-years; by year:', c[c['maybe_cumulative']]['year'].value_counts().sort_index().head(12).to_dict())

    # 4 unit price 10x or more off the median of the same series and unit; near 100x or 1000x is usually a scale not converted, or converted twice
    if a.qty:
        m = t[(t.q > 0) & (t.v > 0)].copy(); m['lp'] = (m.v / m.q).map(math.log10); k = key + ['unit']
        m['med'] = m.groupby(k).lp.transform('median'); m['n'] = m.groupby(k).lp.transform('size')
        o = m[(m.n >= 24) & ((m.lp - m.med).abs() >= 1) & (m.v >= a.min_value)].copy(); o['off_log10'] = (o.lp - o.med).round(2)
        o['power_of_ten'] = (o['off_log10'] - o['off_log10'].round()).abs() <= 0.15
        o.to_csv(out / '4_unit_price.csv', index=False, encoding='utf-8-sig')
        print('unit price far off', len(o), '/', len(m), ' of which about a power of ten and 100x or more', int((o['power_of_ten'] & (o['off_log10'].abs() >= 1.85)).sum()))

    # 5 secondary sources against the main source's median (misfiled fill-ins, running totals, merged digits)
    if a.source:
        main_src = t.src.fillna('').value_counts().idxmax()
        med = t[t.src.fillna('') == main_src].groupby(key).v.median().rename('main_median')
        s = t[t.src.fillna('') != main_src].join(med, on=key); s['times'] = s.v / s['main_median']
        s[(s['times'] > 20) | s['main_median'].isna()].to_csv(out / '5_other_sources.csv', index=False, encoding='utf-8-sig')
        print(f'rows not from "{main_src}" {len(s)}: over 20x {(s["times"] > 20).sum()}, series absent from the main source {s["main_median"].isna().sum()}')

    # 6 changes from the previous version: look first at years that moved as a whole
    if a.prev:
        p = load(a.prev); j = t.merge(p, on=key + ['period'], how='outer', suffixes=('', '_prev'))
        ch = j[(j.v != j.v_prev) & ~(j.v.isna() & j.v_prev.isna())].copy(); ch['y'] = ch.period.str[:4]
        ch.to_csv(out / '6_changed.csv', index=False, encoding='utf-8-sig')
        big = ch[(ch.v > 1.5 * ch.v_prev) | (ch.v < ch.v_prev / 1.5)]
        print('changed cells', len(ch), '; by more than 1.5x', len(big), 'by year:', big.y.value_counts().sort_index().head(15).to_dict())


    return 1 if problems else 0


if __name__ == '__main__':
    raise SystemExit(main())

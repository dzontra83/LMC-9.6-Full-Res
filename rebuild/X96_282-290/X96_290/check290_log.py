#!/usr/bin/env python3
"""Flag observable X96_290 GPU fallbacks/guard errors; never infer pass from missing telemetry."""
import argparse
import re
import sys
from pathlib import Path

GUARD = {-290, -291, -292, -293}
ER = re.compile(r'\bergpu=(-?\d+),(\d+),(\d+)/(\d+)')
WARM = re.compile(r'\bwarm=(-?\d+),(-?\d+)')
HOOK = re.compile(r'(?:GPU_PRIO|SABRE_QUAD) hook rc=(-?\d+)')
SPLIT = re.compile(r'\bSPLIT\b.*?\brc=(-?\d+)')

def inspect(lines, since_ms=None):
    issues, counts = [], dict(er_reports=0, er_frames=0, er_gpu_success=0,
                             nr_reports=0, hook_reports=0, warm_reports=0)
    for n, line in enumerate(lines, 1):
        if since_ms is not None:
            ts = re.match(r'^\s*(\d{13})\s', line)
            if not ts or int(ts[1]) < since_ms:
                continue
        def report(message):
            issues.append((n, message))
        m = ER.search(line)
        if m:
            rc, ms, ok, total = map(int, m.groups())
            counts['er_reports'] += 1
            counts['er_frames'] += total
            counts['er_gpu_success'] += ok
            if rc < 0 or ok != total:
                report(f'ER GPU fallback/failure: last rc={rc}; {ok}/{total} GPU successes (earlier rc may be overwritten)')
            w = WARM.search(line)
            if w:
                counts['warm_reports'] += 1
                if int(w[1]) < 0:
                    report(f'ER warm-up returned {w[1]}')
        if 'X96_242 GPU_NR rc ms strips' in line:
            counts['nr_reports'] += 1
            # dlog242 prints n(0)..n(33); n(24) is c212_gpu, the actual caller rc.
            # n(0) is x242_st[0] and may be stale when guard_nr returned early.
            tail = line.rsplit('):', 1)
            values = tail[-1].strip().split() if len(tail) == 2 else []
            if len(values) != 34 or any(not re.fullmatch(r'-?\d+', v) for v in values):
                report('NR report could not be decoded; inspect manually')
            else:
                rc = int(values[24])
                if rc < 0:
                    report(f'NR GPU caller rc={rc}; CPU fallback or partial GPU write, verify result')
        for regex in (HOOK, SPLIT):
            m = regex.search(line)
            if m:
                counts['hook_reports'] += 1
                if int(m[1]) in GUARD:
                    report(f'guard refused hook operation: rc={m[1]}')
    return counts, issues


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('log', type=Path)
    p.add_argument('--since-ms', type=int, help='Only include log timestamps at/after this Unix epoch millisecond')
    a = p.parse_args()
    with a.log.open(encoding='utf-8', errors='replace') as f:
        counts, issues = inspect(f, a.since_ms)
    print('Observed telemetry:', counts)
    for n, message in issues:
        print(f'line {n}: {message}')
    if not counts['er_frames'] or not counts['nr_reports']:
        print('INCOMPLETE COVERAGE: no ER GPU frames and/or no NR report; use real ER and high-ISO NR captures.')
    print('No reported issue is not proof of a successful capture or absence of unlogged collisions.')
    return 1 if issues else (2 if not counts['er_frames'] or not counts['nr_reports'] else 0)


if __name__ == '__main__':
    sys.exit(main())

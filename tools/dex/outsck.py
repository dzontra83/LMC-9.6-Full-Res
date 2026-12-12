#!/usr/bin/env python3
"""Check every invoke fits the method's outs size. ART rejects the whole class with "invalid argument count (N)
exceeds outsSize (M)"; tyck/refck did not check this (X96_327 failed on it). Usage: python3 outsck.py classes.dex"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dex
d = dex.Dex(sys.argv[1]); bad = 0
for i in d.code:
    (regs, ins, outs, tries), w = d.insns(i)
    for l in d.dis(i).split('\n')[1:]:
        m = re.match(r'\s*(\d+): invoke-\S+ \{([^}]*)\}', l)
        if not m: continue
        a = m.group(2).strip()
        r = [int(x) for x in re.findall(r'v(\d+)', a)]
        n = (r[1] - r[0] + 1) if '..' in a else len(r)
        # wide args count as two registers; the brace list already lists both halves for non-range invokes
        if n > outs: bad += 1; print('outs', d.mname(i)[:100], 'at', m.group(1), n, '>', outs)
print('outsck: checked %d methods, %d problems' % (len(d.code), bad))

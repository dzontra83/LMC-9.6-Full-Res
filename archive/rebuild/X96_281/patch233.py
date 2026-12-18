#!/usr/bin/env python3
"""X96_233 = X96_232 with the tele indoor band widened (helper_gen.py only).
Owner 23:57 'Still -0.2 left' (log 1eeacab6, tele indoors): the room metered 2.3e10 .. 3.6e10, inside 232's 2.5e10 .. 4e10 ramp
(-0.1 .. -0.2). Indoor 0 now reaches 4e10 (the brightest indoor reading 3.6e10 plus margin); the ramp to -0.3 ends at 6e10.
Trade-off: the darkest lit streets in the logs (3.9e10 .. 4.2e10) get ~0 instead of -0.3; 7.5e10 and up keep -0.3.
Tele (camera 5) ZSL EV offset from the viewfinder meter T = ET ns x ISO:
  T <= 2e9 (bright light / daylight)        -0.1
  2e9 .. 1e10                               ramp -0.1 -> 0
  1e10 .. 4e10 (indoor; rooms 2.3e10 .. 3.6e10)   0
  4e10 .. 6e10                              ramp 0 -> -0.3 (1.7 EV/decade x 0.22 decade/EV = loop gain 0.37)
  6e10 .. 2.5e11 (lit outdoor night; 23:25 street 7.5e10, 1.6e11) -0.3
  2.5e11 .. 7e11                            ramp -0.3 -> 0
  >= 7e11 (no light)                        0
Main camera unchanged (230). Needs gen231.py (the curve generator from patch231.py) next to it."""
import hashlib, re, sys
from pathlib import Path
from gen231 import gen
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_233' in src: sys.exit('already patched for 233')
assert hashlib.sha256(src.encode()).hexdigest().startswith('6d00070d1bbf'), 'expected the exact X96_232 helper_gen.py'
TELE = [(2e9, -0.1), (1e10, 0.0), (4e10, 0.0), (6e10, -0.3), (2.5e11, -0.3), (7e11, 0.0)]   # X96_233
m = re.search(r"    # X96_232: tele curve[^\n]*\n    a = A\(\); a\.raw\(0x86 \| 0 << 8 \| 6 << 12\)[^\n]*\n(?:    [^\n]*evt231[^\n]*\n)+", src); assert m and 'code_evt231' in m.group(0) and 'code_ev230' not in m.group(0), 'evt231 block'
src = src[:m.start()] + "    # X96_233: tele curve -0.1 bright light, 0 indoor (to 4e10), -0.3 lit outdoor night (from 6e10), 0 no light\n" + gen('evt231', TELE) + src[m.end():]
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

#!/usr/bin/env python3
"""X96_234 = X96_233 with a main-camera indoor level (helper_gen.py only).
Owner 00:08 (main GR1 00:05:27, lamp-lit living room, got 230's lit-night -0.7, EXIF -0.67): 'This picture has to be
-0.5'. Its shot exposure was 13.6 ms x ISO 264 = 3.6e9; the viewfinder meter runs ~1.5-2x the ZSL plan (slider test:
plan 1.1e10 vs viewfinder 2.0e10), so the room metered about 5e9 .. 7e9.
Main camera (3) ZSL EV offset from the viewfinder meter T = ET ns x ISO:
  T <= 1e9 (daylight)                           -0.2
  1e9 .. 2.5e9                                  ramp -0.2 -> -0.5
  2.5e9 .. 9e9 (indoor; this room ~5e9 .. 7e9)  -0.5
  9e9 .. 1.2e10                                 ramp -0.5 -> -0.7 (1.6 EV/decade x 0.22 = loop gain 0.35)
  1.2e10 .. 1.2e11 (lit outdoor night; slider test 1.3e10 .. 2e10, lit street 9.8e10) -0.7
  1.2e11 .. 3.5e11                              ramp -0.7 -> 0
  >= 3.5e11 (no light)                          0
Tele unchanged (233). Needs gen231.py."""
import hashlib, re, sys
from pathlib import Path
from gen231 import gen
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_234' in src: sys.exit('already patched for 234')
assert hashlib.sha256(src.encode()).hexdigest().startswith('887f2e10e5d0'), 'expected the exact X96_233 helper_gen.py'
MAIN = [(1e9, -0.2), (2.5e9, -0.5), (9e9, -0.5), (1.2e10, -0.7), (1.2e11, -0.7), (3.5e11, 0.0)]   # X96_234
m = re.search(r"(    # X96_230 / X96_231: ZSL EV offset curves[^\n]*\n)(    a = A\(\); a\.raw\(0x86 \| 0 << 8 \| 6 << 12\)[^\n]*\n(?:    [^\n]*ev230[^\n]*\n)+)", src)
assert m and 'code_ev230' in m.group(2) and 'evt231' not in m.group(2), 'ev230 block'
src = src[:m.start(2)] + "    # X96_234: main curve -0.2 daylight, -0.5 indoor, -0.7 lit outdoor night, 0 no light\n" + gen('ev230', MAIN) + src[m.end(2):]
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

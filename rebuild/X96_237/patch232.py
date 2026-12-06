#!/usr/bin/env python3
"""X96_232 = X96_231 with the tele curve changed (helper_gen.py only).
Owner 23:51: 'Clear the -0.2 indoor, reset to 0....., just -0.3 on outdoor light, and -0.1 in bright light'.
Tele (camera 5) ZSL EV offset from the viewfinder meter T = ET ns x ISO:
  T <= 2e9 (bright light / daylight)        -0.1
  2e9 .. 1e10                               ramp -0.1 -> 0
  1e10 .. 2.5e10 (indoor; lamp-lit plant 2.3e10) 0
  2.5e10 .. 4e10                            ramp 0 -> -0.3
  4e10 .. 2.5e11 (lit outdoor night; streets 3.9e10 .. 1.6e11) -0.3
  2.5e11 .. 7e11                            ramp -0.3 -> 0
  >= 7e11 (no light)                        0
Main camera unchanged (230). Needs gen231.py (the curve generator from patch231.py) next to it."""
import hashlib, re, sys
from pathlib import Path
from gen231 import gen
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_232' in src: sys.exit('already patched for 232')
assert hashlib.sha256(src.encode()).hexdigest().startswith('96c63366d864'), 'expected the exact X96_231 helper_gen.py'
TELE = [(2e9, -0.1), (1e10, 0.0), (2.5e10, 0.0), (4e10, -0.3), (2.5e11, -0.3), (7e11, 0.0)]   # X96_232
m = re.search(r"    a = A\(\); a\.raw\(0x86 \| 0 << 8 \| 6 << 12\)[^\n]*\n(?:    [^\n]*evt231[^\n]*\n)+", src); assert m and 'code_evt231' in m.group(0) and 'code_ev230' not in m.group(0), 'evt231 block'
src = src[:m.start()] + "    # X96_232: tele curve -0.1 bright light, 0 indoor, -0.3 lit outdoor night, 0 no light\n" + gen('evt231', TELE) + src[m.end():]
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

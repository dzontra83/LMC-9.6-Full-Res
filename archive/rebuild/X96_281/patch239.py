#!/usr/bin/env python3
"""X96_239 = X96_238 + GCam's large off-screen draws split into short GPU jobs (helper_gen.py; native x217gl.c).
Owner 13:50 on 235: GR1 viewfinder 'still choppy while processing'. A LOW context priority only acts between GPU
jobs, and GCam's Sabre merge / guide draws on 50 MP targets are single 60-160 ms jobs. Native: GCam's glDrawArrays /
glDrawElements (+ instanced) imports are hooked; a draw into an off-screen framebuffer covering >= 2 strips (default
2 Mpx each) is issued as scissored horizontal strips with glFlush between them (same pixels, drawn once each).
glDispatchCompute is only counted. Java: gpu235() passes w(mode) bit 1 unless x96_gpusplit239_off.txt; the GR1
SABRE_QUAD line gets '| X96_239 SPLIT large= split= strips= dispatch= maxKpx= rc=' (rc 1000 + hooked draw imports:
1 DrawArrays, 2 DrawElements, 4 / 8 instanced, 16 DispatchCompute; -2 GCam lib not loaded; -101..-163 GL helper
missing)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_239' in src: sys.exit('already patched for 239')
assert hashlib.sha256(src.encode()).hexdigest().startswith('def61af3'), 'expected the exact X96_238 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, (src.count(a), a[:80]); src = src.replace(a, b)
rep("    a.L('on'); a.c16(2,21); a.inv(0x71,u217n,[2]); a.mr(2)   # previous rc\n",
    "    a.L('on')\n"
    "    # X96_239: w(mode) bit 1 = split large off-screen draws into strips (off: x96_gpusplit239_off.txt)\n"
    "    a.cs(0,S('x96_gpusplit239_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'ns239')\n"
    "    a.b21(0x38,1,'m2_239'); a.c4(1,3); a.go('ns239'); a.L('m2_239'); a.c4(1,2); a.L('ns239')\n"
    "    a.c16(2,21); a.inv(0x71,u217n,[2]); a.mr(2)   # previous rc\n")
rep("(' | X96_236 mainEdits236=',24),(' flags236=',25)):",
    "(' | X96_236 mainEdits236=',24),(' flags236=',25),(' | X96_239 SPLIT large=',26),(' split=',27),(' strips=',28),(' dispatch=',29),(' maxKpx=',30),(' rc=',31)):")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

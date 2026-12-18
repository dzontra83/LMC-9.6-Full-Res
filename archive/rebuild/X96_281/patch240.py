#!/usr/bin/env python3
"""X96_240 = X96_239 + GR1 diagnosis (helper_gen.py; native x217gl.c).
Owner 14:36 A/B: GR1's row streaks / softness come from our quad rewrite only (GR1 stock quad, GR3, ER isotropic);
the same code is isotropic on Mesa with GCam's own GLSL and the real RAW, so the phone's inputs are needed.
- sq217: s(mode) bits 4-9 from markers (restart the app; shaders compile once per start):
  16 x96_gr1guide240_off.txt (GCam's guide tensor), 32 x96_gr1merge240_off.txt (GCam's merge kernel),
  64 x96_gr1stretch240_off.txt (no edge stretch), 128 x96_gr1fit240_off.txt (no colour / green plane fit),
  256 x96_sabredump240_on.txt (save GCam's Sabre extraction / guide / merge sources to Download/x96_sabre240_*.glsl),
  512 x96_gr1r1240_on.txt (merge support 3x3, like MSL's default).
- gpu235: w(mode) bit 2 = capture GCam's Sabre draws (default; off: x96_sabrecap240_off.txt).
- sqlog217 (after every GR1 shot): 'X96_240 SABRE_CAPTURE flags=… | EXT … | GUIDE … | MERGE …' (source kind /
  defines / length / FNV hash, draws, viewport, target FBO, crop_offset, uniforms, sampler textures)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_240' in src: sys.exit('already patched for 240')
assert hashlib.sha256(src.encode()).hexdigest().startswith('f07c5852'), 'expected the exact X96_239 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, (src.count(a), a[:80]); src = src.replace(a, b)
chain = ""
for i, (name, bit) in enumerate((('x96_gr1guide240_off.txt', 16), ('x96_gr1merge240_off.txt', 32), ('x96_gr1stretch240_off.txt', 64),
                                 ('x96_gr1fit240_off.txt', 128), ('x96_sabredump240_on.txt', 256), ('x96_gr1r1240_on.txt', 512))):
    chain += (f"    a.cs(0,S('{name}')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'m240_{i}'); a.raw(0xd6|1<<8|1<<12,{bit}); a.L('m240_{i}')\n")
rep("    a.L('h236'); a.c4(2,0); a.inv(0x71,u217n,[2]); a.mr(2)   # previous install rc\n",
    "    a.L('h236')\n    # X96_240: GR1 component switches / source dump (or-int/lit16 v1)\n" + chain +
    "    a.c4(2,0); a.inv(0x71,u217n,[2]); a.mr(2)   # previous install rc\n")
rep("4 X96_236 fit gate off, 8 X96_236 half-cell off, 0 off)'",
    "4 X96_236 fit gate off, 8 X96_236 half-cell off, 16/32 X96_240 guide/merge rewrite off, 64 stretch off, 128 fit off, 256 dump sources, 512 merge 3x3, 0 off)'")
rep("    a.b21(0x38,1,'m2_239'); a.c4(1,3); a.go('ns239'); a.L('m2_239'); a.c4(1,2); a.L('ns239')\n",
    "    a.b21(0x38,1,'m2_239'); a.c4(1,3); a.go('ns239'); a.L('m2_239'); a.c4(1,2); a.L('ns239')\n"
    "    # X96_240: w(mode) bit 2 = capture GCam's Sabre draws (off: x96_sabrecap240_off.txt)\n"
    "    a.cs(0,S('x96_sabrecap240_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'nc240'); a.raw(0xde|1<<8,1|4<<8); a.L('nc240')\n")
rep("    a.L('out'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])\n    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)\n    w=a.done(); code_sqlog217=",
    "    a.L('out'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])\n"
    "    # X96_240: capture line; u(999) formats and returns its length, u(1000 + i) = chars\n"
    "    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_240 SABRE_CAPTURE ')\n"
    "    a.c16(2,999); a.inv(0x71,u217n,[2]); a.mr(3); a.c16(1,1000); a.raw(0x90|3<<8,3|1<<8)\n"
    "    a.L('c240'); a.b22(0x35,1,3,'e240'); a.inv(0x71,u217n,[1]); a.mr(2); a.raw(0x8e|2<<8|2<<12); a.inv(0x6e,g.M(SB,'append','(C)'+SB),[0,2])\n"
    "    a.raw(0xd8|1<<8,1|1<<8); a.go('c240')\n"
    "    a.L('e240'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])\n"
    "    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)\n    w=a.done(); code_sqlog217=")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

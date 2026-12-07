#!/usr/bin/env python3
"""X96_267 helper part (owner 2026-12-07 22:35, default ON, Download/x96_noiseiso267_off.txt turns it off).
Owner's two ISO series (266): the camera's noise profile that GCam gets in ZSL is the viewfinder frame's (correct at the
viewfinder ISO: S 0.25 vs measured 0.21 DN at ISO ~200), while our 50 MP frame is shot at X96ZISO (254 ISO-for-shutter
swap, 209 cap, manual ISO). Real S grows with ISO, O with ISO^2. nzw267(D w, I sq)D: w x r (sq=0) or w x r^2 (sq=1),
r = max(frame ISO, 100) / max(viewfinder ISO at the shot (X96SVISO212, else X96VISO), 100), clamped to 0.25..4; marker
or missing ISO -> w unchanged; logged once per shot (X96NR267). Applied in the ZSL branches only (154 multipliers on top,
and the 211 dark-ZSL stock branch); HDR+e frames use GCam's plan on both sides, unchanged."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_267' in src: sys.exit('already patched for 267')
assert hashlib.sha256(src.encode()).hexdigest().startswith('992e7793a201'), 'expected the exact X96_266 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
# nzloop: optional frame-ISO weight
rep("    def nzloop(sfx, sw, ow, msg):\n", "    nzw267 = g.M(ME, 'nzw267', '(DI)D')   # X96_267\n    def nzloop(sfx, sw, ow, msg, iso=False):\n")
rep("        a.raw(0x18 | 0 << 8, *sw); a.raw(0xcd | 8 << 8 | 0 << 12); a.inv(0x71, dblo, [8, 9]); a.mro(7)\n",
    "        a.raw(0x18 | 0 << 8, *sw)\n"
    "        if iso: a.c4(7, 0); a.inv(0x71, nzw267, [0, 1, 7]); a.mrw(0)   # X96_267: S x frame/viewfinder ISO\n"
    "        a.raw(0xcd | 8 << 8 | 0 << 12); a.inv(0x71, dblo, [8, 9]); a.mro(7)\n")
rep("        a.raw(0x18 | 0 << 8, *ow); a.raw(0xcd | 8 << 8 | 0 << 12); a.inv(0x71, dblo, [8, 9]); a.mro(10)\n",
    "        a.raw(0x18 | 0 << 8, *ow)\n"
    "        if iso: a.c4(10, 1); a.inv(0x71, nzw267, [0, 1, 10]); a.mrw(0)   # X96_267: O x (frame/viewfinder ISO)^2\n"
    "        a.raw(0xcd | 8 << 8 | 0 << 12); a.inv(0x71, dblo, [8, 9]); a.mro(10)\n")
# 211 dark-ZSL stock branch -> nzloop with weight 1.0 and the ISO correction
a0 = src.index("        a.cs(6, S('X96NL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nzr'); a.inv(0x72, mput, [5, 6, 6])\n        a.cs(0, S('X96_211 ZSL noise model stock")
a1 = src.index("        a.L('nzs211')\n", a0)
src = src[:a0] + ("        nzloop('211', (0, 0, 0, 0x3FF0), (0, 0, 0, 0x3FF0), 'X96_211 ZSL noise model stock (dark: requested ISO >= 800)', iso=True)   # X96_267\n"
                  "        a.go('nzr')\n") + src[a1:]
rep("        nzloop('154', (47186, 34078, 20971, 16344), (23593, 49807, 10485, 16332), 'X96_154 ZSL noise S x0.38 O x0.22 (experimental)')\n",
    "        nzloop('154', (47186, 34078, 20971, 16344), (23593, 49807, 10485, 16332), 'X96_154 ZSL noise S x0.38 O x0.22 (experimental)', iso=True)   # X96_267\n")
# the helper method
CODE = r'''
    # X96_267: nzw267(D w v11:v12, I sq v13)D - see patch267.py
    a=A(); a.L('t0')
    a.cs(0,S('x96_noiseiso267_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'keep')
    a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('X96ZISO')); a.inv(0x72,mget,[0,1]); a.mro(1); a.iof(2,1,tINTc); a.b21(0x38,2,'keep'); a.t21(0x1f,1,tINTc); a.inv(0x6e,ivl,[1]); a.mr(1)
    a.cs(2,S('X96SVISO212')); a.inv(0x72,mget,[0,2]); a.mro(2); a.iof(3,2,tINTc); a.b21(0x39,3,'vok')
    a.cs(2,S('X96VISO')); a.inv(0x72,mget,[0,2]); a.mro(2); a.iof(3,2,tINTc); a.b21(0x38,3,'keep')
    a.L('vok'); a.t21(0x1f,2,tINTc); a.inv(0x6e,ivl,[2]); a.mr(2)
    a.c16(3,100); a.b22(0x35,1,3,'z1'); a.raw(0x01|1<<8|3<<12); a.L('z1'); a.b22(0x35,2,3,'z2'); a.raw(0x01|2<<8|3<<12); a.L('z2')
    a.raw(0x83|4<<8|1<<12); a.raw(0x83|6<<8|2<<12); a.raw(0xce|4<<8|6<<12)          # v4:v5 = r = frame / viewfinder ISO
    a.raw(0x18|6<<8,0,0,0,0x3FD0); a.raw(0x2f|3<<8,4|6<<8); a.b21(0x3b,3,'lo'); a.raw(0x04|4<<8|6<<12); a.L('lo')    # >= 0.25
    a.raw(0x18|6<<8,0,0,0,0x4010); a.raw(0x30|3<<8,4|6<<8); a.b21(0x3d,3,'hi'); a.raw(0x04|4<<8|6<<12); a.L('hi')    # <= 4
    a.cs(3,S('X96NR267')); a.inv(0x72,mget,[0,3]); a.mro(8); a.b21(0x39,8,'nolog'); a.inv(0x72,mput,[0,3,3])
    a.t21(0x22,8,tSB); a.inv(0x70,sbi,[8]); app(a,8,9,'X96_267 ZSL noise profile follows the frame ISO: S x')
    sbd=g.M(SB,'append','(D)'+SB); a.inv(0x6e,sbd,[8,4,5]); app(a,8,9,' O x'); a.raw(0x04|6<<8|4<<12); a.raw(0xcd|6<<8|4<<12); a.inv(0x6e,sbd,[8,6,7])
    app(a,8,9,' (frame ISO '); a.inv(0x6e,sbI,[8,1]); app(a,8,9,' / viewfinder ISO '); a.inv(0x6e,sbI,[8,2]); app(a,8,9,', floor 100, clamp 0.25..4)')
    a.inv(0x6e,sbt,[8]); a.mro(8); a.inv(0x71,lg,[8])
    a.L('nolog'); a.b21(0x38,13,'mul'); a.raw(0xcd|4<<8|4<<12)                         # O: r^2
    a.L('mul'); a.raw(0xcd|11<<8|4<<12)
    a.L('keep'); a.L('t1'); a.raw(0x10|11<<8)
    a.L('h'); a.raw(0x0d|0<<8); a.raw(0x10|11<<8)
    w=a.done(); code_nzw267=(14,3,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep("    code_balET254=bal254(True); code_balISO254=bal254(False)\n", "    code_balET254=bal254(True); code_balISO254=bal254(False)\n" + CODE)
rep("('crash261','('+OBJ+')V',0x9,code_crash261),", "('crash261','('+OBJ+')V',0x9,code_crash261), ('nzw267','(DI)D',0x9,code_nzw267),")
# per-shot reset of the once-log key
rep("    for k in ('X96MB', 'X96MF', 'X96RC', 'X96NL',", "    for k in ('X96MB', 'X96MF', 'X96RC', 'X96NL', 'X96NR267',")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

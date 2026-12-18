#!/usr/bin/env python3
"""X96_226 = X96_225 + faster tele (physical ID5) AF in the dark (vf_gen.py, class X96V).
Owner 17:58: 'Ok do it' (log 2ff223ea: tele dark tap AF 1.15-1.45 s, viewfinder ~7 fps at ISO 12800 / 60-80 ms,
continuous-VIDEO AF in dark mode refocusing in 0.8-1.6 s).

Tele only (X96CAM == '5'), dark mode only (X96_136 m 1 / m 2); main and other cameras unchanged:
1) AF mode in dark mode m 1: continuous-PICTURE (4) instead of continuous-VIDEO (3) (faster scan; video AF is kept
   for the main camera). Hold (m 2, AF AUTO) unchanged. The self-heal check expects the same mode.
   x96_tele_darkpic226_off.txt = continuous-video as before.
2) Viewfinder frame-rate floor: CONTROL_AE_TARGET_FPS_RANGE lower bound raised to 12 fps (upper bound GCam's) while in
   dark mode (frames were every 120-160 ms with 60-80 ms exposure). GCam's own range is remembered with the other
   originals (5th slot) and put back by rs() when dark mode ends. Only if GCam's range is [<12, >=12].
   x96_tele_darkfps226_off.txt = GCam's range as before."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'vf_gen.py'); src = p.read_text()
if 'X96_226' in src: sys.exit('already patched for 226')
assert hashlib.sha256(src.encode()).hexdigest().startswith('1fa88d9c1a5a'), 'expected the exact 225 vf_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

# keys + helpers
rep("    rAFS, rAES, rFD, rET, rISO = (rk(n) for n in",
    "    qFPS = qk('CONTROL_AE_TARGET_FPS_RANGE'); RNG = 'Landroid/util/Range;'; CMP = 'Ljava/lang/Comparable;'   # X96_226\n"
    "    rAFS, rAES, rFD, rET, rISO = (rk(n) for n in")
# originals: 5 slots (FPS range added)
rep("    a.c4(1, 4); a.raw(0x23 | 9 << 8 | 1 << 12, tOA)\n    for i, k in enumerate((qAFM, qAEL, qAFR, qAER)):\n        sget(a, 1, k); a.inv(0x6e, bget, [6, 1]); a.mro(8); a.c4(2, i); a.raw(0x4d | 8 << 8, 9 | 2 << 8)\n",
    "    a.c4(1, 5); a.raw(0x23 | 9 << 8 | 1 << 12, tOA)   # X96_226: 5th slot = AE target FPS range\n    for i, k in enumerate((qAFM, qAEL, qAFR, qAER, qFPS)):\n        sget(a, 1, k); a.inv(0x6e, bget, [6, 1]); a.mro(8); a.c4(2, i); a.raw(0x4d | 8 << 8, 9 | 2 << 8)\n")
rep("    for i, k in enumerate((qAFM, qAEL, qAFR, qAER)):\n        a.c4(0, i); a.raw(0x46 | 1 << 8, 7 | 0 << 8); a.b21(0x38, 1, 'sk%d' % i)\n",
    "    for i, k in enumerate((qAFM, qAEL, qAFR, qAER, qFPS)):   # X96_226: FPS range back too\n"
    "        if i == 4: a.raw(0x21 | 0 << 8 | 7 << 12); a.c4(1, 5); a.b22(0x34, 0, 1, 'sk4')   # array-length >= 5 (originals from 226 pv)\n"
    "        a.c4(0, i); a.raw(0x46 | 1 << 8, 7 | 0 << 8); a.b21(0x38, 1, 'sk%d' % i)\n")

# ov: AF mode in dark m 1 from afx226 (4 tele, else 3)
rep("    ig(a, 0, 13, 'm'); a.c4(4, 2); a.c4(6, 3); a.b22(0x33, 0, 4, 'saf'); a.c4(6, 1)   # m 2 -> AUTO (hold), else VIDEO\n",
    "    ig(a, 0, 13, 'm'); a.c4(4, 2); a.inv(0x71, afx226, []); a.mr(6); a.b22(0x33, 0, 4, 'saf'); a.c4(6, 1)   # m 2 -> AUTO (hold), else VIDEO (X96_226: tele PICTURE)\n")
# ov: FPS floor (tele, dark) after the AE region
rep("    sget(a, 1, qAER); a.inv(0x6e, bset, [14, 1, 5])\n    a.L('nae')\n",
    "    sget(a, 1, qAER); a.inv(0x6e, bset, [14, 1, 5])\n    a.L('nae')\n"
    "    a.inv(0x71, tele226, []); a.mr(7); a.b21(0x38, 7, 'fpsd')   # X96_226: tele dark viewfinder >= 12 fps\n"
    "    a.cs(8, S('x96_tele_darkfps226_off.txt')); a.inv(0x71, g.M(ME, 'flag154', '(' + STR + ')Z'), [8]); a.mr(7); a.b21(0x39, 7, 'fpsd')\n"
    "    sget(a, 1, qFPS); a.inv(0x6e, bget, [14, 1]); a.mro(6); a.iof(7, 6, g.T(RNG)); a.b21(0x38, 7, 'fpsd'); a.t21(0x1f, 6, g.T(RNG))\n"
    "    a.inv(0x6e, g.M(RNG, 'getUpper', '()' + CMP), [6]); a.mro(7); a.iof(8, 7, tINT); a.b21(0x38, 8, 'fpsd'); a.t21(0x1f, 7, tINT); a.inv(0x6e, ivl, [7]); a.mr(8)\n"
    "    a.c16(9, 12); a.b22(0x34, 8, 9, 'fpsd')\n"
    "    a.inv(0x6e, g.M(RNG, 'getLower', '()' + CMP), [6]); a.mro(10); a.iof(11, 10, tINT); a.b21(0x38, 11, 'fpsd'); a.t21(0x1f, 10, tINT); a.inv(0x6e, ivl, [10]); a.mr(11); a.b22(0x35, 11, 9, 'fpsd')\n"
    "    a.inv(0x71, ivo, [9]); a.mro(10); a.t21(0x22, 12, g.T(RNG)); a.inv(0x70, g.M(RNG, '<init>', '(' + CMP + CMP + ')V'), [12, 10, 7]); a.inv(0x6e, bset, [14, 1, 12])\n"
    "    a.L('fpsd')\n")

# self-heal in vf: expected continuous mode from afx226
rep("        a.L('hou'); a.c4(14, 3); a.c4(13, 2); a.b22(0x33, 10, 13, 'hcx'); a.c4(14, 1)\n",
    "        a.L('hou'); a.inv(0x71, afx226, []); a.mr(14); a.c4(13, 2); a.b22(0x33, 10, 13, 'hcx'); a.c4(14, 1)   # X96_226\n")

# static helpers tele226() / afx226()
rep("    # ---- ov(Object builder, Object orig): v13 this, v14 builder, v15 Object[4] originals. Current overrides ----\n",
    "    # X96_226: tele226() = physical tele (X96CAM '5'); afx226() = dark continuous AF mode (4 tele, 3 otherwise)\n"
    "    a = A(); a.L('t0'); a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CAM')); a.inv(0x72, mget, [0, 1]); a.mro(0)\n"
    "    a.cs(1, S('5')); a.inv(0x6e, oeq, [1, 0]); a.mr(0); a.raw(0x0f); a.L('t1'); a.L('h'); a.c4(0, 0); a.raw(0x0f)\n"
    "    c_tele226 = (2, 0, 2, a.done(), tries(a))\n"
    "    a = A(); a.L('t0'); a.c4(0, 3); a.inv(0x71, tele226, []); a.mr(1); a.b21(0x38, 1, 'r')\n"
    "    a.cs(1, S('x96_tele_darkpic226_off.txt')); a.inv(0x71, g.M(ME, 'flag154', '(' + STR + ')Z'), [1]); a.mr(1); a.b21(0x39, 1, 'r'); a.c4(0, 4)\n"
    "    a.L('r'); a.raw(0x0f); a.L('t1'); a.L('h'); a.c4(0, 3); a.raw(0x0f)\n"
    "    c_afx226 = (2, 0, 1, a.done(), tries(a))\n"
    "    # ---- ov(Object builder, Object orig): v13 this, v14 builder, v15 Object[4] originals. Current overrides ----\n")
rep("    msm = g.M(V, 'sm', '()V')\n",
    "    msm = g.M(V, 'sm', '()V')\n    tele226 = g.M(V, 'tele226', '()Z'); afx226 = g.M(V, 'afx226', '()I')   # X96_226\n")
rep("('trace152','('+CRQ+CRS+')V',0x9,c_trace152)],",
    "('trace152','('+CRQ+CRS+')V',0x9,c_trace152), ('tele226','()Z',0x9,c_tele226), ('afx226','()I',0x9,c_afx226)],")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())

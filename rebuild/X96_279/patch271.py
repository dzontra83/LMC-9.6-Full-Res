#!/usr/bin/env python3
"""X96_271 helper part. Owner 07:12: keep the colour 'in the middle' but take the orange out of ER.
Owner's 07:04 set (270): in the shadows ER and GR3 (GCam merge 3) keep much less blue than GR1 (Sabre with our shaders):
B/G 0.38 / 0.39 vs 0.49 at luma 10-40, 0.52 vs 0.57 at 40-90, ~0.94 x GR1 above. The deficit grows toward black, i.e.
an additive offset: the signature of a too-high blue black level. Covered-lens dump (06:49, ISO 2399): black is 64.45 /
64.48 / 64.48 / 64.22. What GCam gets (SENSOR_DYNAMIC_BLACK_LEVEL of the 50 MP result, X96_192) was never logged.
1. The X96_153 JOIN line logs SENSOR_DYNAMIC_BLACK_LEVEL / SENSOR_DYNAMIC_WHITE_LEVEL of the 50 MP result and of the
   original 12 MP frame.
2. The wrapper returns SENSOR_DYNAMIC_BLACK_LEVEL = [64, 64, 64, 64] for the 50 MP frames (the measured black);
   Download/x96_black271_off.txt -> the camera's value as before."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_271' in src: sys.exit('already patched for 271')
assert hashlib.sha256(src.encode()).hexdigest().startswith('bef17d8d86ac'), 'expected the exact X96_270 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
# 2. override in the wrapper's get (v4 this, v5 key; v0..v3 free)
old = "    a.raw(0x62|0<<8,g.Fd(C153,'COLOR_CORRECTION_TRANSFORM',CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x38,1,'ccm270')   # X96_270\n"
rep(old, old.replace("    a.raw(0x62|0<<8,g.Fd(C153,'COLOR_CORRECTION_TRANSFORM'", "    a.raw(0x62|0<<8,g.Fd(C153,'COLOR_CORRECTION_TRANSFORM'") +
    "")
rep("a.L('ccm270')   # X96_270: 12 MP frame's matrix\n",
    "a.L('ccm270')   # X96_270: 12 MP frame's matrix\n"
    "    a.raw(0x62|0<<8,g.Fd(C153,'SENSOR_DYNAMIC_BLACK_LEVEL',CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x38,1,'bl271')   # X96_271\n"
    "    a.cs(0,S('x96_black271_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'bl271')\n"
    "    a.c4(1,4); a.raw(0x23|0<<8|1<<12,g.T('[F')); a.raw(0x15|2<<8,0x4280)   # new float[4]; v2 = 64.0f\n"
    "    for i_ in range(4): a.c4(3,i_); a.raw(0x4b|2<<8,0|3<<8)   # aput v2, v0[v3]\n"
    "    a.raw(0x11|0<<8)   # return [64, 64, 64, 64]\n"
    "    a.L('bl271')\n")
# 1. JOIN log
old = "    for key in ('SENSOR_EXPOSURE_TIME','SENSOR_SENSITIVITY','SENSOR_FRAME_DURATION','SENSOR_ROLLING_SHUTTER_SKEW','LENS_FOCUS_DISTANCE','COLOR_CORRECTION_GAINS','COLOR_CORRECTION_TRANSFORM','STATISTICS_OIS_DATA_MODE'):   # X96_269: + TRANSFORM\n"
rep(old,
    "    for who,reg,inv_ in (('',5,'r'),('orig',12,'o')):   # X96_271: black / white level as GCam's frame metadata gets them\n"
    "        for key in ('SENSOR_DYNAMIC_BLACK_LEVEL','SENSOR_DYNAMIC_WHITE_LEVEL'):\n"
    "            app(a,8,9,' '+who+key+'='); a.raw(0x62|9<<8,g.Fd(C153,key,CRK))\n"
    "            if inv_=='r': a.inv(0x6e,get153,[5,9])\n"
    "            else: a.inv(0x72,proa,[12,9])\n"
    "            a.mro(9)\n"
    "            if key=='SENSOR_DYNAMIC_BLACK_LEVEL': a.t21(0x1f,9,g.T('[F')); a.inv(0x71,g.M('Ljava/util/Arrays;','toString','([F)'+STR),[9]); a.mro(9)\n"
    "            a.inv(0x6e,sbo,[8,9])\n" + old)
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

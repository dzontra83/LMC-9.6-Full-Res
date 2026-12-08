#!/usr/bin/env python3
"""X96_269 helper part. Owner's diagnostic set 2026-12-08 06:39 (GR3, GR1, ER, GR1 + RAW dumps, 247 / 242 off): the RAW
data is warm, not green (camera WB gains applied: R/G 1.09-1.16, B/G 0.82-0.86 at every brightness); the green-yellow
appears later (JPEG: B/G 0.45-0.70 but R/G only 1.2-1.4, ~10-15 % short of red for light that warm). To find the stage:
1. the X96_153 JOIN line also logs the 50 MP frame's COLOR_CORRECTION_TRANSFORM and the original 12 MP frame's gains and
   transform (GCam's frame metadata AWB = these);
2. 268's green-tint removal becomes opt-in (Download/x96_tint268_on.txt): a symptom fix, held back (owner 23:50)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_269' in src: sys.exit('already patched for 269')
assert hashlib.sha256(src.encode()).hexdigest().startswith('f5e62599c709'), 'expected the exact X96_268 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
rep("a.cs(2, S('x96_tint268_off.txt')); a.inv(0x71, flag154, [2]); a.mr(2); a.b21(0x39, 2, 'nt268')",
    "a.cs(2, S('x96_tint268_on.txt')); a.inv(0x71, flag154, [2]); a.mr(2); a.b21(0x38, 2, 'nt268')")   # X96_269: opt-in
rep("    for key in ('SENSOR_EXPOSURE_TIME','SENSOR_SENSITIVITY','SENSOR_FRAME_DURATION','SENSOR_ROLLING_SHUTTER_SKEW','LENS_FOCUS_DISTANCE','COLOR_CORRECTION_GAINS','STATISTICS_OIS_DATA_MODE'):\n",
    "    for key in ('COLOR_CORRECTION_GAINS','COLOR_CORRECTION_TRANSFORM'):   # X96_269: the original 12 MP frame's AWB\n"
    "        app(a,8,9,' orig'+key+'='); a.raw(0x62|9<<8,g.Fd(C153,key,CRK)); a.inv(0x72,proa,[12,9]); a.mro(9); a.inv(0x6e,sbo,[8,9])\n"
    "    for key in ('SENSOR_EXPOSURE_TIME','SENSOR_SENSITIVITY','SENSOR_FRAME_DURATION','SENSOR_ROLLING_SHUTTER_SKEW','LENS_FOCUS_DISTANCE','COLOR_CORRECTION_GAINS','COLOR_CORRECTION_TRANSFORM','STATISTICS_OIS_DATA_MODE'):   # X96_269: + TRANSFORM\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

"""X96_501 on the smali of X96_500's classes5: the last step on GCam's finished picture (X96Sky501, new; X96Glow497 tells it the light at the press); log only: GCam's report before the LUT step loses it (X96Report501, new, called by X96Saved495)"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
for p in ('X96_467', 'X9U_016'): sys.path.insert(0, str(ROOT.parent / p))
from patch016 import Smali
SKY = 'lib/arm64-v8a/libx96sky501.so'
START = 'X96_501 even colour in dark skies and walls, no patches (off: x96_sky501_off.txt), GCam\'s merge report of LUT photos into the log; '


def patch5(d):
    d = Path(d)
    for n in 'X96Sky501', 'X96Glow497', 'X96Report501', 'X96Saved495': (d / (n + '.smali')).write_bytes((ROOT / 'smali' / (n + '.smali')).read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub('X96_500 after a tap or with a lock', START + 'X96_500 after a tap or with a lock')
    k = 'invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J\nmove-result-wide v0\nnew-instance v2, Ljava/lang/StringBuilder;'      # before the log line "X96_394 RGB_OUT"
    a.swap('rg', k, 'invoke-static/range {v3 .. v10}, LX96Sky501;->go(JIIIIII)V\n' + k); a.save()      # v3 first pixel, v5 .. v10 width, height, steps, colours

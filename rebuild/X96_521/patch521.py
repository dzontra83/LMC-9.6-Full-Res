"""X96_521 on 520's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D5)        X96Light521 (new): set at the press of the shutter (acquire.apply), its report and "no lift on top" in X96Soft496.y, the first step on the finished picture; start line"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_520 85 mm by day: bright scenes with the contrast of the 35 mm, no shadow curve on top of 503 (off: x96_tone520_off.txt)'
NEW = "X96_521 lamps, the sun and bright windows without burnt patches, inside GCam's own finish (off: x96_light521_off.txt); " + OLD
PRESS = 'invoke-static {}, LX96Tone520;->press()V'
LAST = 'const/4 v1, -0x1\nsput v1, LX96Soft496;->last:I\ninvoke-static {}, LX96Soft496;->on()Z'


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / 'acquire.smali'; p.write_text(D.text('Lacquire;')); a = Smali(p); a.sub(OLD, NEW); a.swap('apply', PRESS, PRESS + '\ninvoke-static {}, LX96Light521;->press()V'); a.save(); ch['acquire'] = D.take('Lacquire;', p.read_text())
        p = Path(t) / 'X96Soft496.smali'; p.write_text(D.text('LX96Soft496;')); a = Smali(p); a.swap('y', LAST, 'invoke-static {}, LX96Light521;->tell()V\n' + LAST)
        time = 'invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J\nmove-result-wide v12'
        a.swap('y', 'const/16 v0, 0xef\nif-le v9, v0, :cond_1\ngoto/16 :goto_1\n:cond_1\n' + time, 'const/16 v0, 0xef\nif-le v9, v0, :cond_1\ngoto/16 :goto_1\n:cond_1\ninvoke-static {}, LX96Light521;->held()Z\nmove-result v0\nif-nez v0, :goto_1\n' + time)
        a.save(); ch['X96Soft496'] = D.take('LX96Soft496;', p.read_text())
    D.new((HERE / 'smali/X96Light521.smali').read_text()); return ch

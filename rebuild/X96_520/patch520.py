"""X96_520 on 519's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D5)        X96Tone520 (new) where acquire.rg called X96Lift154, and at the press of the shutter; start line"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_519 haze of the lens taken off outdoors by day (off: x96_haze519_off.txt)'
NEW = 'X96_520 85 mm by day: bright scenes with the contrast of the 35 mm, no shadow curve on top of 503 (off: x96_tone520_off.txt); ' + OLD
PRESS = 'invoke-static {}, LX96Haze519;->press()V'
CALL = 'invoke-static/range {v3 .. v10}, LX96%s;->apply(JIIIIII)I'


def patch5(D):
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / 'acquire.smali'; p.write_text(D.text('Lacquire;')); a = Smali(p); a.sub(OLD, NEW); a.swap('apply', PRESS, PRESS + '\ninvoke-static {}, LX96Tone520;->press()V'); a.swap('rg', CALL % 'Lift154', CALL % 'Tone520'); a.save(); ch = D.take('Lacquire;', p.read_text())
    D.new((HERE / 'smali/X96Tone520.smali').read_text()); return ch

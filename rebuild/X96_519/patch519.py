"""X96_519 on 518's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D5)        X96Haze519 (new): the press of the shutter, the last step on the finished picture (acquire.rg); X96Face519 (new): the light of the frames in acquire.zsl186; start line"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_518 the limit of 517 also with faces in the picture, not after a tap; '
NEW = 'X96_519 haze of the lens taken off outdoors by day (off: x96_haze519_off.txt), people by day not under 0.85 of the light of the viewfinder (off: x96_dayface519_off.txt); ' + OLD
PRESS = 'invoke-static {}, LX96Fine507;->press()V'
LAST = 'invoke-static/range {v3 .. v10}, LX96Sky501;->go(JIIIIII)V'
PLAN = 'const-string v1, "quick_save"\ninvoke-static {v1}, LX96Mode516;->get(Ljava/lang/String;)I'
LIGHT = ('invoke-static/range {v2 .. v7}, LX96Face519;->light(JJLjava/lang/Object;Ljava/lang/Object;)[Ljava/lang/Object;\nmove-result-object v10\nconst/4 v1, 0x0\naget-object v6, v10, v1\n'
         'const/4 v1, 0x1\naget-object v7, v10, v1\n')
CLASSES = ('X96Haze519', 'X96Face519')


def patch5(D):
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / 'acquire.smali'; p.write_text(D.text('Lacquire;')); a = Smali(p); a.sub(OLD, NEW)
        a.swap('apply', PRESS, PRESS + '\ninvoke-static {}, LX96Haze519;->press()V')
        a.swap('rg', LAST, LAST + '\ninvoke-static/range {v3 .. v10}, LX96Haze519;->go(JIIIIII)V')
        a.swap('zsl186', PLAN, LIGHT + PLAN); a.save(); ch = D.take('Lacquire;', p.read_text())
    for c in CLASSES: D.new((HERE / 'smali' / (c + '.smali')).read_text())
    return ch

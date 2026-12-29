"""X96_515 on the smali of X96_514's classes5: X96Corner502 (dusk told by focus and colour, our EV offset left out), X96Sky505 (distance in focus), X96Tap500 (the planned ground holds); acquire: the EV offset goes through X96Corner502.ev, start line"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
for p in ('X96_467', 'X9U_016'): sys.path.insert(0, str(ROOT.parent / p))
from patch016 import Smali
MINE = ('X96Corner502', 'X96Sky505', 'X96Tap500'); OLD = 'X96_514 brighter shadows also outdoors at dusk (off: x96_dusk514_off.txt)'
NEW = 'X96_515 outdoors at dusk told by focus and colour: brighter ground, EV offset as by day (off: x96_dusk514_off.txt)'
SUM = 'check-cast p2, Ljava/lang/Float;\ninvoke-virtual {p2}, Ljava/lang/Float;->floatValue()F\nmove-result v8\nadd-float v10, v8, v9'


def patch5(d):
    d = Path(d)
    for c in MINE: f = d / (c + '.smali'); assert f.exists(); f.write_bytes((ROOT / 'smali' / f.name).read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub(OLD, NEW); a.swap('apply', SUM, 'invoke-static {v9}, LX96Corner502;->ev(F)F\nmove-result v9\n' + SUM); a.save()

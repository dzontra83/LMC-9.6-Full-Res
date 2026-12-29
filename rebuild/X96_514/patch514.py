"""X96_514 on the smali of X96_513's classes5: X96Corner502 (brighter shadows also outdoors at dusk), X96Sky505 (one small method more for it), start line"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
for p in ('X96_467', 'X9U_016'): sys.path.insert(0, str(ROOT.parent / p))
from patch016 import Smali
MINE = ('X96Corner502', 'X96Sky505'); OLD = 'X96_513 200 MP: raw frames'
NEW = 'X96_514 brighter shadows also outdoors at dusk (off: x96_dusk514_off.txt); ' + OLD


def patch5(d):
    d = Path(d)
    for c in MINE: f = d / (c + '.smali'); assert f.exists(); f.write_bytes((ROOT / 'smali' / f.name).read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub(OLD, NEW); a.save()

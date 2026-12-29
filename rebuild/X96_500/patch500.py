"""X96_500 on the smali of X96_499's classes5: after a tap the photo is not darker than the viewfinder (X96Tap500, X96Dark483 knows about it), and the five places that tell the new class what it needs"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
for p in ('X96_467', 'X9U_016'): sys.path.insert(0, str(ROOT.parent / p))
from patch016 import Smali
OB = 'Ljava/lang/Object;'; T = 'LX96Tap500;->'
START = 'X96_500 after a tap or with a lock the photo is not darker than the viewfinder, with faces in the picture not much darker (off: x96_tap500_off.txt); '


def patch5(d):
    d = Path(d)
    for n in 'X96Tap500', 'X96Dark483': (d / (n + '.smali')).write_bytes((ROOT / 'smali' / (n + '.smali')).read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub('X96_499 14 mm stripe fix no longer reads', START + 'X96_499 14 mm stripe fix no longer reads')
    a.swap('apply', 'const-string v6, "X96VET"\ninvoke-interface {v5, v6, v2}, Ljava/util/Map;->put(' + OB + OB + ')' + OB, 'invoke-static {p2}, ' + T + 'look(' + OB + ')V\nconst-string v6, "X96VET"\ninvoke-interface {v5, v6, v2}, Ljava/util/Map;->put(' + OB + OB + ')' + OB)      # the viewfinder frame a photo is planned on
    k = 'invoke-static {p1}, Lacquire;->lookup148(Lpro;)Landroid/util/Pair;\nmove-result-object v10\n'; a.swap('apply', k + 'if-eqz v10, <no>', k + 'invoke-static {p1, p2, v10}, ' + T + 'gain(' + 3 * OB + ')V\nif-eqz v10, \\g<no>')              # GCam's gains
    k = 'invoke-static {p1}, LX96Dark483;->shot(' + OB + ')V'; a.swap('apply', k, k + '\ninvoke-static {}, ' + T + 'shot()V')                              # GCam prepares a photo
    k = 'invoke-static {}, LX96Dark483;->base()V'; a.swap('apply', k, k + '\ninvoke-static {p2}, ' + T + 'plan(' + OB + ')V'); a.save()                    # and plans its exposure, p2: EV slider

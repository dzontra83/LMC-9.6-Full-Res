"""X96_510 as smali, classes5.dex only.
X96Big508 is the new one of this folder. acquire.apply("raw"): it looks at the viewfinder frame GCam measures the light on. acquire.run: the start line"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import Smali
CHANGED = {'classes5.dex': {'Lacquire;->run', 'Lacquire;->apply'}}
OLD = 'X96_509 200 MP merges with 3 (merge 0: x96_200merge0_on.txt); '
NEW = 'X96_510 200 MP frames get more light when there is room (off: x96_200light510_off.txt); ' + OLD


def patch5(d):
    d = Path(d); s = sorted((HERE / 'smali').glob('*.smali')); old = list(d.glob('X96Big508*.smali')); assert s and old and all(p.stem.split('$')[0] == 'X96Big508' for p in s)
    for p in old: p.unlink()
    for p in s: shutil.copy(p, d / p.name)
    a = Smali(d / 'acquire.smali'); n = 'invoke-static {p2}, LX96Move490;->look(Ljava/lang/Object;)V'
    a.swap('apply', n, n + '\ninvoke-static {p2}, LX96Big508;->look(Ljava/lang/Object;)V'); a.sub(OLD, NEW); a.save()

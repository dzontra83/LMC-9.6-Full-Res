"""X96_509 as smali, classes5.dex only.
X96Big508 is the new one of this folder. acquire.equals: merge 3 no longer switches LMC's "Sabre fix" off, frames of 16 bits need it (back to X96_507). acquire.apply("noise"): the 200 MP frames have a rule of their own. acquire.run: the start line"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import Smali
CHANGED = {'classes5.dex': {'Lacquire;->run', 'Lacquire;->apply', 'Lacquire;->equals'}}
OLD = 'X96_508 test: ER takes 200 MP on the 35 and 85 mm (off: x96_200mp508_off.txt; merge 3: x96_200merge3_on.txt); '
NEW = 'X96_509 200 MP merges with 3 (merge 0: x96_200merge0_on.txt); X96_508 test: ER takes 200 MP on the 35 and 85 mm (off: x96_200mp508_off.txt); '
B = 'LX96Big508;->'


def patch5(d):
    d = Path(d); s = sorted((HERE / 'smali').glob('*.smali')); old = list(d.glob('X96Big508*.smali')); assert s and old and all(p.stem.split('$')[0] == 'X96Big508' for p in s)
    for p in old: p.unlink()
    for p in s: shutil.copy(p, d / p.name)
    a = Smali(d / 'acquire.smali')
    a.swap('equals', 'invoke-static {}, ' + B + 'three()Z\nmove-result v0\nif-nez v0, :cond_3\nconst-string v0, "quick_save"', 'const-string v0, "quick_save"')
    n = 'invoke-static {p2}, LX96Dark483;->noise(Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object p2'
    a.swap('apply', n, n + '\ninvoke-static {p2}, ' + B + 'noise(Ljava/lang/Object;)Ljava/lang/Object;\nmove-result-object v7\nif-eqz v7, :x509\nreturn-object v7\n:x509')
    a.sub(OLD, NEW); a.save()

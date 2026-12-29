"""X96_511 as smali, classes5.dex only.
X96Big508 is the new one of this folder, X96Big511 (last step on the finished 200 MP picture) and X96Raw511 (a look at the camera, only with a file) are new. acquire.toString: the name on the tile that opens the list of modes. acquire.run: the start line"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import Smali
CHANGED = {'classes5.dex': {'Lacquire;->run', 'Lacquire;->toString'}}
OLD = 'X96_510 200 MP frames get more light when there is room (off: x96_200light510_off.txt); '
NEW = 'X96_511 200 MP: more detail (off: x96_200detail511_off.txt), up to 6 frames in dim light (off: x96_200frames511_off.txt), longer shutter when nothing moves (off: x96_200shutter511_off.txt); ' + OLD
MINE = ('X96Big508', 'X96Big511', 'X96Raw511')


def patch5(d):
    d = Path(d); s = sorted((HERE / 'smali').glob('*.smali')); old = list(d.glob('X96Big508*.smali')); assert old and {p.stem.split('$')[0] for p in s} == set(MINE) and not list(d.glob('X96Big511*')) + list(d.glob('X96Raw511*'))
    for p in old: p.unlink()
    for p in s: shutil.copy(p, d / p.name)
    a = Smali(d / 'acquire.smali'); a.swap('toString', 'const-string v0, "ER"\nreturn-object v0', 'const-string v0, "ER"\ninvoke-static {v0}, LX96Big508;->tile(Ljava/lang/String;)Ljava/lang/String;\nmove-result-object v0\nreturn-object v0'); a.sub(OLD, NEW); a.save()

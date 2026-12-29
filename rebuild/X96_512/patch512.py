"""X96_512 as smali, classes5.dex only: X96Big508 (new one of this folder) and X96Raw512 in place of X96Raw511; acquire.run: the start line"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import Smali
CHANGED = {'classes5.dex': {'Lacquire;->run'}}
OLD = 'X96_511 200 MP: more detail'
NEW = 'X96_512 200 MP: 4 and more frames only with 4 GB and more free; ' + OLD
MINE, GONE = ('X96Big508', 'X96Raw512'), 'X96Raw511'


def patch5(d):
    d = Path(d); s = sorted((HERE / 'smali').glob('*.smali')); old = [p for n in ('X96Big508', GONE) for p in d.glob(n + '*.smali')]; assert {p.stem.split('$')[0] for p in s} == set(MINE) and {p.stem.split('$')[0] for p in old} == {'X96Big508', GONE}
    for p in old: p.unlink()
    for p in s: shutil.copy(p, d / p.name)
    a = Smali(d / 'acquire.smali'); a.sub(OLD, NEW); a.save()

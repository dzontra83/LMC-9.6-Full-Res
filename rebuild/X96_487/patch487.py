"""X96_487. patch5(dir): classes5 of 486 as smali; patch1(dir): classes.dex as smali
  Lila.T       the white balance of the photo (force_wb) comes through X96Wb487.k instead of straight from tbt.k
  acquire      the RAW highlight clip (382) uses the photo's gains (apply), start line
  X96Wb487     new"""
import shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
TAG = 'X96_486 no dots in dark places beside lamps'
NOTE = 'X96_487 50 MP and DCG share the white balance of a lens while the light is the same;'
ARGS = '(Lpro;Lpnu;)Lcom/google/googlex/gcam/AwbInfo;'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali')
    for f in sorted((HERE / 'smali').glob('*.smali')): assert not (d / f.name).exists(); shutil.copy(f, d / f.name)
    assert a.t.count(TAG) == 1; a.t = a.t.replace(TAG, NOTE + ' ' + TAG)
    old = '    const-string v6, "X96WB382"\n\n    invoke-interface {v5, v6, v7}, Ljava/util/Map;->put('; assert a.t.count(old) == 1
    a.t = a.t.replace(old, '    invoke-static {v7}, LX96Wb487;->clip(Ljava/lang/Object;)Ljava/lang/Object;\n\n    move-result-object v7\n\n' + old); a.save()


def patch1(d):
    a = Text(Path(d) / 'ila.smali'); old = 'invoke-static {v9, v0}, Ltbt;->k' + ARGS; assert a.t.count(old) == 1
    a.t = a.t.replace(old, 'invoke-static {v9, v0}, LX96Wb487;->k' + ARGS); a.save()

"""X96_507 as smali.
patch1   classes.dex   inl.<init>, iix.f: what belongs to the finished picture (ShotMetadata) is there while the picture goes through our steps
patch5   classes5.dex  X96Fine507, X96Map507 (new), X96Sky505 (one method more); acquire: the press of the shutter, two calls behind the lens correction of the 14 mm, one before X96Sky501, start line"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import Smali
CHANGED = {'classes.dex': {'Linl;-><init>', 'Liix;->f'}, 'classes5.dex': {'Lacquire;->run', 'Lacquire;->apply', 'Lacquire;->rg'}}
OLD = 'X96_506 photos with a LUT stay UHDR (off: x96_lutuhdr506_off.txt)'
NEW = 'X96_507 more detail on the 85 and 14 mm (off: x96_detail507_off.txt), bright clouds stay natural (off: x96_cloud507_off.txt), UHDR glow of the 14 mm in its place (off: x96_uhdr507_off.txt); ' + OLD
META = 'invoke-static {%s}, LX96Map507;->meta(Lcom/google/googlex/gcam/ShotMetadata;)V'
IMAGE = '    invoke-interface {v0, v1, %s}, Ljava/util/function/BiFunction;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;\n'


def patch1(d):
    for n, picture, data in ('inl', 'p1', 'p4'), ('iix', 'p2', 'p3'):
        a = Smali(Path(d) / (n + '.smali')); i = IMAGE % picture; a.sub(i, '    %s\n\n%s\n    const/4 v1, 0x0\n\n    %s\n' % (META % data, i, META % 'v1')); a.save()


def patch5(d):
    d = Path(d); s = sorted((HERE / 'smali').glob('*.smali')); assert {p.stem for p in s} == {'X96Fine507', 'X96Map507', 'X96Sky505'} and [p.stem for p in s if (d / p.name).exists()] == ['X96Sky505']
    for p in s: shutil.copy(p, d / p.name)
    a = Smali(d / 'acquire.smali'); press = '    invoke-static {}, LX96Glow497;->press()V\n'; a.sub(press, press + '\n    invoke-static {}, LX96Fine507;->press()V\n')
    uw = '    invoke-static/range {v3 .. v10}, LX96Uw497;->go(JIIIIII)I\n\n    move-result v1\n'; a.sub(uw, uw + '\n    invoke-static {v1, v5, v6}, LX96Map507;->go(III)V\n')
    b = '    move-result v0\n\n    new-instance v1, Ljava/lang/StringBuilder;\n\n    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V\n\n    const-string v2, "X96_445 UW lens correction rows (<0 = refused)="\n'; a.sub(b, b.replace('move-result v0\n', 'move-result v0\n\n    invoke-static {v0, v5, v6}, LX96Map507;->go(III)V\n', 1))
    sky = '    invoke-static/range {v3 .. v10}, LX96Sky501;->go(JIIIIII)V\n'; a.sub(sky, '    invoke-static/range {v3 .. v10}, LX96Fine507;->go(JIIIIII)V\n\n' + sky); a.sub(OLD, NEW); a.save()

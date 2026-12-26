"""X96_491. patch5(dir): classes5 of 490 as smali
  X96Lamp490   gone, and its two calls in acquire.apply: GCam never finishes a DCG photo with merge 3
  X96Move490   new version: noisy, asked by acquire.freeze212: the noise reduction follows the shutter that X96_490 has chosen
  acquire      exit259: when the app's last run ended with an ordinary crash, Android's crash buffer goes into the log too (464: native crashes only); dump258: its label; run: start line"""
import shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
NOTE = 'X96_491 DCG always merges as set (merge 3 never finished a DCG photo), noise reduction follows the shutter;'
TAG, GONE = 'X96_490 blurred frames stay out of the photo (off: x96_blur490_off.txt)', ', DCG keeps blown lamps (off: x96_dcglamp490_off.txt)'
O = 'Ljava/lang/Object;'


def one(a, old, new, n=1): assert a.t.count(old) == n, (old, a.t.count(old)); a.t = a.t.replace(old, new)


def patch5(d):
    d = Path(d); f = d / 'X96Lamp490.smali'; assert [p.name for p in sorted(d.rglob('*.smali')) if 'X96Lamp490' in p.read_text()] == [f.name, 'acquire.smali']; f.unlink()
    a = Text(d / 'acquire.smali'); one(a, TAG + GONE, NOTE + ' ' + TAG)
    for r, m in (('p1', 'shot'), ('p2', 'look')): one(a, '    invoke-static {%s}, LX96Lamp490;->%s(%s)V\n\n' % (r, m, O), '')
    w = '    const-string v1, "%s"\n\n    invoke-virtual {v0, v1}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z\n\n    move-result v1\n\n    if-%s v1, %s\n'
    one(a, w % ('status=11', 'eqz', ':cond_1'), w % ('status=11', 'nez', ':cond_x491') + '\n' + w % (' reason=4 (', 'eqz', ':cond_1') + '\n    :cond_x491\n')
    one(a, 'X96_464 native crash of the previous run, crash buffer', 'X96_464 crash of the previous run, crash buffer', 2); one(a, 'X96_464 native crash of the previous run, last lines', 'X96_464 crash of the previous run, last lines')
    w = '    const-string v1, "X96VISO"\n\n    invoke-interface {v0, v1}, Ljava/util/Map;->get(%s)%s\n\n    move-result-object v2\n\n    if-eqz v2, :cond_0\n\n' % (O, O); g = '    const-string v1, "X96SVISO212"\n\n    invoke-interface {v0, v1, v2}, Ljava/util/Map;->put('
    one(a, w + g, w + '    invoke-static {v2}, LX96Move490;->noisy(%s)%s\n\n    move-result-object v2\n\n' % (O, O) + g)
    assert 'X96Lamp490' not in a.t; a.save()
    m = [q.name for q in (HERE / 'smali').glob('*.smali')]; assert m == ['X96Move490.smali'] and (d / m[0]).exists() and 'noisy' not in (d / m[0]).read_text(); shutil.copy(HERE / 'smali' / m[0], d / m[0])

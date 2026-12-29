"""X96_498
patch2(dir): classes2 as smali
  nip.b    GCam picks the viewfinder's size: X96View498.ask sees what for, X96View498.cap may raise the limit of 1080 lines
  nrj.u    every picture on its way to the display is counted (X96View498.seen)
  pne      session there / refused / gone;  pdn   camera error
patch5(dir): classes5 as smali: X96View498 and X96Str498 are new; acquire.stripe283 calls X96Str498.go in place of X96Cfa187.z; start line"""
import re, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
STR = 'lib/arm64-v8a/libx96str498.so'
TAG = 'X96_497 14 mm: red and blue back where green is'
NOTE = 'X96_498 viewfinder of the rear lenses 1920x1440 (as in 497: x96_view498_off.txt), 14 mm stripe fix in fast code (as in 497: x96_fast498_off.txt); '
V, S = 'LX96View498;->', 'Landroid/hardware/camera2/CameraCaptureSession;'
NEW = ['X96Str498.smali', 'X96View498$1.smali', 'X96View498$2.smali', 'X96View498.smali']


def first(a, name, locs, add):
    """add = the first lines of the method"""
    i = a.t.index(name); assert a.t.count(name) == 1, name; k = '    .locals %d\n\n' % locs; j = a.t.index(k, i) + len(k); assert '.end method' not in a.t[i:j]; a.t = a.t[:j] + add + a.t[j:]


def patch2(d):
    d = Path(d); a = Text(d / 'nip.smali'); q = 'Ljava/util/List;Lpby;Lpog;Lnne;Lpnx;'; first(a, '.method public b(%s)Lpck;' % q, 7, '    invoke-static/range {p1 .. p5}, %sask(%s)V\n\n' % (V, q))
    i = a.t.index('.method public b(%s)' % q); m = [x for x in re.finditer(r'    :cond_8\n    new-instance p1, Ljava/util/ArrayList;\n', a.t[i:])]; assert len(m) == 1; j = i + m[0].start() + len('    :cond_8\n')
    a.t = a.t[:j] + '    invoke-static {v1}, %scap(I)I\n\n    move-result v1\n\n' % V + a.t[j:]; a.save()
    a = Text(d / 'nrj.smali'); first(a, 'final u(Lprw;Landroid/hardware/HardwareBuffer;Lows;Z)V', 32, '    invoke-static/range {p2 .. p2}, %sseen(Landroid/hardware/HardwareBuffer;)V\n\n' % V); a.save()
    a = Text(d / 'pne.smali')
    for n, l, k in (('onConfigured', 2, 'open'), ('onConfigureFailed', 2, 'failed'), ('onClosed', 0, 'closed')): first(a, '.method public final %s(%s)V' % (n, S), l, '    invoke-static {p1}, %s%s(%s)V\n\n' % (V, k, S))
    a.save(); a = Text(d / 'pdn.smali'); first(a, '.method public final onError(Landroid/hardware/camera2/CameraDevice;I)V', 2, '    invoke-static {p1, p2}, %serror(Landroid/hardware/camera2/CameraDevice;I)V\n\n' % V); a.save()


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_498' not in a.t
    a.sub('invoke-static/range {v10 .. v14}, LX96Cfa187;->z(JIII)I', 'invoke-static/range {v10 .. v14}, LX96Str498;->go(JIII)I', 'stripe283'); a.sub(TAG, NOTE + TAG); a.save()
    s = {q.name: q for q in (HERE / 'smali').glob('*.smali')}; assert sorted(s) == NEW and not any((d / k).exists() for k in s)
    for k, q in s.items(): shutil.copy(q, d / k)

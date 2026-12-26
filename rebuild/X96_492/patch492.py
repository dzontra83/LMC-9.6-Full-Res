"""X96_492: FILTERS on = the LUT is in the viewfinder as well as in the saved photo.
patch2(dir): classes2 as smali, one class: nrj, GCam's own viewfinder pipeline (VFEPipeline), which takes every picture from the camera and hands it to the display
  constructor   X96Lut492.begin: the LUT is read ahead
  u             the picture that is about to be shown goes through X96Lut492.look (the same one comes back when there is nothing to do)
  e             the small still for lens and mode changes gets the same colours
patch5(dir): classes5 as smali: X96Lut492 is new; acquire.run: start line"""
import shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
NOTE, TAG = 'X96_492 FILTERS on = the LUT is live in the viewfinder too (off: x96_lutview492_off.txt); ', 'X96_491 DCG always merges as set'
L, H, B = 'LX96Lut492;->', 'Landroid/hardware/HardwareBuffer;', 'Landroid/graphics/Bitmap;'
BEGIN = '    invoke-static {}, %sbegin()V\n\n' % L
LOOK = '    invoke-static/range {p2 .. p3}, %slook(%sLows;)%s\n\n    move-result-object p2\n\n' % (L, H, H)
STILL = '    invoke-static/range {p2 .. p2}, %sstill(%s)V\n\n' % (L, B)


def patch2(d):
    a = Text(Path(d) / 'nrj.smali'); u, e, c = 'final u(Lprw;%sLows;Z)V' % H, 'final e(%sIIZ)%s' % (H, B), 'constructor <init>(Ljava/util/concurrent/Executor;'
    for name, old, add in ((c, '    invoke-direct {p0}, Ljava/lang/Object;-><init>()V\n\n', BEGIN), (u, '    .locals 32\n\n', LOOK)):
        i = a.t.index(old, a.t.index(name)) + len(old); assert a.t.count(name) == 1 and a.t.rfind('.method', 0, i) < a.t.index(name) and '.end method' not in a.t[a.t.index(name):i]; a.t = a.t[:i] + add + a.t[i:]
    i = a.t.index(e); j = a.t.index('.end method', i); m = a.t[i:j]; assert a.t.count(e) == 1 and m.count('return-object') == 1 and m.count('    return-object p2\n') == 1
    a.t = a.t[:i] + m.replace('    return-object p2\n', STILL + '    return-object p2\n') + a.t[j:]; a.save()


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); a.sub(TAG, NOTE + TAG); a.save()
    n = sorted((HERE / 'smali').glob('*.smali')); assert n and all(q.name.startswith('X96Lut492') and not (d / q.name).exists() for q in n)
    for q in n: shutil.copy(q, d / q.name)

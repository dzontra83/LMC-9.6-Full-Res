"""X96_489 as smali. patch5(dir): classes5 of 488, patch1(dir): classes.dex, patch7(dir): classes7
  X96Mem489             new
  hoh.<init>            GCam's settings are ready: X96Mem489.start (calls what stood here: mod.lens.var.SetDefaults)
  camera_fast_restart   onRestart: X96Mem489.lens right before the screen is made new for the other lens
  acquire, X96V, X96Dark483   every setZSLFrames -> X96Mem489.frames; accept150 counts the frames; retry272 asks X96Mem489.retry first; next150 asks X96Mem489.enough while it waits;
                        apply: X96Mem489.next for next150, X96Mem489.leave for a frame that never came; start line"""
import shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
TAG = 'X96_488 also from a lamp to a dark corner'
NOTE = 'X96_489 right frame count on every lens, only missing frames are sent again;'
SITES = {'acquire.smali': 8, 'X96V.smali': 2, 'X96Dark483.smali': 1}


def one(a, old, new): assert a.t.count(old) == 1, (old, a.t.count(old)); a.t = a.t.replace(old, new)


def patch5(d):
    d = Path(d); f = 'X96Mem489.smali'; assert not (d / f).exists() and [p.name for p in (HERE / 'smali').glob('*.smali')] == [f]
    for p in d.rglob('*.smali'): assert ('add;->setZSLFrames' in p.read_text()) == (p.name in SITES), p
    for n, k in SITES.items():
        a = Text(d / n); old = 'Lmod/add;->setZSLFrames()I'; assert a.t.count(old) == k; a.t = a.t.replace(old, 'LX96Mem489;->frames()I')
        if n == 'acquire.smali':
            one(a, TAG, NOTE + ' ' + TAG); one(a, 'invoke-static {v7}, LX96Dark483;->frame(Lpng;)V', 'invoke-static {v7}, LX96Mem489;->frame(Lpng;)V')
            head = '.method public static retry272()V\n    .locals 8\n\n'
            one(a, head, head + '    invoke-static {}, LX96Mem489;->retry()Z\n\n    move-result v0\n\n    if-eqz v0, :cond_x489\n\n    return-void\n\n    :cond_x489\n')
            w = '    invoke-static {v2, p0}, Lacquire;->take150(Ljava/lang/Object;Lprw;)Lpng;\n\n    move-result-object v1\n\n    if-nez v1, :cond_5\n\n'
            one(a, w, w + '    invoke-static {v2}, LX96Mem489;->enough(Ljava/lang/Object;)Z\n\n    move-result v1\n\n    if-nez v1, :cond_f\n\n')
            w = '    check-cast p2, Lprw;\n\n    invoke-static {p2}, Lacquire;->next150(Lprw;)Lpng;\n\n    move-result-object v9\n\n    if-eqz v9, :cond_5d\n'; one(a, w, w.replace('Lacquire;->next150', 'LX96Mem489;->next'))
            w = '    :cond_5d\n    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;\n\n    move-result-object v5\n\n    const-string v6, "X96CAM"\n'
            one(a, w, '    :cond_5d\n    invoke-static {p2}, LX96Mem489;->leave(Lprw;)Z\n\n    move-result v0\n\n    if-eqz v0, :cond_x489b\n\n    const/4 p2, 0x0\n\n    return-object p2\n\n    :cond_x489b\n' + w.split('\n', 1)[1])
        a.save()
    shutil.copy(HERE / 'smali' / f, d / f)


def patch1(d): a = Text(Path(d) / 'hoh.smali'); one(a, 'Lmod/lens/var;->SetDefaults()V', 'LX96Mem489;->start()V'); a.save()


def patch7(d):
    a = Text(Path(d) / 'camera_fast_restart.smali'); old = '    invoke-virtual {v1}, Landroid/app/Activity;->recreate()V\n'
    one(a, old, '    invoke-static {}, LX96Mem489;->lens()V\n\n' + old); a.save()

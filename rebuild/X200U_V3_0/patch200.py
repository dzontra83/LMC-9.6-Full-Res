"""X96_499 for the vivo X200 Ultra, as smali: common5 of ../X9U_016/patch016.py (the same for both phones) and then
x200       classes5: the 50 MP frames come from a session of their own (X96Twin); sizes of the main; 14 mm frames in order; white balance and lens shading of the viewfinder
x200_2     classes2: pmz.d (GCam's session is written down, as for the OPPO), pne.onClosed (a session we closed is no news for GCam)
x200_6, 7  classes6: a second press waits until the camera is back; classes7: a lens change too"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import P, Smali, common5, lines, oppo2, text
T = 'LX96Twin;->'; ob = 'Ljava/lang/Object;'; BU = 'Landroid/hardware/camera2/CaptureRequest$Builder;'


def x200(d):
    d = Path(d); a = Smali(d / 'acquire.smali')
    # ---- 50 MP mode: GR1 of the 14 mm is merge 1 on finished frames, its GR3 merge 3 on them
    a.swap('merge217', 'const-string v0, "quick_save"\ninvoke-static {v0}, ' + P + 'mode(Ljava/lang/String;)I', 'const-string v0, "quick_save"\ninvoke-static {v0}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I')
    a.start('m3', 'invoke-static {}, ' + P + 'three()I\nmove-result v0\nif-ltz v0, :mode200\nreturn v0\n:mode200')

    # ---- sizes: the main gives 8192 x 6144 (X300 Ultra 8160 x 6128); 14 and 85 mm are the same
    big = lambda w, h: ('const/16 %s, 0x1fe0\nconst/16 %s, 0x17f0' % (w, h), 'const/16 %s, 0x2000\nconst/16 %s, 0x1800' % (w, h))
    a.swap('mg160', 'const/16 v9, 0x1fe0\nconst/16 v10, 0x17f0\nconst-string v1, "X96ID"', 'const/16 v9, 0x2000\nconst/16 v10, 0x1800\nconst-string v1, "X96ID"')
    a.swap('mg160', 'if-eqz v4, <uw>\nconst/16 v10, 0x1800', 'if-eqz v4, \\g<uw>\nconst/16 v9, 0x1fe0\nconst/16 v10, 0x1800')
    a.swap('mg160', *big('v9', 'v10'), 7)
    a.swap('hot209', 'const/16 v5, 0x17f0', 'const/16 v5, 0x1800'); a.swap('hot209', *big('v12', 'v13'))
    a.swap('stripe283', *big('v12', 'v13')); a.swap('stripe283', 'const/16 v13, 0x1800\nif-nez v2, <go>\nconst-string v2, "4"', 'const/16 v12, 0x1fe0\nconst/16 v13, 0x1800\nif-nez v2, \\g<go>\nconst-string v2, "4"')
    a.swap('apply', *big('v2', 'v3'))
    for c in 'X96F', 'X96R', 'X96U': b = Smali(d / (c + '.smali')); b.swap('<init>', *big('v3', 'v4')); b.save()

    # ---- GCam's viewfinder session stays as GCam wants it; the reader made there is only the sign that there is a 50 MP photo (393)
    a.swap('apply', 'invoke-virtual {v10, v9}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z\ngoto/16 <to>\nconst/16 v1, 0x140', 'goto/16 \\g<to>\nconst/16 v1, 0x140')
    k = '" +RAW16 8192x6144"'; assert a.t.count(k) == 1; a.t = a.t.replace(k, '", 50 MP in a session of its own"')

    # ---- the burst: focus of the viewfinder (X96Phone.burst), its own reader, sent by X96Twin
    a.swap('fire150', 'goto/16 :burst016', 'goto/16 :shot200'); a.swap('fire150', 'invoke-virtual {v11}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;', ':shot200\ninvoke-static {}, ' + T + 'surface()Landroid/view/Surface;')
    arm = 'invoke-static {v10, v2}, LX96Hold;->arm(' + ob + 'Ljava/util/List;)V'; a.swap('fire150', arm, arm + '\ninvoke-static {v2, v0, v5}, ' + T + 'go(Ljava/util/List;' + ob + ob + ')V\ngoto/16 :sent200')
    on = 'const-string v0, "x96_nightsnap443_off.txt"\ninvoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z\nmove-result v0\nif-nez v0, <off>\nconst-string v1, "X96SQ443Bad"'; a.swap('fire150', on, ':sent200\n' + on.replace('<off>', '\\g<off>'))
    et = 'sget-object v1, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;\ninvoke-virtual {p0, v1, %s}, ' + BU + '->set(Landroid/hardware/camera2/CaptureRequest$Key;' + ob + ')V'
    for m, n in ('bracket149', 3), ('zsl186', 2): a.swap(m, et % '<t>', et % '\\g<t>' + '\ninvoke-static {p0, \\g<t>}, ' + P + 'time(' + BU + ob + ')V', n)
    # ---- while the camera is on it GCam's waiting does not count, and nothing is sent again
    a.start('retry272', 'invoke-static {}, ' + T + 'busy()Z\nmove-result v0\nif-eqz v0, :free200\nreturn-void\n:free200')
    a.swap('next150', 'move-result-wide v5\nsub-long v5, v5, v3\nconst-string v1, "X96GF366G"', 'move-result-wide v5\nsub-long v5, v5, v3\ninvoke-static {v5, v6}, ' + T + 'waited(J)J\nmove-result-wide v5\nconst-string v1, "X96GF366G"')
    a.swap('accept150', 'invoke-static {v6, v7, v0}, LX96Dark483;->offer(Ljava/util/Queue;Lpng;Landroid/media/Image;)V', 'invoke-static {v7}, ' + P + 'moving(Lpng;)Z\nmove-result v8\nif-eqz v8, :stay200\nreturn-void\n:stay200\ninvoke-static {v6, v7, v0}, LX96Dark483;->offer(Ljava/util/Queue;Lpng;Landroid/media/Image;)V')
    a.save()
    b = Smali(d / 'X96Meta153.smali'); b.start('a', 'invoke-static {p1}, ' + P + 'steady(' + ob + ')Z\nmove-result v0\nif-eqz v0, :own200\niget-object v0, p0, LX96Meta153;->orig:Lpro;\ninvoke-interface {v0, p1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)' + ob + '\nmove-result-object v0\nif-eqz v0, :own200\nreturn-object v0\n:own200'); b.save()


def x200_2(d):
    oppo2(d); a = Smali(Path(d) / 'pne.smali'); a.locals('onClosed', 1)
    a.start('onClosed', 'invoke-static {p1}, ' + T + 'own(Landroid/hardware/camera2/CameraCaptureSession;)Z\nmove-result v0\nif-eqz v0, :gcam200\nreturn-void\n:gcam200'); a.save()
def x200_6(d): a = Smali(Path(d) / 'set_progress$Gate.smali'); a.start('busy', 'invoke-static {}, ' + T + 'busy()Z\nmove-result v0\nif-eqz v0, :free200\nreturn v0\n:free200'); a.save()
def x200_7(d): a = Smali(Path(d) / 'camera_fast_restart.smali'); a.start('onRestart', 'invoke-static {}, ' + T + 'later()Z\nmove-result v0\nif-eqz v0, :now200\nreturn-void\n:now200'); a.save()


OLD = ('X96Hold', 'X96Hold$Fail', 'X96Hold$Still')
def add(d):
    n = sorted(f.stem for f in (HERE / 'smali').glob('*.smali')); assert set(OLD) < set(n), n
    for x in n: assert (Path(d) / (x + '.smali')).exists() == (x in OLD), x; shutil.copy(HERE / 'smali' / (x + '.smali'), Path(d) / (x + '.smali'))
    return [x for x in n if x not in OLD]

#!/usr/bin/env python3
"""X9U_018 = X9U_017, and GCam gets the ISO that is really in the 50 MP frames of 14 and 230 mm (at most 1600). classes5 only: X96Phone (java/src) and the places that ask it

Usage: python3 build018.py XENIUS_X9U_017_UNSIGNED.apk XENIUS_X9U_018_UNSIGNED.apk apktool.jar      (needs a JDK; apktool.jar 2.12.1 brings smali / baksmali)
Uses Asm.java, patch467.py and build467.py of ../X96_467, the class Smali of ../X9U_016/patch016.py."""
import os, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parent; P467 = ROOT.parent / 'X96_467'
sys.path.insert(0, str(P467)); sys.path.insert(0, str(ROOT.parent / 'X9U_016'))
from build467 import code, java, sha, rebuild_apk
from patch016 import Smali, P
PARENT = {'classes2.dex': '08fbc36299f2', 'classes5.dex': 'd135460104a5', 'classes8.dex': '66626d7d48b2', 'lib/arm64-v8a/libx96raw10.so': 'c2c7de1d51a8'}
OB = 'Ljava/lang/Object;'; TOP = 'invoke-static {}, ' + P + '%s()I\nmove-result %s'
CHANGED = {'LX96Phone;->' + m for m in ('<clinit>', 'back', 'backEt', 'backIso', 'boost', 'ends', 'et', 'fit', 'gain', 'iso', 'lastEt', 'lastIso', 'look', 'plan', 'room', 'tele', 'top', 'top490', 'uw', 'vf', 'white')} | \
    {'Lacquire;->' + m for m in ('run', 'apply', 'fire150', 'bracket149', 'zsl186', 'cap158')} | {'LX96Dark483;->fits', 'LX96Move490;->work'}


def patch5(d):
    d = Path(d); (d / 'X96Phone.smali').write_bytes((ROOT / 'smali/X96Phone.smali').read_bytes()); a = Smali(d / 'acquire.smali')
    a.sub('X9U_017 OPPO Find X9 Ultra, everything else as X96_499: ', 'X9U_018 OPPO Find X9 Ultra, everything else as X96_499: 14 and 230 mm with the ISO that is there (off: x9u_realiso018_off.txt), ')
    # shutter and ISO of the regular frames, GCam's plan: right before 490 looks at the movement; the viewfinder's light it is compared to
    for m, n, k in ('bracket149', 2, 2), ('zsl186', 1, 1):
        s, e = a.span(m); part = a.t[s:e]
        for old, new, c in ('LX96Move490;->iso(', P + 'iso(', n), ('LX96Move490;->et(', P + 'et(', n), ('Lacquire;->vf158(', P + 'vf(', k): assert part.count(old) == c, (m, old); part = part.replace(old, new)
        a.t = a.t[:s] + part + a.t[e:]
    last = lambda t, s, free, f='last': 'invoke-static {%s, %s}, %sIso(%s%s)%s\nmove-result-object %s\ninvoke-static {%s, %s}, %sEt(%s%s)%s\nmove-result-object %s\nmove-object %s, %s\n' % (t, s, P + f, OB, OB, OB, free, t, s, P + f, OB, OB, OB, t, s, free)
    KEY = 'sget-object v1, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;\ninvoke-virtual {p0, v1, %s}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V'
    both = lambda t, s, out: KEY % t + '\nsget-object v1, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;\ninvoke-virtual {p0, v1, %s}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V\ninvoke-virtual {p0}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;\nmove-result-object %s' % (s, out)
    k = both('v6', 'v7', 'v12'); a.swap('bracket149', k, last('v8', 'v9', 'v12', 'back') + last('v6', 'v7', 'v12') + k)          # the regular frames after 469 / 470; GCam's own dark frame
    k = both('v8', 'v9', 'v13'); a.swap('zsl186', k, last('v8', 'v9', 'v13') + k); k = both('v6', 'v7', 'v11'); a.swap('zsl186', k, last('v6', 'v7', 'v13', 'back') + k)
    a.swap('cap158', KEY % 'v6', last('v6', 'v7', 'v8') + KEY % 'v6')                             # tele, a plan our rules do not take
    k = 'invoke-static {}, Lacquire;->freeze212()V\nconst-string v0, "X96ZET"'; a.swap('fire150', k, last('v2', 'v3', 'v4') + k)      # the viewfinder's exposure, when there is no plan
    # what GCam is told
    k = 'const-string v6, "X96VET"\ninvoke-interface {v5, v6, v2}, Ljava/util/Map;->put(' + OB + OB + ')' + OB; a.swap('apply', k, 'invoke-static {p2}, ' + P + 'look(' + OB + ')V\n' + k)          # the viewfinder frame a photo is planned on
    a.swap('apply', 'invoke-static {p1, p2, v10}, Lacquire;->gain161(Lpro;[FLandroid/util/Pair;)V\n<a>\n<b>\nreturn-object p2',
           'invoke-static {p1, p2, v10}, Lacquire;->gain161(Lpro;[FLandroid/util/Pair;)V\n\\g<a>\n\\g<b>\ninvoke-static {p1, p2}, ' + P + 'gain(' + OB + OB + ')' + OB + '\nmove-result-object p2\nreturn-object p2')
    # EV offsets
    a.swap('apply', 'const v8, 0x3fd55555\nmul-float v9, v9, v8', 'const v8, 0x3fd55555\nmul-float v9, v9, v8\ninvoke-static {v9, p2}, ' + P + 'uw(F' + OB + ')F\nmove-result v9')
    s, e = a.span('apply'); part = a.t[s:e]; old = 'LX96Tele477;->ev('; assert part.count(old) == 2; a.t = a.t[:s] + part.replace(old, P + 'tele(') + a.t[e:]; a.save()
    b = Smali(d / 'X96Move490.smali'); b.swap('work', 'const/16 v6, 0xc80', TOP % ('top490', 'v6')); b.save()
    b = Smali(d / 'X96Dark483.smali'); k = 'invoke-static {v7}, LX96Dark483;->state(I)F\nmove-result v7\nlong-to-double v1, v1'
    b.swap('fits', k, k.replace('long-to', 'invoke-static {v13, v1, v2, v3}, ' + P + 'white(FJI)F\nmove-result v13\ninvoke-static {v7, v1, v2}, ' + P + 'room(FJ)F\nmove-result v7\nlong-to')); b.save()


if __name__ == '__main__':
    src, out, jar = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve(); assert not out.exists()
    with ZipFile(src) as z:
        for n, h in PARENT.items(): assert sha(z.read(n)).startswith(h), (n, sha(z.read(n))[:12])
        c5 = z.read('classes5.dex')
    with tempfile.TemporaryDirectory() as t:
        w = Path(t); java('javac', '-cp', jar, '-d', w / 'cls', P467 / 'Asm.java'); run = ('java', '-Xmx3g', '-cp', '%s%s%s' % (jar, os.pathsep, w / 'cls'), 'Asm')
        (w / 'old.dex').write_bytes(c5); java(*run, 'd', w / 'old.dex', w / 's'); patch5(w / 's'); java(*run, 'a', w / 's', w / 'new.dex'); n5 = (w / 'new.dex').read_bytes(); assert n5[:8] == c5[:8]
        a, b = code(w / 'old.dex'), code(w / 'new.dex'); ch = {k.split('(')[0] for k in set(a) | set(b) if a.get(k) != b.get(k)}; print('classes5 changed:', sorted(ch)); assert ch == CHANGED and not set(a) - set(b), ch ^ CHANGED
    rebuild_apk(str(src), str(out), {'classes5.dex': n5}, {})
    with ZipFile(src) as x, ZipFile(out) as y:
        p, q = ({i.filename: (i.CRC, i.file_size, i.compress_type) for i in z.infolist()} for z in (x, y)); assert set(p) == set(q) and {k for k in p if p[k] != q[k]} == {'classes5.dex'} and y.testzip() is None
    for n, v in (('classes5.dex', n5), ('APK', out.read_bytes())): print(n, 'SHA-256', sha(v))

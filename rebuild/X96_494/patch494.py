"""X96_494: at the start of the app every lens setting is read for the lens in use, whatever camera GCam is looking at on another thread.
patch2(dir): classes2 as smali
  pnt.l    "which side is this camera on" no longer writes LMC's switch while a data sheet is made (X96Side494.set)
  tbt.x    data sheet of a camera: between X96Side494.begin and end; the method itself is x494 now
  tbt      converter of a camera: LMC's settings step only when X96Side494.data says so, then done
patch1(dir): classes as smali: ikh, the list over all cameras announces its converters (X96Side494.list)
patch4(dir): classes4 as smali: LensValue asks X96Side494 for side and suffix; update_data sets through it; c2a: again, before the camera keys are read
patch5(dir): classes5 as smali: X96Side494 is new; acquire: 448d sets the suffix through it, open before a camera opens, start line"""
import re, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
NOTE, TAG = 'X96_494 every lens reads its own settings at the start too (off: x96_side494_off.txt); ', 'X96_493 LUT files read correctly up to white'
L, CAM = 'LX96Side494;->', 'Lmod/Fix/base;->sCam:I'; META = 'Lcom/google/googlex/gcam/StaticMetadata;'
X = """.method public static x(Lpnu;)%s
    .locals 1

    invoke-static {p0}, %sbegin(Lpnu;)V

    :try_start_0
    invoke-static {p0}, Ltbt;->x494(Lpnu;)%s

    move-result-object v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    invoke-static {}, %send()V

    return-object v0

    :catchall_0
    move-exception v0

    invoke-static {}, %send()V

    throw v0
.end method

""" % (META, L, META, L, L)
DATA = """    invoke-static {p1}, %sdata(Lpnu;)Z

    move-result p2

    if-eqz p2, :skip494

    :try_start_494
    invoke-static {p1}, Lmod/update_data;->UpdateData(Lpnu;)V
    :try_end_494
    .catchall {:try_start_494 .. :try_end_494} :catchall_494

    invoke-static {}, %sdone()V

    :skip494
""" % (L, L)
FAIL = """
    :catchall_494
    move-exception p0

    invoke-static {}, %sdone()V

    throw p0
.end method
""" % L


def patch1(d):
    a = Text(Path(d) / 'ikh.smali'); c = '    invoke-direct {v4, v3, p0}, Lcom/google/googlex/gcam/hdrplus/NativeMetadataConverter;-><init>(Lpnu;Lpnv;)V\n'; a.sub(c, '    invoke-static {v3}, %slist(Ljava/lang/Object;)V\n\n' % L + c); a.save()


def patch2(d):
    d = Path(d); a = Text(d / 'pnt.smali'); i, j = a.span('l'); m = a.t[i:j]; put = '    sput v0, %s\n' % CAM; assert m.count(put) == 2 and m.count('    .locals 1\n\n') == 1
    m = m.replace('    .locals 1\n\n', '    .locals 2\n\n    move-object v1, p0\n\n').replace(put, '    invoke-static {v1, v0}, %sset(Ljava/lang/Object;I)V\n' % L); a.t = a.t[:i] + m + a.t[j:]; a.save()
    b = Text(d / 'tbt.smali'); h = '.method public static x(Lpnu;)' + META; b.sub(h, X + h.replace(' x(', ' x494('))
    k = 'constructor <init>(Lpnu;Lpnv;)V'; i = b.t.index(k); j = b.t.index('.end method\n', i); m = b.t[i:j]; u = '    invoke-static {p1}, Lmod/update_data;->UpdateData(Lpnu;)V\n'; assert b.t.count(k) == 1 and m.count(u) == 1 and m.rstrip().endswith('return-void')
    b.t = b.t[:i] + m.replace(u, DATA) + FAIL.lstrip('\n').replace('    :catchall_494', '    :catchall_494', 1) + b.t[j + len('.end method\n'):]; b.save()


def patch4(d):
    d = Path(d); a = Text(d / 'mod/lens/LensValue.smali'); a.t, n = re.subn(r'    sget (v\d+), ' + re.escape(CAM) + '\n', r'    invoke-static {}, %sside()I\n\n    move-result \1\n' % L, a.t); assert n == 5, n
    a.sub('    sget-object v1, Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;\n', '    invoke-static {}, %sback()Ljava/lang/String;\n\n    move-result-object v1\n' % L); a.save()
    b = Text(d / 'mod/update_data.smali'); u = '    sput v1, %s\n' % CAM; assert b.t.count(u) == 4; b.t = b.t.replace(u, '    invoke-static {p0, v1}, %sset(Ljava/lang/Object;I)V\n' % L); b.save()
    c = Text(d / 'MC/c2a.smali'); r = '    invoke-interface {v0}, Ljava/lang/Runnable;->run()V\n'; c.sub(r, r + '\n    invoke-static {}, %sagain()V\n' % L, 'getC2apiPref'); c.save()


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); a.sub(TAG, NOTE + TAG)
    s = '    const-string v0, "mod.lens.LensValue"\n'; e = '    invoke-virtual {v10, v1, v9}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;\n'
    z = a.t.index('    const-string v0, "X96_448d static metadata for camera "'); i = a.t.rindex(s, 0, z); j = a.t.index(e, i) + len(e); assert j < z and a.t[i:j].count('X96SB448D') == 1 and 'aput-object v4, v9, v3' in a.t[i:j] and '.method' not in a.t[i:z]
    a.t = a.t[:i] + '    invoke-static {v4}, %ssuffix(Ljava/lang/String;)V\n' % L + a.t[j:]
    z = a.t.index('    const-string v1, "X96_090 open camera "'); n = '    new-instance v10, Ljava/lang/StringBuilder;\n'; i = a.t.rindex(n, 0, z); assert z - i < 200; a.t = a.t[:i] + '    invoke-static {p2}, %sopen(Ljava/lang/Object;)V\n\n' % L + a.t[i:]; a.save()
    q = sorted((HERE / 'smali').glob('*.smali')); assert [f.name for f in q] and all(f.name.startswith('X96Side494') and not (d / f.name).exists() for f in q)
    for f in q: shutil.copy(f, d / f.name)

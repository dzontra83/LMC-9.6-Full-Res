"""X96_475, classes5 of 473 as smali. patch(dir) edits in place; every spot is matched exactly once.
  tele    zsl186 asks X96Plan475 for the frames of GCam's plan; balET254 / balISO254 skip rule 421b (viewfinder's light) for it
  timer   X96Timer475 starts in begin150 and stops in exif162
  clean   the two classes of 473 compiled again (log text, "Bento always on" per lens), as in 474. The merge shader of 474 is NOT used"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text, n
OLD, NEW, SAME = ('X96Clean473', 'X96Keys473'), ('X96Plan475', 'X96Timer475'), ('X96Keys473$Place',)
MARK = ("; X96_475 85 / 200 mm normal: GCam's plan keeps its own light above viewfinder ISO 3200 (off: x96_teleplan475_off.txt); timer lines while a photo is in work, log on only (off: x96_timer475_off.txt);"
        " merge shader as in 473")


def patch(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_475' not in a.t and 'X96_474' not in a.t; text = lambda k: (HERE / 'smali' / (k + '.smali')).read_text()
    for k in SAME: assert (d / (k + '.smali')).read_text() == text(k), k
    for k in OLD: assert (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text(text(k))
    for k in NEW: assert not (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text(text(k))
    s = n('const-string v2, "x96_zslvf421_tele_off.txt"')
    for m in 'balET254', 'balISO254': a.sub(s, n('''sget-boolean v2, LX96Plan475;->on:Z
        if-nez v2, :cond_8''') + '\n' + s, m)
    for m, w in ('balISO254(JII)I', 'iso'), ('balET254(JII)J', 'et'): a.sub(n('invoke-static {v8, v9, v10, v12}, Lacquire;->' + m), n('invoke-static {v8, v9, v10, v12}, LX96Plan475;->%s(JII)%s' % (w, m[-1])), 'zsl186')
    s = n('''const-string v1, "X96_150 BEGIN new generation"
        invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V'''); a.sub(s, s + '\n' + n('invoke-static {}, LX96Timer475;->begin()V'), 'begin150')
    s = n('invoke-static {p0, p1}, Lacquire;->tc172(Linl;Lcom/google/android/libraries/camera/exif/ExifInterface;)V'); a.sub(s, n('invoke-static {}, LX96Timer475;->done()V') + '\n' + s, 'exif162')
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_473' in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save()

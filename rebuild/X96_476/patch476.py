"""X96_476, classes5 of 475 as smali. patch(dir) edits in place; every spot is matched exactly once.
  input   sq217 (session start, first GR1 photo) calls X96Fast476.go()
  clean   X96Clean473: two helpers no longer private, nothing else"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text, n
OLD, NEW, SAME = ('X96Clean473',), ('X96Fast476',), ('X96Keys473', 'X96Keys473$Place')
MARK = '; X96_476 GR1: 16-bit frames go to the graphics chip without the copy pixel by pixel, same pixels (off: x96_fastinput476_off.txt, then restart)'


def patch(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_476' not in a.t; text = lambda k: (HERE / 'smali' / (k + '.smali')).read_text()
    for k in SAME: assert (d / (k + '.smali')).read_text() == text(k), k
    for k in OLD:
        t = (d / (k + '.smali')).read_text(); o = t
        for s in ('library()[Ljava/lang/String;', 'memory(JI)Ljava/lang/String;'): assert t.count('.method private static ' + s) == 1; t = t.replace('.method private static ' + s, '.method static ' + s)
        assert sorted(t.split('.method ')) == sorted(text(k).split('.method ')) and t != o, k; (d / (k + '.smali')).write_text(text(k))
    for k in NEW: assert not (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text(text(k))
    s = n('invoke-static {}, Lacquire;->gpu235()V'); a.sub(s, s + '\n' + n('invoke-static {}, LX96Fast476;->go()V'), 'sq217')
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_475' in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save()

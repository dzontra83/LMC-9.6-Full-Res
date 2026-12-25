"""X96_474. patch5(dir): classes5 of 473 as smali: the two clean-up classes compiled again, the switch for the old merge shader, version text. patch_lib(bytes): libx96cfa187.so, two texts only:
the merge shader (same length, filled up with line ends; the code copies 5408 bytes and writes the last two line ends itself) and the line its spare switch puts in front of it."""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE / 'glsl'))
from patch467 import Text
from fit import text
CLASSES, SAME = ('X96Clean473', 'X96Keys473'), ('X96Keys473$Place',)
MARK = "; X96_474 GR1: our merge shader does the same in 9 reads per pixel instead of 25 (off: x96_fastmerge474_off.txt, then restart the app)"
LIB = 'lib/arm64-v8a/libx96cfa187.so'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_474' not in a.t
    for k in SAME: assert (d / (k + '.smali')).read_text() == (HERE / 'smali' / (k + '.smali')).read_text(), k
    for k in CLASSES: assert (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text((HERE / 'smali' / (k + '.smali')).read_text())
    old = '"x96_gr1r1240_on.txt"'; assert a.t.count(old) == 1; a.t = a.t.replace(old, '"x96_fastmerge474_off.txt"')
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_473' in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save()


def patch_lib(b):
    i = b.index(b'// X96_219 (Xenius GR1): quad geometry'); n = b.index(b'\0', i) - i; assert n == 5410 and b[i - 1] == 0 and b[i + n - 2:i + n] == b'\n\n' and b.count(b'// X96_219 (Xenius GR1)') == 1
    t = text(n); assert t[-2:] == b'\n\n' and b'\0' not in t
    r = b'#define X96_R 1\n'; assert b.count(r) == 1 and t.count(b'#ifdef X96_O\n') == 1
    o = b[:i] + t + b[i + n:]; o = o.replace(r, b'#define X96_O 1\n'); assert len(o) == len(b); return o

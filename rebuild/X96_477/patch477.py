"""X96_477. patch5(dir): classes5 of 476 as smali, every spot matched exactly once.
  input   X96Fast476 compiled again (the wait comes after the upload)
  tele    X96Tele477.ev after the EV offset of the 85 mm in 50 MP, normal (apply, 231) and HDR+ Enhanced (apply, 469)
  merge   sq217: the spare switch of 240 now turns the old way of reading back on
patch_lib(bytes): libx96cfa187.so, two texts only: the merge shader (same length, filled up with line ends) and the line that switch puts in front of it (as in 474)"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE / 'glsl'))
from patch467 import Text, n
from fit import text as shader
OLD, NEW, SAME = ('X96Fast476',), ('X96Tele477',), ('X96Clean473', 'X96Keys473', 'X96Keys473$Place')
MARK = ('; X96_477 GR1: our merge shader reads every texel once, same formulas (off: x96_fastmerge477_off.txt, then restart), and the graphics chip is not kept waiting for the next frame;'
        ' 85 mm: EV offset down to -0.7 in very little light (off: x96_teledark477_off.txt)')
LIB = 'lib/arm64-v8a/libx96cfa187.so'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_477' not in a.t; text = lambda k: (HERE / 'smali' / (k + '.smali')).read_text()
    for k in SAME: assert (d / (k + '.smali')).read_text() == text(k), k
    for k in OLD: assert (d / (k + '.smali')).exists() and (d / (k + '.smali')).read_text() != text(k); (d / (k + '.smali')).write_text(text(k))
    for k in NEW: assert not (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text(text(k))
    m = re.search(r'^\.method public apply\(Ljava/lang/Object;Ljava/lang/Object;\)Ljava/lang/Object;\n.*?^\.end method\n', a.t, re.S | re.M); f = m[0]
    call = '    invoke-static {v0, v1, v9, p2}, LX96Tele477;->ev(JFLjava/lang/Object;)F\n\n    move-result v9\n\n'
    p = re.compile(r'(    invoke-static \{v9\}, Lacquire;->ev278\(F\)F\n\n    move-result v9\n\n)    if-nez v10, (:\w+)\n\n(    invoke-static \{v0, v1, v9, p2\}, Lacquire;->dark468\(JFLjava/lang/Object;\)F\n\n    move-result v9\n\n)    \2\n'); assert len(p.findall(f)) == 1
    f = p.sub(lambda k: k[1] + '    if-nez v10, :x477\n\n' + k[3] + '    goto ' + k[2] + '\n\n    :x477\n' + call + '    ' + k[2] + '\n', f)
    p = re.compile(r'(    invoke-static \{v0, v1\}, Lacquire;->tev469\(J\)F\n\n    move-result v8\n\n    const/4 v10, 0x0\n\n    cmpl-float v10, v8, v10\n\n    if-eqz v10, :\w+\n\n    add-float/2addr v9, v8\n\n)'); assert len(p.findall(f)) == 1
    f = p.sub(lambda k: k[1] + call, f); a.t = a.t[:m.start()] + f + a.t[m.end():]
    old = '"x96_gr1r1240_on.txt"'; assert a.t.count(old) == 1; a.t = a.t.replace(old, '"x96_fastmerge477_off.txt"')
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_476' in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save()


def patch_lib(b):
    i = b.index(b'// X96_219 (Xenius GR1): quad geometry'); n = b.index(b'\0', i) - i; assert n == 5410 and b[i - 1] == 0 and b[i + n - 2:i + n] == b'\n\n' and b.count(b'// X96_219 (Xenius GR1)') == 1
    t = shader(n); assert t[-2:] == b'\n\n' and b'\0' not in t
    r = b'#define X96_R 1\n'; assert b.count(r) == 1 and t.count(b'#ifdef X96_O\n') == 1
    o = b[:i] + t + b[i + n:]; o = o.replace(r, b'#define X96_O 1\n'); assert len(o) == len(b); return o

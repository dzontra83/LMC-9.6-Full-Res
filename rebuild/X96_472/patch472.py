"""X96_472, classes5 as smali: what changes in X96_471. patch(dir) edits the disassembled classes in place; every spot is matched exactly once.

  still   a still of GCam that is answered with a 50 MP frame says "3A on, exposure mode off", as GCam asked for it and as the camera reports its own stills. 471 passed the
          viewfinder's "exposure mode on" on; GCam's HDR+ library knows its stills by these two values and threw every such photo away (normal mode: one new frame 5 s after
          the shutter, HDR+ Enhanced: nothing saved)
  net     GCam gives such a frame back at once: the library did not take it. From the next photo on GCam's own 12 MP stills are used again (HDR+ Enhanced in the order of 470)"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text, n
CLASSES = ('X96Hold', 'X96Hold$Still', 'X96Pro471')
SAME = ('X96Hold$Fail', 'X96Still471')
MARK = "; X96_472 stills filled with 50 MP frames report the exposure mode GCam asked for (its HDR+ threw them away in 471: HDR+e not saved, normal photo taken again too late)"


def patch(d):
    d = Path(d); a, f, r = Text(d / 'acquire.smali'), Text(d / 'X96F.smali'), Text(d / 'X96R.smali'); assert 'X96_472' not in a.t
    for k in SAME: assert (d / (k + '.smali')).read_text() == (HERE / 'smali' / (k + '.smali')).read_text(), k
    for k in CLASSES: assert (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text((HERE / 'smali' / (k + '.smali')).read_text())
    s = n('''invoke-virtual {v0}, Lpng;->d()J
        move-result-wide v2''')
    for x in f, r: x.sub(s, s + '\n' + n('invoke-static {v2, v3}, LX96Hold;->gone(J)V'), 'close')
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_471' in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK)
    for x in a, f, r: x.save()
    return m[0], m[0] + MARK

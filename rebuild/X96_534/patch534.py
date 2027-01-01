"""X96_534 on 533's classes5, with tools/dex/pysmali.py (no apktool, no D8).
patch5(D)   X96Look533, X96Panel533 in their new form. X96Lut492.start: the shader that knows exposure and WB. acquire: start line"""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
OLD = 'X96_533 sliders for contrast, shadows, saturation, vibrance and tint, in the viewfinder and in the photo (off: x96_look533_off.txt); '
NEW = 'X96_534 exposure and WB too, no crash when the lens changes with the sliders open; ' + OLD


def put(m, a, b): assert m.count(a) == 1, (a, m.count(a)); return m.replace(a, b)
def shader(t): return re.search(r'^\.field static final FS:Ljava/lang/String; = ("[^\n]*")$', t, re.M)[1]


def patch5(D):
    for n in ('X96Look533', 'X96Panel533'): D.new((HERE / ('smali/%s.smali' % n)).read_text())
    old, new = (shader((R / p / 'smali/X96Look533.smali').read_text()) for p in ('X96_533', 'X96_534')); assert old != new
    D.take('LX96Lut492;', put(D.text('LX96Lut492;'), '    const-string v4, %s\n' % old, '    const-string v4, %s\n' % new)); D.take('Lacquire;', put(D.text('Lacquire;'), OLD, NEW))

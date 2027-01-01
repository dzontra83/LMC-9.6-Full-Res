"""X96_525 on 524's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D)        X96Res525 is new: asked at the press of the shutter (acquire.apply) and when the finished picture comes (X96Soft496.y), both times right behind X96Learn524. X96Learn524: press() with its lock in a register of its own (524 crashed there). Start line"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_524 GCam'
NEW = 'X96_525 merge 1 (GR1): last step made for quad frames, moving things keep their detail and colour (off: x96_res525_off.txt); ' + OLD


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t:
        for c, m, w in (('acquire', 'apply', 'press'), ('X96Soft496', 'y', 'tell')):
            p = Path(t) / (c + '.smali'); p.write_text(D.text('L%s;' % c)); assert 'X96Res525' not in p.read_text(); a = Smali(p)
            if c == 'acquire': a.sub(OLD, NEW)
            call = 'invoke-static {}, LX96Learn524;->%s()V' % w; a.swap(m, call, call + '\ninvoke-static {}, LX96Res525;->%s()V' % w); a.save(); ch[c] = D.take('L%s;' % c, p.read_text())
    for n in ('X96Res525', 'X96Learn524'): D.new((HERE / ('smali/%s.smali' % n)).read_text())
    return ch

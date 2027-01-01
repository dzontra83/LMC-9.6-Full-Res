"""X96_524 on 523's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D)        X96Learn524 is new: asked at the press of the shutter (acquire.apply) and when the finished picture comes (X96Soft496.y), both times right behind X96Light521. X96Top523 says a curve only once. Start line"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_523 the tone curve of the settings without a jump to white'
NEW = "X96_524 GCam's example scenes taught with your good photos: little light with lamps in the picture a little darker, the rest as it was (off: x96_learn524_off.txt); what GCam sees goes to the log; " + OLD


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t:
        for c, m, w in (('acquire', 'apply', 'press'), ('X96Soft496', 'y', 'tell')):
            p = Path(t) / (c + '.smali'); p.write_text(D.text('L%s;' % c)); assert 'X96Learn524' not in p.read_text(); a = Smali(p)
            if c == 'acquire': a.sub(OLD, NEW)
            call = 'invoke-static {}, LX96Light521;->%s()V' % w; a.swap(m, call, call + '\ninvoke-static {}, LX96Learn524;->%s()V' % w); a.save(); ch[c] = D.take('L%s;' % c, p.read_text())
    for n in ('X96Learn524', 'X96Top523'): D.new((HERE / ('smali/%s.smali' % n)).read_text())
    return ch

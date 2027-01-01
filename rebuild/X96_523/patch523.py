"""X96_523 on 522's classes5 and classes4, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D5)        X96Light521: where the sun is, for the cloud step; the numbers for the desk go to the log. X96Fine507.go: the sun is handed to the cloud step. X96Top523 is new. Start line
patch4(D4)        LMC's RamPatcher.setToneCurve: the 17 points go through X96Top523.top before they are written into GCam's library"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_522 lamps in GR3 too'
NEW = 'X96_523 the tone curve of the settings without a jump to white: no hard borders around the sun, lamps and clouds (off: x96_top523_off.txt), the sun with a small core and a soft warm glow; ' + OLD
POINTS = 'LMC/getToneCurve;->getToneCurve(I)[D\n\n    move-result-object v0\n'
CALL = 'invoke-static/range {v0 .. v9}, LX96Fine507;->start(JIIIIIIILjava/nio/ByteBuffer;)I\nmove-result v0'


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / 'acquire.smali'; p.write_text(D.text('Lacquire;')); a = Smali(p); a.sub(OLD, NEW); a.save(); ch['acquire'] = D.take('Lacquire;', p.read_text())
        p = Path(t) / 'X96Fine507.smali'; p.write_text(D.text('LX96Fine507;')); assert 'v19' not in p.read_text(); a = Smali(p)
        a.swap('go', CALL, 'move/from16 v19, v8\ninvoke-static {}, LX96Light521;->sun()I\nmove-result v8\nor-int v8, v8, v19\n' + CALL + '\nmove/from16 v8, v19'); a.save(); ch['X96Fine507'] = D.take('LX96Fine507;', p.read_text())
    D.new((HERE / 'smali/X96Light521.smali').read_text()); D.new((HERE / 'smali/X96Top523.smali').read_text()); return ch                     # the whole class: it has a field more
def patch4(D):
    t = D.text('Lcom/RamPatcher;'); i = t.index('.method public setToneCurve()V'); j = t.index('.end method', i); assert t[i:j].count(POINTS) == 1 and 'X96' not in t[i:j]
    return D.take('Lcom/RamPatcher;', t[:i] + t[i:j].replace(POINTS, POINTS + '\n    invoke-static {v0}, LX96Top523;->top([D)[D\n\n    move-result-object v0\n') + t[j:])

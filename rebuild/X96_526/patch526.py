"""X96_526 on 525's classes5 and classes2, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D)        X96Near526 and X96Tint526 are new, X96Learn524 asks for the colour of the light. X96Near526 is asked at the press of the shutter (acquire.apply) and when the finished picture comes (X96Soft496.y), both times right behind
                 X96Res525. Start line
patch2(D)        Ltbt;.q, where GCam copies the phone's table of the lens shading (LensShadingMap) into its own (SpatialGainMap): X96Tint526.how once for a table, every value through X96Tint526.at"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_525 merge 1 (GR1): last step made for quad frames'
NEW = 'X96_526 near things (star, twigs, flowers before a wall) lined up too, GR1 (off: x96_near526_off.txt); 35 mm without green corners and a pink middle, all 50 MP modes (off: x96_tint526_off.txt); what your lamp photos taught counts under lamps only, rooms by day as before 524; ' + OLD
TOP = '.method public final q(Lpro;)Lcom/google/googlex/gcam/SpatialGainMap;\n    .locals 18\n'
ASK = '    :cond_0\n    invoke-virtual {v0}, Landroid/hardware/camera2/params/LensShadingMap;->getColumnCount()I\n'
PUT = '    move/from16 v17, v10\n\n    move/from16 v10, v16\n'


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t:
        for c, m, w in (('acquire', 'apply', 'press'), ('X96Soft496', 'y', 'tell')):
            p = Path(t) / (c + '.smali'); p.write_text(D.text('L%s;' % c)); assert 'X96Near526' not in p.read_text(); a = Smali(p)
            if c == 'acquire': a.sub(OLD, NEW)
            call = 'invoke-static {}, LX96Res525;->%s()V' % w; a.swap(m, call, call + '\ninvoke-static {}, LX96Near526;->%s()V' % w); a.save(); ch[c] = D.take('L%s;' % c, p.read_text())
    for n in ('X96Near526', 'X96Tint526', 'X96Learn524'): D.new((HERE / ('smali/%s.smali' % n)).read_text())
    return ch
def patch2(D):
    t = D.text('Ltbt;'); i = t.index(TOP); j = t.index('.end method', i); m = t[i:j]; assert t.count(TOP) == 1 and m.count(ASK) == 1 and m.count(PUT) == 1 and 'X96' not in m and 'v18' not in m
    m = m.replace('.locals 18', '.locals 19').replace(ASK, '    :cond_0\n    invoke-static/range {p1 .. p1}, LX96Tint526;->how(Lpro;)[F\n\n    move-result-object v18\n\n' + ASK.split('\n', 1)[1])
    m = m.replace(PUT, '    move/from16 v17, v10\n\n    invoke-static/range {v13 .. v18}, LX96Tint526;->at(IIIFI[F)F\n\n    move-result v10\n'); return {'tbt': D.take('Ltbt;', t[:i] + m + t[j:])}

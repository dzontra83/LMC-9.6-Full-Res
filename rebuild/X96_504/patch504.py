"""The exposure bar after a tap to focus, as smali; the same for the vivo X300 Ultra (X96_504) and the OPPO Find X9 Ultra (X9U_026).
patch1   classes.dex    jrw.B: the controls over the viewfinder are made / jrw.z: the panel opens / ila.T: HDR+ begins a photo / ila.x: it has all frames
patch2   classes2.dex   mrp.e: a tap to focus
patch5   classes5.dex   X96Ev504 (new), the press of the shutter, start line"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
for p in ('X96_467', 'X9U_016'): sys.path.insert(0, str(ROOT.parent / p))
from patch016 import Smali
E = 'LX96Ev504;->'
CHANGED = {'classes.dex': {'Ljrw;->B', 'Ljrw;->z', 'Lila;->T', 'Lila;->x'}, 'classes2.dex': {'Lmrp;->e'}, 'classes5.dex': {'Lacquire;->apply', 'Lacquire;->run'}}
SHOT = 'invoke-direct/range {v1 .. v17}, Linb;-><init>(Ltbq;Lind;Landroid/util/DisplayMetrics;Llko;IILhon;Lhoa;Liof;Lcom/google/googlex/gcam/ShotParams;Lils;ZLpro;Lioy;Lpnx;Lmmw;)V'
PRESS = 'invoke-static {}, LX96Glow497;->press()V'


def patch1(d):
    a = Smali(Path(d) / 'jrw.smali'); a.start('B', 'invoke-static {p0}, %sui(Ljrw;)V' % E); a.start('z', 'invoke-static {p0}, %spanel(Ljrw;)V' % E); a.save()
    a = Smali(Path(d) / 'ila.smali'); a.sub('    %s\n' % SHOT, '    %s\n\n    invoke-static {v1}, %sbegin(Ljava/lang/Object;)V\n' % (SHOT, E), 'T'); a.start('x', 'invoke-static {p1}, %send(Ljava/lang/Object;)V' % E); a.save()
def patch2(d): a = Smali(Path(d) / 'mrp.smali'); a.start('e', 'invoke-static {}, %stap()V' % E); a.save()
def patch5(d, old, new):
    d = Path(d); assert not (d / 'X96Ev504.smali').exists(); (d / 'X96Ev504.smali').write_bytes((ROOT / 'smali/X96Ev504.smali').read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub('    %s\n' % PRESS, '    %s\n\n    invoke-static {}, %spress()V\n' % (PRESS, E))
    q = [o for o in (old, old.replace("'", "\\'")) if o in a.t]; assert q, old; a.sub(q[0], new if q[0] == old else new.replace("'", "\\'")); a.save()

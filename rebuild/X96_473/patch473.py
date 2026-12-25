"""X96_473 as smali. patch5(dir): classes5 of 472 gets the three classes of java/src and the version text. patch7(dir): the fast lens switch (camera_fast_restart.lmc, 441/442)
calls X96Clean473.UpdateData instead of mod.update_data.UpdateData. Every spot is matched exactly once."""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text, n
CLASSES = ('X96Clean473', 'X96Keys473', 'X96Keys473$Place')
MARK = "; X96_473 lens switch: values of the last lens that the new one has not are taken out of GCam's library before the patcher runs (off: x96_clean473_off.txt)"


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_473' not in a.t
    for k in CLASSES: assert not (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text((HERE / 'smali' / (k + '.smali')).read_text())
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_472' in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save(); return m[0], m[0] + MARK


def patch7(d):
    f = Path(d) / 'camera_fast_restart.smali'; t = f.read_text(); a = 'const-string v0, "mod.update_data"'; assert t.count(a) == 1 and t.count('"UpdateData"') == 1
    f.write_text(t.replace(a, 'const-string v0, "X96Clean473"'))

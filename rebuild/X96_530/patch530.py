"""X96_530 on 529's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D)        X96Bright530 is new. X96Dark483.release asks it for a frame with half the light, and tells GCam's plan; X96Soft496.y how far the highlights are lifted. acquire: start line
patch_lib        libx96cfa187.so: native/ae530.c in place of ae528.c"""
import importlib.util, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
_s = importlib.util.spec_from_file_location('patch517', R / 'X96_517/patch517.py'); patch517 = importlib.util.module_from_spec(_s); _s.loader.exec_module(patch517)
WAS = 6128                                                                                                  # so long is the code of 528
OLD = 'X96_529 the light changed during a burst'
NEW = 'X96_530 rooms under lamps: bright hair is not burnt, highlights are not lifted to white (off: x96_bright530_off.txt); ' + OLD
# X96Dark483.release: p0 this, v2 the log, v4 what is in the frames, v5 by day, p1 which frame; v6 is free
B529 = '    invoke-static {v2, v4, p1, v5}, LX96Base529;->base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZ)I\n\n    move-result p1\n'
B530 = B529 + '\n    iget v6, p0, LX96Dark483;->room:F\n\n    invoke-static {v2, v4, p1, v5, v6}, LX96Bright530;->base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZF)I\n\n    move-result p1\n'
TOLD = '    invoke-static {v7, v8, v0, v1}, LX96Dark483;->ask(DFZ)V\n'
KEEP = TOLD + '\n    invoke-static {}, LX96Bright530;->keep()V\n'
# X96Soft496.y: v9 the level of the brightest 0.1 %
HELD = '    invoke-static {}, LX96Light521;->held()Z\n\n    move-result v0\n\n    if-nez v0, :cond_3\n'
LESS = HELD + '\n    invoke-static {v9}, LX96Bright530;->stretch(I)I\n\n    move-result v9\n\n    if-ltz v9, :cond_3\n'


def patch5(D):
    def change(c, *pairs):
        s = D.text('L%s;' % c); assert 'X96Bright530' not in s
        for m, o, n in pairs:
            i = s.index(m) if m else 0; j = s.index('.end method', i) if m else len(s); assert (not m or s.count(m) == 1) and s[i:j].count(o) == 1, (c, m, o, s[i:j].count(o)); s = s[:i] + s[i:j].replace(o, n) + s[j:]
        D.take('L%s;' % c, s)
    change('acquire', ('', OLD, NEW))
    change('X96Dark483', ('.method private release(', B529, B530), ('.method private release(', TOLD, KEEP))
    change('X96Soft496', ('.method public static y(', HELD, LESS))
    D.new((HERE / 'smali/X96Bright530.smali').read_text())


def patch_lib(b, code, at, size):
    """as in patch517.py, on the code of 528"""
    patch517.WAS = WAS; return patch517.patch_lib(b, code, at, size)

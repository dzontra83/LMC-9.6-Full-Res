"""X96_529 on 528's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D)        X96Base529 is new. X96Dark483: choose asks it whether the light changed between the dark and the regular frames, release whether another regular frame is the better reference. X96Light521.press: bit 8. acquire: start line"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
OLD = 'X96_528 rooms under lamps: glitter is no lamp'
NEW = 'X96_529 the light changed during a burst: nothing burnt for that, softer where it is a little over white (off: x96_burnt529_off.txt); ' + OLD
# X96Dark483.choose, where 528 asks for a lamp: v0 this, v1 the log, v3 the shares, v7 frames, v9 the darkest kind, v8 by day; v10 is free
LAMP = '    invoke-static {v1, v3, v7, v9, v8}, LX96Calm528;->glitter(Ljava/lang/StringBuilder;[DIIZ)Z\n'
INFO = '    iget-object %s, %s, LX96Dark483;->info:Ljava/util/ArrayList;\n\n'
ASK = INFO % ('v10', 'v0') + '    invoke-static {v10, v3, v7, v9, v8}, LX96Base529;->shares(Ljava/util/ArrayList;[DIIZ)V\n\n' + LAMP
# X96Dark483.release: p0 this, v2 the log, p1 which frame; v4, v5 are free
TOOK = '    invoke-direct {p0, v2}, LX96Dark483;->choose(Ljava/lang/StringBuilder;)I\n\n    move-result p1\n'
BASE = TOOK + '\n' + INFO % ('v4', 'p0') + '    iget-boolean v5, p0, LX96Dark483;->day:Z\n\n    invoke-static {v2, v4, p1, v5}, LX96Base529;->base(Ljava/lang/StringBuilder;Ljava/util/ArrayList;IZ)I\n\n    move-result p1\n'
ON = '    invoke-static {v2, v3, v1}, LX96Light521;->on(JI)I\n'
SOFT = '    invoke-static {v1}, LX96Base529;->soft(I)I\n\n    move-result v1\n\n' + ON


def patch5(D):
    def change(c, *pairs):
        s = D.text('L%s;' % c); assert 'X96Base529' not in s
        for m, o, n in pairs:
            i = s.index(m) if m else 0; j = s.index('.end method', i) if m else len(s); assert (not m or s.count(m) == 1) and s[i:j].count(o) == 1, (c, m, o, s[i:j].count(o)); s = s[:i] + s[i:j].replace(o, n) + s[j:]
        D.take('L%s;' % c, s)
    change('acquire', ('', OLD, NEW))
    change('X96Dark483', ('.method private choose(', LAMP, ASK), ('.method private release(', TOOK, BASE))
    change('X96Light521', ('.method public static declared-synchronized press(', ON, SOFT))
    D.new((HERE / 'smali/X96Base529.smali').read_text())

"""X96_527 on 526's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D)        X96Day527 is new. X96Corner502.plan asks it: can this place be outside at this hour (out), what does dusk add (more), the line for the log (say); far() may be called from there. Start line"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_526 near things (star, twigs, flowers before a wall) lined up too, GR1'
NEW = 'X96_527 rooms by day are no longer taken for outdoors at dusk (off: x96_day527_off.txt); ' + OLD
# X96Corner502.plan: v4 lens, v5 light, v11 how sure it is outside, v12 how dark (0 daylight, 1 dusk); v22 is new
DEEP = '    invoke-static {v4, v5, v6}, LX96Corner502;->deep(Ljava/lang/String;J)F\n\n    move-result v12\n'
ASK = DEEP + '\n    invoke-static {v4, v5, v6, v11, v12}, LX96Day527;->out(Ljava/lang/String;JFF)F\n\n    move-result v13\n\n    move/from16 v22, v13\n'
ADD = '    int-to-float v4, v4\n\n    mul-float/2addr v4, v12\n'
MORE = '    int-to-float v4, v4\n\n    invoke-static {v4, v12, v13}, LX96Day527;->more(FFF)F\n\n    move-result v4\n'
LATE = '    mul-float/2addr v11, v12\n\n    sput v11, LX96Corner502;->late:F\n'
LESS = '    mul-float/2addr v11, v12\n\n    move/from16 v13, v22\n\n    mul-float/2addr v11, v13\n\n    sput v11, LX96Corner502;->late:F\n'
DUSK = '    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;\n\n    const-string v1, "X96_515 outdoors at dusk ('
SAY = '    move/from16 v0, v22\n\n    const/high16 v1, 0x3f000000\n\n    cmpg-float v0, v0, v1\n\n    if-gez v0, :cond_527\n\n    invoke-static/range {v4 .. v10}, LX96Day527;->say(FJDD)Ljava/lang/String;\n\n    move-result-object v0\n\n    goto :goto_4\n\n    :cond_527\n' + DUSK


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / 'acquire.smali'; p.write_text(D.text('Lacquire;')); a = Smali(p); a.sub(OLD, NEW); a.save(); ch['acquire'] = D.take('Lacquire;', p.read_text())
    s = D.text('LX96Corner502;'); assert 'X96Day527' not in s; i = s.index('.method static plan('); j = s.index('.end method', i); m = s[i:j]; assert '.locals 22\n' in m and 'v22' not in m
    for o, n in (('.locals 22\n', '.locals 23\n'), (DEEP, ASK), (ADD, MORE), (LATE, LESS), (DUSK, SAY)): assert m.count(o) == 1, o; m = m.replace(o, n)
    s = s[:i] + m + s[j:]; far = '.method private static far(D)'; assert s.count(far) == 1; ch['X96Corner502'] = D.take('LX96Corner502;', s.replace(far, '.method static far(D)'))
    D.new((HERE / 'smali/X96Day527.smali').read_text()); return ch

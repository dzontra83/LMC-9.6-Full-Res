"""X96_470, classes5 as smali: what changes in X96_469. patch(dir) edits the disassembled class in place; every spot is matched exactly once.

  light    GR1, all lenses, both HDR modes, not in daylight: when GCam plans a dark frame for lamps, the regular frames now take the light of that dark frame
           (at most 2.3 EV below the plan, ISO 100 at the lowest) instead of half way to it. Until now only with x96_light469_more.txt
                                                                                (half way as in 469: x96_light470_off.txt; all of it off: x96_light469_off.txt)"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text, n
OLD, NOW = 'x96_light469_more.txt', 'x96_light470_off.txt'
MARK = '; X96_470 lamps: all the way to the light of GCam\'s dark frame, up to 2.3 EV (half way as in 469: x96_light470_off.txt)'


def patch(d):
    a = Text(Path(d) / 'acquire.smali'); assert a.t.count(OLD) == 3 and NOW not in a.t
    a.sub(n('''const-string v10, "%s"
        invoke-static {v10}, Lacquire;->flag154(Ljava/lang/String;)Z
        move-result v10
        if-eqz v10, :''' % OLD).rstrip('\n'), n('''const-string v10, "%s"
        invoke-static {v10}, Lacquire;->flag154(Ljava/lang/String;)Z
        move-result v10
        if-nez v10, :''' % NOW).rstrip('\n'), 'hl469')
    a.sub(', off: x96_light469_off.txt, more: %s)"' % OLD, ', off: x96_light469_off.txt, half way as in 469: %s)"' % NOW, 'hiso469')
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_469' in m[0] and 'X96_470' not in m[0]
    new = m[0].replace('regular frames up to 1.3 EV darker, ', 'regular frames darker, ').replace(' (off: x96_light469_off.txt, more: %s)' % OLD, ' (off: x96_light469_off.txt)') + MARK
    assert OLD not in new and len(new) == len(m[0]) - len('up to 1.3 EV ') - len(', more: ' + OLD) + len(MARK)
    a.t = a.t.replace(m[0], new); a.save(); assert OLD not in a.t and a.t.count(NOW) == 3
    return m[0], new

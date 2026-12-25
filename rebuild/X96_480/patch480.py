"""X96_480. patch5(dir): classes5 of 479 as smali. The 85 mm rule of 477 (X96Tele477, darker in very little light) leaves: the EV method is again that of 476, instruction by instruction"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'X96_467'))
from patch467 import Text
CALL = '    invoke-static {v0, v1, v9, p2}, LX96Tele477;->ev(JFLjava/lang/Object;)F\n\n    move-result v9\n\n'
NOTE = '85 mm: EV offset down to -0.7 in very little light (off: x96_teledark477_off.txt)'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert a.t.count(CALL) == 2
    a.t, k = re.subn(r'    if-nez v10, (:\w+)\n\n((?:(?!\n    :).)*?->dark468\(JFLjava/lang/Object;\)F\n\n    move-result v9\n\n)    goto (:\w+)\n\n    \1\n' + re.escape(CALL), lambda m: '    if-nez v10, %s\n\n%s' % (m[3], m[2]), a.t, flags=re.S); assert k == 1
    a.t = a.t.replace(CALL, ''); assert 'X96Tele477' not in a.t and a.t.count('X96_477 ' + NOTE) == 1
    a.t = a.t.replace('X96_477 ' + NOTE, 'X96_480 85 mm: the rule of 477 for very little light is gone'); a.save(); (d / 'X96Tele477.smali').unlink()

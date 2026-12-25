"""X96_482. patch5(dir): classes5 of 481 as smali. The 85 mm rule of 477 (X96Tele477, darker in very little light) is back at the same two places: the EV method is again that of 477 to 479, instruction by instruction"""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / 'X96_467'))
from patch467 import Text
CALL = '    invoke-static {v0, v1, v9, p2}, LX96Tele477;->ev(JFLjava/lang/Object;)F\n\n    move-result v9\n\n'
GONE = 'X96_480 85 mm: the rule of 477 for very little light is gone'
BACK = 'X96_482 85 mm: EV offset down to -0.7 in very little light, as in 477 to 479 (off: x96_teledark477_off.txt)'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96Tele477' not in a.t and not (d / 'X96Tele477.smali').exists() and a.t.count(GONE) == 1 and 'X96_481 highlight stretch' in a.t
    (d / 'X96Tele477.smali').write_text((R / 'X96_479/smali/X96Tele477.smali').read_text())
    m = re.search(r'^\.method public apply\(Ljava/lang/Object;Ljava/lang/Object;\)Ljava/lang/Object;\n.*?^\.end method\n', a.t, re.S | re.M); f = m[0]
    f, k = re.subn(r'(    invoke-static \{v9\}, Lacquire;->ev278\(F\)F\n\n    move-result v9\n\n)    if-nez v10, (:\w+)\n\n(    invoke-static \{v0, v1, v9, p2\}, Lacquire;->dark468\(JFLjava/lang/Object;\)F\n\n    move-result v9\n\n)    \2\n',
                   lambda q: q[1] + '    if-nez v10, :x477\n\n' + q[3] + '    goto ' + q[2] + '\n\n    :x477\n' + CALL + '    ' + q[2] + '\n', f); assert k == 1                                     # normal photo
    f, k = re.subn(r'    invoke-static \{v0, v1\}, Lacquire;->tev469\(J\)F\n\n    move-result v8\n\n    const/4 v10, 0x0\n\n    cmpl-float v10, v8, v10\n\n    if-eqz v10, :\w+\n\n    add-float/2addr v9, v8\n\n', lambda q: q[0] + CALL, f); assert k == 1     # HDR+ Enhanced
    a.t = a.t[:m.start()] + f + a.t[m.end():]; a.t = a.t.replace(GONE, BACK); a.save()

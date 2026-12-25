"""X96_468, classes5 as smali: what changes in X96_467. patch(dir) edits the disassembled classes in place; every spot is matched exactly once.

35 mm in 50 MP only:
  plan   GCam's own exposure plan is used in the dark too, in both HDR modes. Until now it was refused as soon as the viewfinder went above ISO 3200
         (HDR+ Enhanced) or the planned frames above 50 ms (normal), and our viewfinder rule exposed 4-7 times more than GCam wanted for the highlights
                                                                                                             (off: x96_plan468_off.txt)
  dark   EV offset in very dark scenes down to -1.3 (was -0.12 normal, -0.3 HDR+ Enhanced)  (off: x96_dark468_off.txt, more, -1.85: x96_dark468_more.txt)
all lenses:
  first  the first 50 MP photo after the app start goes out as 9 frames + the rest, as before 467                 (off: x96_first468_off.txt)"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text, n
MARK = ('; X96_468 main 50 MP in the dark: exposure plan of GCam accepted in both HDR modes (off: x96_plan468_off.txt), EV down to -1.3 '
        '(off: x96_dark468_off.txt, -1.85: x96_dark468_more.txt), first 50 MP photo after the app start 9 + rest (off: x96_first468_off.txt)')
NEW = ['plan468', 'etmax468', 'et468', 'iso468', 'cap468', 'vt468', 'dark468', 'first468']


def patch(d):
    a = Text(Path(d) / 'acquire.smali')
    new = {re.search(r' (\w+)\(', m).group(1): m for m in re.findall(r'(?:^#[^\n]*\n)*^\.method .*?^\.end method\n', (HERE / 'smali/methods.smali').read_text(), re.S | re.M)}
    assert list(new) == NEW, list(new)
    x, y = a.span('loss467'); a.t = a.t[:y] + ''.join('\n' + m for m in new.values()) + a.t[y:]

    # plan: viewfinder check as on the tele lenses (ISO 1-65535, up to 1 s), then the plan's own limits stay (ISO 50-3200, up to 200 ms)
    a.sub(n('''invoke-static {}, Lacquire;->teleExp158()Z
        move-result v0
        if-nez v0, :cond_0'''), n('''invoke-static {}, Lacquire;->teleExp158()Z
        move-result v0
        if-nez v0, :cond_0
        invoke-static {}, Lacquire;->plan468()Z
        move-result v0
        if-nez v0, :cond_0'''), 'vf158')
    a.sub(n('const-wide/32 v10, 0x2faf080'), n('''invoke-static {}, Lacquire;->etmax468()J
        move-result-wide v10'''), 'zsl186')
    a.sub(n('''invoke-static {v8, v9, v10, v12}, Lacquire;->balISO254(JII)I
        move-result v13'''), n('''invoke-static {v8, v9, v10, v12}, Lacquire;->balISO254(JII)I
        move-result v13
        invoke-static {v13}, Lacquire;->cap468(I)I
        move-result v13'''), 'zsl186')
    key = 'sget-object v1, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;'
    for lab, et, iso in ('    :goto_1\n', 'v8', 'v9'), ('    :goto_2\n', 'v6', 'v7'):      # two groups: the regular (longer) one; one group
        a.sub(lab + n(key), lab + n('''invoke-static {ET, ISO}, Lacquire;->et468(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
            move-result-object v10
            invoke-static {ET, ISO}, Lacquire;->iso468(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
            move-result-object ISO
            move-object ET, v10'''.replace('ISO}', iso + '}').replace('object ISO', 'object ' + iso).replace('ET', et)) + '\n' + n(key), 'bracket149')

    # EV offset (v0, v1 = light in the viewfinder, v9 = offset, p2 = slider): HDR+ Enhanced, then normal (v10 = 0: 35 mm, 1: tele)
    a.sub(n('''const v9, -0x41666666    # -0.3f
        goto/16 :goto_10'''), n('''const v9, -0x41666666    # -0.3f
        invoke-static {}, Lacquire;->vt468()J
        move-result-wide v0
        invoke-static {v0, v1, v9, p2}, Lacquire;->dark468(JFLjava/lang/Object;)F
        move-result v9
        goto/16 :goto_10'''), 'apply')
    a.sub('    :goto_f\n' + n('''invoke-static {v9}, Lacquire;->ev278(F)F
        move-result v9'''), '    :goto_f\n' + n('''invoke-static {v9}, Lacquire;->ev278(F)F
        move-result v9
        if-nez v10, :goto_10
        invoke-static {v0, v1, v9, p2}, Lacquire;->dark468(JFLjava/lang/Object;)F
        move-result v9'''), 'apply')

    # burst
    a.sub(n('''const/4 v4, 0x0
        invoke-static {}, Lacquire;->he()Z
        move-result v0
        if-nez v0, :cond_0'''), n('''const/4 v4, 0x0
        invoke-static {}, Lacquire;->first468()Z
        move-result v0
        if-nez v0, :cond_0
        invoke-static {}, Lacquire;->he()Z
        move-result v0
        if-nez v0, :cond_0'''), 'whole467')

    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_467' in m[0] and 'X96_468' not in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save()
    return m[0], m[0] + MARK

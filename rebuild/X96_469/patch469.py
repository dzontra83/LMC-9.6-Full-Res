"""X96_469, classes5 as smali: what changes in X96_468. patch(dir) edits the disassembled classes in place; every spot is matched exactly once.

  light    GR1, all lenses, both HDR modes, not in daylight: when GCam plans a dark frame for lamps, the regular frames are taken darker (half way in stops
           to the dark frame, at most 1.3 EV) by ISO, and the dark end of the photo follows them (one byte in GCam's library, only for these shots). GR1's
           merge has no code for the dark frame, so everything the regular frames cut off stayed white
                                                                                (off: x96_light469_off.txt, all the way: x96_light469_more.txt)
  85 / 200 GCam's own plan also when its frames are longer than 50 ms in the normal mode, as on the 35 mm since 468      (off: x96_teleplan469_off.txt)
           HDR+ Enhanced gets the EV offset of the normal mode, -0.3, not in daylight                                    (off: x96_teleev469_off.txt)
  face     HDR+ Enhanced in GR1, evening light: a face (a painted one counts) no longer makes the whole photo 2-3x brighter  (off: x96_face469_off.txt)
  14 mm    first normal photo after opening at most 1/50 s: at exactly 1/30 s vivo's camera driver crashed (2 of 8)       (off: x96_uwfirst469_off.txt)"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text, n
MARK = ('; X96_469 GR1 lamps and bright spots outside daylight: regular frames up to 1.3 EV darker, dark end of the photo follows (off: x96_light469_off.txt, '
        'more: x96_light469_more.txt), 85 / 200 mm exposure plan of GCam above 50 ms (off: x96_teleplan469_off.txt), HDR+e EV as in normal mode '
        '(off: x96_teleev469_off.txt), HDR+e in dim light without face brightening (off: x96_face469_off.txt), 14 mm first photo max 1/50 s (off: x96_uwfirst469_off.txt)')
NEW = ['tplan469', 'hl469', 'hiso469', 'het469', 'new469', 'iso469', 'base469', 'mem469', 'code469', 'pres469', 'tev469', 'face469', 'uw469']
CLASS = 'X96Faces'


def patch(d):
    d = Path(d); a = Text(d / 'acquire.smali')
    new = {re.search(r'^\.method [^\n]*? (\w+)\(', m, re.M).group(1): m for m in re.findall(r'(?:^#[^\n]*\n)*^\.method .*?^\.end method\n', (HERE / 'smali/methods.smali').read_text(), re.S | re.M)}
    assert list(new) == NEW, list(new)
    x, y = a.span('first468'); a.t = a.t[:y] + ''.join('\n' + m for m in new.values()) + a.t[y:]
    assert not (d / (CLASS + '.smali')).exists(); (d / (CLASS + '.smali')).write_text((HERE / 'smali' / (CLASS + '.smali')).read_text())

    # 85 / 200 mm: plan up to 100 ms
    a.sub(n('''invoke-static {}, Lacquire;->plan468()Z
        move-result v0
        if-eqz v0, :cond_0'''), n('''invoke-static {}, Lacquire;->plan468()Z
        move-result v0
        if-nez v0, :long469
        invoke-static {}, Lacquire;->tplan469()Z
        move-result v0
        if-eqz v0, :cond_0
        :long469
        nop'''), 'etmax468')

    # every shot: forget the last one (before anything can return)
    a.sub('    .locals 13\n', '    .locals 13\n\n' + n('invoke-static {}, Lacquire;->new469()V'), 'bracket149')
    # HDR+ Enhanced, two groups: v8 / v9 = shutter / ISO of the regular frames, v4 = their light in the plan; the plan's ISO (v10) still decides the sharpness band
    a.sub(n('''invoke-static {v8, v9}, Lacquire;->iso468(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
        move-result-object v9
        move-object v8, v10'''), n('''invoke-static {v8, v9}, Lacquire;->iso468(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
        move-result-object v9
        move-object v8, v10
        move-object v10, v9
        invoke-static {v8, v10, v4, v5}, Lacquire;->hiso469(Ljava/lang/Object;Ljava/lang/Object;J)Ljava/lang/Object;
        move-result-object v9
        invoke-static {v8, v10, v4, v5}, Lacquire;->het469(Ljava/lang/Object;Ljava/lang/Object;J)Ljava/lang/Object;
        move-result-object v8'''), 'bracket149')
    a.sub(n('''const-string v1, "X96RISO"
        invoke-interface {v0, v1, v9}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'''), n('''const-string v1, "X96RISO"
        invoke-interface {v0, v1, v10}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'''), 'bracket149')
    # normal shots: v6 / v7, light v2; the plan's ISO moves to v8
    a.sub(n('''invoke-static {v13}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;
        move-result-object v7'''), n('''invoke-static {v13}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;
        move-result-object v8
        invoke-static {v6, v8, v2, v3}, Lacquire;->hiso469(Ljava/lang/Object;Ljava/lang/Object;J)Ljava/lang/Object;
        move-result-object v7
        invoke-static {v6, v8, v2, v3}, Lacquire;->het469(Ljava/lang/Object;Ljava/lang/Object;J)Ljava/lang/Object;
        move-result-object v6'''), 'zsl186')
    a.sub(n('''const-string v1, "X96RISO"
        invoke-interface {v0, v1, v7}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'''), n('''const-string v1, "X96RISO"
        invoke-interface {v0, v1, v8}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'''), 'zsl186')

    # the byte in GCam's library: after the sharpness of the shot; when a camera opens for something else than GR1 it goes back
    a.sub(n('invoke-static {}, Lacquire;->dg()V'), n('''invoke-static {}, Lacquire;->dg()V
        const/4 v0, 0x1
        invoke-static {v0}, Lacquire;->pres469(I)V'''), 'fire150')
    a.sub(n('''const-string v1, "X96AE309State"
        invoke-interface {v3, v1}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;'''), n('''const/4 v1, 0x0
        invoke-static {v1}, Lacquire;->pres469(I)V
        const-string v1, "X96AE309State"
        invoke-interface {v3, v1}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;'''), 'apply')

    # noise of HDR+ Enhanced frames by the ISO they really had
    a.rex(r'    :try_start_0\n(?=    new-instance v0, Ljava/lang/StringBuilder;\n)', '    :try_start_0\n' + n('invoke-static {p2}, Lacquire;->iso469(Landroid/util/Pair;)V').replace('\\', r'\\') + '\n', 'gain161')

    # EV offset, HDR+ Enhanced, not the 35 mm (v7 = X96ID, v9 = offset so far, v0 = light for the log line)
    a.sub(n('''const/4 v8, 0x0
        cmpl-float v8, v9, v8
        if-eqz v8, :cond_3e
        const v8, -0x41666666    # -0.3f'''), n('''const-string v6, "5"
        invoke-virtual {v6, v7}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z
        move-result v8
        if-eqz v8, :ev469
        invoke-static {}, Lacquire;->vt468()J
        move-result-wide v0
        invoke-static {v0, v1}, Lacquire;->tev469(J)F
        move-result v8
        const/4 v10, 0x0
        cmpl-float v10, v8, v10
        if-eqz v10, :ev469
        add-float/2addr v9, v8
        goto/16 :goto_10
        :ev469
        const/4 v8, 0x0
        cmpl-float v8, v9, v8
        if-eqz v8, :cond_3e
        const v8, -0x41666666    # -0.3f'''), 'apply')

    # frames of HDR+ Enhanced without faces
    a.sub(n('''invoke-static {p1, p2}, Lacquire;->wrap153(Lpro;Lprw;)Lpro;
        move-result-object v1'''), n('''invoke-static {p1, p2}, Lacquire;->wrap153(Lpro;Lprw;)Lpro;
        move-result-object v1
        invoke-static {v1}, Lacquire;->face469(Lpro;)Lpro;
        move-result-object v1'''), 'apply')

    # 14 mm, first photo (v10 = longest shutter), shutter and ISO half
    for m, lab in ('balET254', 'cond_14'), ('balISO254', 'cond_13'):
        a.sub('    :%s\n' % lab + n('cmp-long v4, v8, v10'), '    :%s\n' % lab + n('''invoke-static {v10, v11}, Lacquire;->uw469(J)J
            move-result-wide v10
            cmp-long v4, v8, v10'''), m)

    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_468' in m[0] and 'X96_469' not in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save()
    return m[0], m[0] + MARK

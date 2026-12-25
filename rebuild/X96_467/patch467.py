"""X96_467, classes5 as smali: what changes in X96_466. patch(dir) edits the disassembled classes in place; every spot is matched exactly once.

  menu   the Experimental button, its menu class X96E and the menu settings behind the switches are gone (switches = Download files only)
  log    the Log button of the 50 MP mode menu is a real on / off switch; off = nothing is written, no logcat, no diagnostics
  wait   vivo key 40: write and wait only when the value changes, never on the main thread, kept while the activity is rebuilt (lens switch);
         the next camera opens 150 ms after the stop at the earliest (was 400 and more);
         the logcat of leaving the app runs beside it, not in front of it; no 300 ms before the 50 MP <-> DCG restart
         (off: x96_wait467_off.txt)
  burst  a normal 50 MP shot goes out in one piece instead of 9 + the rest around GCam's own two frames; "you can move the phone" as soon as
         the last frame is in. 9 at once as before: first shot of a camera session on 14 / 200 mm, and on a lens that lost a frame until
         the app restarts                                                                                     (off: x96_burst467_off.txt)"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARK = ('; X96_467 Experimental menu gone, log on / off, key40 waits only on a change (off: x96_wait467_off.txt), '
        'normal 50 MP burst in one piece (off: x96_burst467_off.txt)')
LOG_ON = '''    invoke-static {}, Lacquire;->lvl225()I

    move-result v0

    if-nez v0, :log467

    return-void

    :log467
'''


def n(s): return '\n\n'.join('    ' + x.strip() for x in s.strip().split('\n') if x.strip()) + '\n'


class Text:
    def __init__(s, path): s.p, s.t = path, path.read_text()
    def save(s): s.p.write_text(s.t)
    def span(s, name):
        m = [x for x in re.finditer(r'^\.method [^\n]*? ?%s\(.*?^\.end method\n' % re.escape(name), s.t, re.S | re.M)]
        assert len(m) == 1, (name, len(m)); return m[0].span()
    def sub(s, old, new, within=None):
        a, b = s.span(within) if within else (0, len(s.t)); part = s.t[a:b]
        assert part.count(old) == 1, (within, part.count(old), old[:200]); s.t = s.t[:a] + part.replace(old, new) + s.t[b:]
    def rex(s, pat, new, within=None):
        a, b = s.span(within) if within else (0, len(s.t)); part, k = re.subn(pat, new, s.t[a:b], flags=re.S)
        assert k == 1, (within, k, pat[:200]); s.t = s.t[:a] + part + s.t[b:]


def patch(d):
    d = Path(d); a = Text(d / 'acquire.smali')
    # whole methods: gate gate0 lvl225 log225 lg marker153 replaced, in467 whole467 loss467 added after lg
    new = {re.search(r' (\w+)\(', m).group(1): m for m in re.findall(r'(?:^#[^\n]*\n)*^\.method .*?^\.end method\n', (HERE / 'smali/methods.smali').read_text(), re.S | re.M)}
    assert list(new) == ['gate', 'gate0', 'lvl225', 'log225', 'lg', 'marker153', 'in467', 'whole467', 'loss467'], list(new)
    for k, m in new.items():
        x, y = a.span('lg' if k.endswith('467') else k); a.t = a.t[:x] + (a.t[x:y] + '\n' + m if k.endswith('467') else m) + a.t[y:]
    for k in ('X96Key', 'X96Dump'): (d / (k + '.smali')).write_text((HERE / 'smali' / (k + '.smali')).read_text())

    # menu
    a.sub(n('''const-string v1, "Experimental"
        new-instance v5, LX96E;
        invoke-direct {v5}, LX96E;-><init>()V
        invoke-virtual {v0, v1, v5}, Landroid/app/AlertDialog$Builder;->setPositiveButton(Ljava/lang/CharSequence;Landroid/content/DialogInterface$OnClickListener;)Landroid/app/AlertDialog$Builder;''') + '\n', '', 'mode217')
    a.rex(r'const-string v1, "Log: Light"\n\n    if-eqz v2, (:\w+)\n\n    const-string v1, "Log: Off"\n\n    const/4 v5, 0x1\n\n    if-ne v2, v5, \1\n\n    const-string v1, "Log: Full"',
          r'const-string v1, "Log: Off"\n\n    if-eqz v2, \1\n\n    const-string v1, "Log: On"', 'mode217')
    (d / 'X96E.smali').unlink()

    # log off = no diagnostics either
    # (not dg: under its log line it also sets the per-ISO sharpness of the 50 MP merge - sh219 and SharpCoeff)
    for m in ('mem259', 'exit259'): a.rex(r'(    :try_start_0\n)', lambda q: q.group(1) + LOG_ON + '\n', m)
    a.rex(r'(    :try_start_0\n)(    const-string v0, "x96_logcat258_off\.txt"\n\n    invoke-static \{v0\}, Lacquire;->flag154\(Ljava/lang/String;\)Z\n\n    move-result v0\n\n    if-nez v0, (:\w+)\n)',
          r'\1    invoke-static {}, Lacquire;->lvl225()I\n\n    move-result v0\n\n    if-eqz v0, \3\n\n\2', 'dump258')
    a.rex(r'(    const-string v1, "x96p"\n\n    invoke-interface \{v0, v1\}, Ljava/util/Map;->get\(Ljava/lang/Object;\)Ljava/lang/Object;\n\n    move-result-object v2\n\n    if-nez v2, (:\w+)\n)',
          r'    invoke-static {}, Lacquire;->lvl225()I\n\n    move-result v1\n\n    if-eqz v1, \2\n\n\1', 'run')
    a.sub(n('invoke-static {p2}, Lacquire;->hp278(Ljava/lang/Object;)V'),
          n('invoke-static {p2}, Lacquire;->hp278(Ljava/lang/Object;)V') + '\n' + LOG_ON.replace('v0', 'v2').replace('return-void', 'return-object p2'), 'apply')
    # 326 (why did the window close early?) is answered: no stack and no logcat on every rebuild of the screen
    a.rex(r'    invoke-static \{\}, Ljava/lang/System;->currentTimeMillis\(\)J\n\n    move-result-wide v2\n\n    const-string v4, "X96L326".*?const-string v4, "quick re-create \(X96_326\)"\n\n    const/4 v5, 0x1\n\n    invoke-static \{v4, v5\}, Lacquire;->dump258\(Ljava/lang/String;Z\)V\n\n    :\w+\n', '', 'apply')

    # leaving the app / rebuilding the screen
    a.rex(r'(    invoke-static \{\}, Lacquire;->stopGyro205\(\)V\n\n)    invoke-static \{\}, Lacquire;->gate0\(\)Ljava/lang/Object;.*?const-string v1, "activity onStop \(X96_326\)"\n\n    const/4 v2, 0x0\n\n    invoke-static \{v1, v2\}, Lacquire;->dump258\(Ljava/lang/String;Z\)V\n\n', lambda q: q.group(1) + n('''
        invoke-static {}, LX96Key;->stopped()V
        const-string v1, "x96zoom"
        invoke-static {v1}, Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;
        move-result-object v1
        const/4 v2, 0x0
        new-array v0, v2, [Ljava/lang/Class;
        const-string v2, "stopinfo"
        invoke-virtual {v1, v2, v0}, Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;
        move-result-object v1
        const/4 v2, 0x0
        new-array v0, v2, [Ljava/lang/Object;
        invoke-virtual {v1, v2, v0}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;
        move-result-object v3
        check-cast v3, Ljava/lang/String;
        const-string v0, "changingConfig=true"
        invoke-virtual {v3, v0}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z
        move-result v0
        if-eqz v0, :leave467
        const-string v0, "x96_wait467_off.txt"
        invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z
        move-result v0
        if-nez v0, :leave467
        const-string v0, "X96_467 screen rebuilt (lens switch): key40 kept"
        goto :said467
        :leave467
        const/4 v0, 0x0
        const/4 v1, 0x0
        invoke-static {v0, v1}, LX96Key;->set(IZ)Ljava/lang/Object;
        move-result-object v2
        new-instance v0, Ljava/lang/StringBuilder;
        invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V
        const-string v1, "X96_142 CameraActivity stopped, key40 reset readback="
        invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
        invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
        invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
        move-result-object v0
        const-string v1, "activity onStop (X96_326)"
        invoke-static {v1}, LX96Dump;->start(Ljava/lang/String;)V
        :said467
        invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
        invoke-static {v3}, Lacquire;->lg(Ljava/lang/String;)V''') + '\n', 'apply')
    # back in the app: main thread, so write only; open / session wait for the rest
    a.rex(r'    invoke-static \{\}, Lacquire;->gate\(\)Ljava/lang/Object;\n(\n    move-result-object v2\n\n    new-instance v0, Ljava/lang/StringBuilder;\n\n    invoke-direct \{v0\}, Ljava/lang/StringBuilder;-><init>\(\)V\n\n    const-string v1, "X96_142 CameraActivity started)',
          r'    const/4 v2, 0x1\n\n    const/4 v3, 0x0\n\n    invoke-static {v2, v3}, LX96Key;->set(IZ)Ljava/lang/Object;\n\1', 'apply')
    # 50 MP <-> DCG button: commit() has already written the settings
    a.sub(n('''const/16 v2, 0x12c
        int-to-long v2, v2
        invoke-static {v2, v3}, Ljava/lang/Thread;->sleep(J)V'''), n('''const-string v2, "x96_wait467_off.txt"
        invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z
        move-result v2
        if-eqz v2, :go467
        const-wide/16 v2, 0x12c
        invoke-static {v2, v3}, Ljava/lang/Thread;->sleep(J)V
        :go467'''), 'rst')

    # burst: v5 = frames in total, v4 = at once, v10 = camera session
    a.sub(n('const/16 v4, 0x9'), n('''const/16 v4, 0x9
        invoke-static {v10}, Lacquire;->whole467(Ljava/lang/Object;)Z
        move-result v3
        if-eqz v3, :group467
        const/16 v4, 0x1c
        :group467'''), 'fire150')
    a.sub(n('''invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
        move-result-object v1
        invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V'''), n('''invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
        move-result-object v1
        invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V
        invoke-static {}, Lacquire;->in467()V'''), 'accept150')
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_466' in m[0] and 'X96_467' not in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save()

    c = Text(d / 'X96C.smali'); loss = n('invoke-static {}, Lacquire;->loss467()V')
    c.rex(r'(    const-string v1, "X96W411"\n\n    invoke-interface \{v0, v1\}, Ljava/util/Map;->remove\(Ljava/lang/Object;\)Ljava/lang/Object;\n)', lambda q: q.group(1) + '\n' + loss, 'onCaptureBufferLost')
    c.rex(r'(    invoke-virtual \{p3\}, Landroid/hardware/camera2/CaptureFailure;->getReason\(\)I\n\n    move-result (v\d+)\n\n    if-nez \2, :\w+\n)', lambda q: q.group(1) + '\n' + loss, 'onCaptureFailed')
    c.save()

    v = Text(d / 'X96V.smali')
    v.rex(r'(    :try_start_0\n)', lambda q: q.group(1) + LOG_ON + '\n', 'trace152')
    v.sub(n('''const-string v0, "x96_af_full_log.txt"
        invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z
        move-result v0
        const/4 v0, 0x1'''), n('const/4 v0, 0x1'), 'rz')
    v.save()
    return m[0], m[0] + MARK

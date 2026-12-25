"""X96_483. patch5(dir): classes5 of 482 as smali
  dark frames  X96Dark483 (new) and ten calls to it: apply ("raw", "noise", GCam's shot and exposure settings), zsl186, bracket149, fire150, accept150 (2), clear150
  merge        X96Text478 (new text), X96Merge478, X96Merge478$Frame (two test frames of another light)
patch_lib(bytes): libx96cfa187.so of 482: the text of the merge shader (glsl/merge483.glsl), same length"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_478')); sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch478 import LIB, PRE, SIZE, fitted, gcam_program, program
from patch467 import Text
NEW, OLD, SAME = ('X96Dark483',), ('X96Text478', 'X96Merge478', 'X96Merge478$Frame'), ('X96Timer475', 'X96Clean473', 'X96Keys473', 'X96Keys473$Place', 'X96Fast476', 'X96Tele477')
TAG = 'X96_482 85 mm:'
NOTE = ('X96_483 GR1, dark place, something blown in the viewfinder: six frames of the burst are darker (1/8, 1/4, 1/2 of the light, two each), the darkest kind that is needed becomes the reference'
        ' and the white of the photo (off: x96_dark483_off.txt);')
C = '    invoke-static {%s}, LX96Dark483;->%s\n\n'


def shader(): return fitted('X96_483')


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96Dark483' not in a.t; text = lambda k: (HERE / 'smali' / (k + '.smali')).read_text()
    for k in SAME: assert (d / (k + '.smali')).read_text() == text(k), k
    for k in OLD: assert (d / (k + '.smali')).exists() and (d / (k + '.smali')).read_text() != text(k); (d / (k + '.smali')).write_text(text(k))
    for k in NEW: assert not (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text(text(k))
    ap = 'apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'
    m = re.search(r'^\.method public %s\n.*?^\.end method\n' % re.escape(ap), a.t, re.S | re.M); f = m[0]
    def one(old, new):
        nonlocal f; assert f.count(old) == 1, (f.count(old), old); f = f.replace(old, new)
    one('    invoke-static {p2}, Lacquire;->portrait164(Ljava/lang/Object;)V\n\n    invoke-static {p1}, Lacquire;->bento192', C % ('p1', 'shot(Ljava/lang/Object;)V') + '    invoke-static {p2}, Lacquire;->portrait164(Ljava/lang/Object;)V\n\n    invoke-static {p1}, Lacquire;->bento192')
    k = re.findall(r'    instance-of v1, p1, Lcom/google/googlex/gcam/AeShotParams;\n\n    if-eqz v1, :\w+\n\n', f); assert len(k) == 1; one(k[0], k[0] + C % ('', 'base()V'))
    k = re.findall(r'    const-string v1, "noise"\n\n    invoke-virtual \{v1, p1\}, Ljava/lang/Object;->equals\(Ljava/lang/Object;\)Z\n\n    move-result v1\n\n    if-eqz v1, :\w+\n\n', f); assert len(k) == 1
    one(k[0], k[0] + C % ('p2', 'noise(Ljava/lang/Object;)Ljava/lang/Object;') + '    move-result-object p2\n\n')
    k = '    invoke-static {p2}, Lacquire;->hp278(Ljava/lang/Object;)V\n\n'; one(k, k + C % ('p2', 'look(Ljava/lang/Object;)V'))
    a.t = a.t[:m.start()] + f + a.t[m.end():]
    plan = C % ('p0, v6, v7', 'plan(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/Object;Ljava/lang/Object;)V')
    a.rex(r'(    const-string v1, " \(GCam PSL plan x1\.0, larger group\)"\n\n    invoke-virtual \{v12, v1\}, [^\n]*\n\n    invoke-virtual \{v12\}, Ljava/lang/StringBuilder;->toString\(\)Ljava/lang/String;\n\n    move-result-object v1\n\n    invoke-static \{v1\}, Lacquire;->lg\(Ljava/lang/String;\)V\n)(?=    :try_end)',
          lambda q: q[1] + '\n' + plan.rstrip('\n') + '\n', 'zsl186')
    a.rex(r'(    const-string v1, "X96SHORT149"\n\n    invoke-interface \{v0, v1\}, Ljava/util/Map;->remove\(Ljava/lang/Object;\)Ljava/lang/Object;\n\n    const-string v1, "X96BRACKET157"\n\n    invoke-interface \{v0, v1, v1\}, Ljava/util/Map;->put\(Ljava/lang/Object;Ljava/lang/Object;\)Ljava/lang/Object;\n)(?=    :try_end)',
          lambda q: q[1] + '\n' + plan.rstrip('\n') + '\n', 'bracket149')
    a.rex(r'(    :(cond_\w+)\n    invoke-virtual \{v2, v13\}, Ljava/util/ArrayList;->add\(Ljava/lang/Object;\)Z\n\n    add-int/lit8 v1, v1, -0x1\n\n    if-gtz v1, :\2\n\n)', lambda q: q[1] + C % ('v2', 'mix(Ljava/util/List;)V'), 'fire150')
    a.sub('    invoke-virtual {v6, v7}, Ljava/util/concurrent/ConcurrentLinkedQueue;->offer(Ljava/lang/Object;)Z\n\n', C % ('v6, v7, v0', 'offer(Ljava/util/Queue;Lpng;Landroid/media/Image;)V'), 'accept150')
    a.sub('    invoke-static {v7}, LX96Hold;->frame(Lpng;)V\n', '    invoke-static {v7}, LX96Dark483;->frame(Lpng;)V\n', 'accept150')
    a.rex(r'(\.method public static clear150\(\)V\n    \.(?:locals|registers) \d+\n\n)', lambda q: q[1] + C % ('', 'clear()V'), 'clear150')
    assert a.t.count('X96Dark483') == 10 and a.t.count(TAG) == 1; a.t = a.t.replace(TAG, NOTE + ' ' + TAG); a.save()


def patch_lib(b):
    old, new = (fitted(k).encode('ascii') for k in ('X96_479', 'X96_483')); assert len(old) == len(new) == SIZE and b.count(old) == 1 and new[-2:] == b'\n\n' and b'\0' not in new
    i = b.index(old); assert b[i - 1] == b[i + SIZE] == 0; return b[:i] + new + b[i + SIZE:]

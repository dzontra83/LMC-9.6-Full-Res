"""X96_471, classes5 as smali: what changes in X96_470. patch(dir) edits the disassembled classes in place; every spot is matched exactly once.

  order   rear 50 MP, both HDR modes: from the first to the last frame of our burst the camera takes nothing else. Class X96Hold stands in for the camera
          session inside GCam: the viewfinder stops, GCam's own requests wait, the viewfinder comes back when all frames are in
                                                                                                      (as in 470: x96_order471_off.txt)
  native  GCam's own stills (2 in the normal mode, 20 in HDR+ Enhanced) are not taken any more, they are filled with the 50 MP frames; HDR+ Enhanced
          gets the true time, exposure, noise and white balance of every frame                (12 MP stills after the burst: x96_native471_off.txt)
  fast    HDR+ Enhanced sends its burst at once (no first frame alone, no 150 ms behind GCam's stills); file name and sharpness are set
          right after the burst has left, no wait for a second exposure group                 (x96_fast471_off.txt for the last two)"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text, n
NEW = ('X96Hold', 'X96Hold$Still', 'X96Hold$Fail', 'X96Pro471', 'X96Still471')
MARK = ("; X96_471 50 MP burst alone with the camera, viewfinder and GCam's requests wait (off: x96_order471_off.txt), GCam's 12 MP stills replaced by the "
        "50 MP frames (off: x96_native471_off.txt), faster start (off: x96_fast471_off.txt)")
TG = '''
.method public static %s()V
    .locals 1

    :try_start_0
    const-string v0, "x96_fast471_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-%s v0, :cond_0

    invoke-static {}, Lacquire;->tg()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_0
    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method
'''


def patch(d):
    d = Path(d); a, v = Text(d / 'acquire.smali'), Text(d / 'X96V.smali'); assert 'X96_471' not in a.t + v.t
    for k in NEW: assert not (d / (k + '.smali')).exists(); (d / (k + '.smali')).write_text((HERE / 'smali' / (k + '.smali')).read_text())

    # fire150: tg() (file name, sharpness) after the burst instead of before it
    a.sub(n('invoke-static {}, Lacquire;->tg()V'), n('invoke-static {}, Lacquire;->tga471()V'), 'fire150')
    a.sub(n('invoke-static {}, Lacquire;->dg()V'), n('''invoke-static {}, Lacquire;->tgb471()V
        invoke-static {}, Lacquire;->dg()V'''), 'fire150')
    x, y = a.span('tg'); a.t = a.t[:y] + TG % ('tga471', 'eqz') + TG % ('tgb471', 'nez') + a.t[y:]
    # fire150: the list is complete, nothing sent yet
    rm = n('''const-string v3, "X96R329"
        invoke-interface {v9, v3}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;''')
    a.sub(rm, n('invoke-static {v10, v2}, LX96Hold;->arm(Ljava/lang/Object;Ljava/util/List;)V') + '\n' + rm, 'fire150')
    # HDR+ Enhanced goes the way of the normal mode when the burst is alone with the camera
    for r, l, f in ('v3', 'nez v3, :cond_5a', 'x96_wait461_on.txt'), ('v4', 'eqz v4, :cond_5f', 'x96_gfirst366_off.txt'):
        t = '''invoke-static {}, %%s()Z
            move-result %s
            if-%s
            const-string %s, "%s"''' % (r, l, r, f)
        a.sub(n(t % 'Lacquire;->he'), n(t % 'LX96Hold;->slow'), 'fire150')
    a.sub(n('''invoke-static {}, Lacquire;->he()Z
        move-result v0
        if-nez v0, :cond_1'''), n('''invoke-static {}, LX96Hold;->slow()Z
        move-result v0
        if-nez v0, :cond_1'''), 'in467')
    # every frame that is ready for GCam
    a.sub(n('invoke-static {}, Lacquire;->in467()V'), n('''invoke-static {v7}, LX96Hold;->frame(Lpng;)V
        invoke-static {}, Lacquire;->in467()V'''), 'accept150')
    # no wait for a second exposure group when GCam's own request comes in
    a.sub(n('const/16 v12, 0xa'), n('''invoke-static {}, LX96Hold;->polls()I
        move-result v12'''), 'zsl186')
    fire = n('invoke-static {p0, p1}, Lacquire;->fire150(Ljava/lang/Object;Ljava/lang/Object;)V')
    fast = lambda on, r: n('''const/4 %s, %s
        invoke-static {%s}, LX96Hold;->fast(Z)V''' % (r, on, r))
    a.sub('    .locals 2\n', '    .locals 3\n', 'fi'); a.sub(fire, fast('0x1', 'v1') + '\n' + fire + '\n' + fast('0x0', 'v1'), 'fi')
    a.sub(n('move-exception v1'), n('move-exception v1') + '\n' + fast('0x0', 'v2'), 'fi')
    # a still that was filled with a 50 MP frame is no 12 MP picture to build a stand-in from
    a.rex(r'(    \.locals 9\n\n)(    :try_start_0\n)', lambda m: m[1] + n('''invoke-interface {p0}, Lprw;->c()I
        move-result v0
        const/16 v1, 0x1388
        if-le v0, v1, :cond_471
        invoke-interface {p0}, Lprw;->close()V
        const-string v0, "X96_471 no 50 MP frame left for this still of GCam: left out"
        invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
        const/4 v0, 0x0
        return-object v0''') + '\n    :cond_471\n' + m[2], 'sb273')
    # viewfinder requests: put the stand-in into GCam's wrapper; results: the newest one is kept
    v.sub('    .locals 0\n\n', '    .locals 0\n\n' + n('invoke-static {p1}, LX96Hold;->in(Ljava/lang/Object;)V') + '\n', 'hw')
    ci = n('iput v1, v5, LX96V;->ci:I'); v.sub(ci, n('invoke-static {v7}, LX96Hold;->vf(Ljava/lang/Object;)V') + '\n' + ci, 'vf')

    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_470' in m[0] and 'X96_471' not in m[0]
    a.t = a.t.replace(m[0], m[0] + MARK); a.save(); v.save()
    return m[0], m[0] + MARK

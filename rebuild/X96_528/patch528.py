"""X96_528 on 527's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D)        X96Calm528 is new. acquire: it is asked at the press of the shutter; 469's switch stays off when no lamp is in the picture (pres469); start line. X96Dark483: is it a lamp or glitter (choose, few). X96Fine507.go: less of
                 the detail step. X96Soft496.y: the log. X96Corner502.lens may be called from there
patch_lib        libx96cfa187.so: native/ae528.c in place of ae517.c"""
import importlib.util, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
_s = importlib.util.spec_from_file_location('patch517', R / 'X96_517/patch517.py'); patch517 = importlib.util.module_from_spec(_s); _s.loader.exec_module(patch517)
WAS = 5904                                                                                                  # so long is the code of 517
OLD = 'X96_527 rooms by day are no longer taken for outdoors at dusk'
NEW = 'X96_528 rooms under lamps: glitter is no lamp, less evened out, 85 mm not sharpened (off: x96_calm528_off.txt); ' + OLD
CALL = '    invoke-static {}, LX96Near526;->%s()V\n\n'; OURS = '    invoke-static {}, LX96Calm528;->%s()V\n\n'
HL = '    invoke-interface {v0, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;\n\n    move-result-object v3\n\n    if-eqz v3, :cond_1\n\n    const/4 v4, 0x1\n\n    :cond_1\n'
FREE = HL.replace('    const/4 v4, 0x1\n\n', '    sget-boolean v3, LX96Calm528;->free:Z\n\n    if-nez v3, :cond_1\n\n    const/4 v4, 0x1\n\n')
# X96Dark483.choose, before the loop that looks for the brightest kind of frame which holds the lamps: v1 the log, v3 the shares, v7 frames, v9 the darkest kind, v4 = 0
LOOP = '    :cond_b\n    move/from16 v4, v20\n\n    :goto_9\n    if-ge v4, v9, :cond_f\n'
ASK = '    :cond_b\n    move/from16 v4, v20\n\n    iget-boolean v8, v0, LX96Dark483;->day:Z\n\n    invoke-static {v1, v3, v7, v9, v8}, LX96Calm528;->glitter(Ljava/lang/StringBuilder;[DIIZ)Z\n\n    move-result v8\n\n    if-nez v8, :cond_f\n\n    :goto_9\n    if-ge v4, v9, :cond_f\n'
FEW = '    :cond_0\n    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;\n\n    move-result-object v1\n\n    const-string v2, "X96HL469"\n'
FEW2 = FEW.replace('    :cond_0\n', '    :cond_0\n    invoke-static {}, LX96Calm528;->few()V\n\n')
START = '    invoke-static/range {v0 .. v9}, LX96Fine507;->start(JIIIIIIILjava/nio/ByteBuffer;)I\n\n    move-result v0\n'
LESS = '    invoke-static {v7}, LX96Calm528;->lens(I)I\n\n    move-result v7\n\n' + START + '\n    invoke-static {v7}, LX96Calm528;->back(I)I\n\n    move-result v7\n'


def patch5(D):
    ch = {}
    def change(c, *pairs):
        s = D.text('L%s;' % c); assert 'X96Calm528' not in s
        for m, o, n in pairs:
            i = s.index(m) if m else 0; j = s.index('.end method', i) if m else len(s); assert (not m or s.count(m) == 1) and s[i:j].count(o) == 1, (c, m, o, s[i:j].count(o)); s = s[:i] + s[i:j].replace(o, n) + s[j:]
        ch[c] = D.take('L%s;' % c, s)
    change('acquire', ('', OLD, NEW), ('', CALL % 'press', CALL % 'press' + OURS % 'press'), ('.method public static pres469(I)V', HL, FREE))
    change('X96Corner502', ('', '.method private static lens()', '.method static lens()'))
    change('X96Dark483', ('.method private choose(', LOOP, ASK), ('.method static few(', FEW, FEW2))
    change('X96Fine507', ('.method public static declared-synchronized go(', START, LESS))
    change('X96Soft496', ('.method public static y(', CALL % 'tell', CALL % 'tell' + OURS % 'tell'))
    D.new((HERE / 'smali/X96Calm528.smali').read_text()); return ch


def patch_lib(b, code, at, size):
    """as in patch517.py, on the code of 517"""
    patch517.WAS = WAS; return patch517.patch_lib(b, code, at, size)

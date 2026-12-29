"""X96_517 on 516's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D5)        lamps in GR1: X96Dark483 hands the limit for the room over (X96Room517, new) and tells what came of it; SR and GR3 look at their frames in little light too (X96Sharp490.dim)
patch_lib         libx96cfa187.so: native/ae517.c in place of ae516.c"""
import struct, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
LIB = 'lib/arm64-v8a/libx96cfa187.so'; TOUCHED = ('X96Dark483', 'X96Sharp490', 'acquire')
OLD = 'X96_516 200 MP and ER are gone; '
NEW = 'X96_517 lamps in GR1: the room is planned not so far over them, so that they keep their shape and colour (off: x96_lamproom517_off.txt), SR and GR3 leave blurred frames out in little light like GR1 (off: x96_dimblur517_off.txt); ' + OLD


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        for c in TOUCHED: (t / (c + '.smali')).write_text(D.text('L%s;' % c))
        a = Smali(t / 'acquire.smali'); a.sub(OLD, NEW); a.save()
        # ---- a lamp made a dark frame the reference: how bright the room may be planned
        a = Smali(t / 'X96Dark483.smali'); a.locals('ask', 11); a.start('ask', 'move v10, p2')
        most = 'const/16 p2, 0x1c\ninvoke-static {p2, v1, v2}, LX96Dark483;->put(ID)V'; a.swap('ask', most, most + '\ninvoke-static {v10, p3}, LX96Room517;->limit(FZ)V')
        yes = 'sget-object v2, Ljava/util/Locale;->US:Ljava/util/Locale;\ncmpg-float v3, v1, p0'; a.swap('told', yes, 'invoke-static {}, LX96Room517;->tell()V\n' + yes); a.save()
        # ---- blurred frames: 1 GR1 (516), 2 SR and GR3
        a = Smali(t / 'X96Sharp490.smali')
        a.swap('dim', 'xor-int/lit8 v0, v0, 0x1\nconst/16 v1, 0x492', 'xor-int/lit8 v0, v0, 0x1\nconst-string v1, "x96_dimblur517_off.txt"\ninvoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z\nmove-result v1\n'
               'if-nez v1, :x517\nor-int/lit8 v0, v0, 0x2\n:x517\nconst/16 v1, 0x492'); a.save()
        for c in TOUCHED: ch[c] = D.take('L%s;' % c, (t / (c + '.smali')).read_text())
    D.new((HERE / 'smali/X96Room517.smali').read_text()); return ch


AT, OFF, WAS = 0x269900, 0x29900, 5648                                                                     # where the code is, the same in the file; so long is that of 516
def patch_lib(b, code, at, size):
    """as in patch516.py"""
    b = bytearray(b); u = lambda f, o: struct.unpack_from(f, b, o); ph, sh = u('<QQ', 32); n, = u('<H', 56); m, = u('<H', 60); assert sh == OFF + WAS and AT <= at < AT + len(code) and m == 21 and len(b) == sh + 64 * m, (sh - OFF, m)
    seg = {u('<IIQ', ph + 56 * k): ph + 56 * k for k in range(n)}; last = seg[1, 5, 0x28000]; assert u('<QQQQ', last + 16) == (0x268000, 0x268000, sh - 0x28000, sh - 0x28000)
    code += bytes(-len(code) % 8); table = bytearray(b[sh:]); out = b[:OFF] + code; assert len(out) - 0x28000 < 0x4000
    struct.pack_into('<QQ', out, last + 32, len(out) - 0x28000, len(out) - 0x28000); struct.pack_into('<Q', out, 40, len(out))
    s = 64 * 20; assert struct.unpack_from('<QQQ', table, s + 16) == (AT, OFF, WAS); struct.pack_into('<Q', table, s + 32, len(code))
    dyn, st = 0x28ea0, 0x290e0; e, = [dyn + 24 * k for k in range(24) if out[st + struct.unpack_from('<I', out, dyn + 24 * k)[0]:].startswith(b'Java_X96Cfa187_d\0')]; i, a, z = struct.unpack_from('<HQQ', out, e + 6); assert i == 20 and AT <= a < AT + WAS
    struct.pack_into('<QQ', out, e + 8, at, size); return bytes(out + table)

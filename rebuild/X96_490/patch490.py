"""X96_490. patch5(dir): classes5 of 489 as smali; patch_lib(lib, code, at, size): libx96cfa187.so with native/ae490.c in place of ae485.c
  X96Sharp490, X96Lamp490, X96Move490   new
  acquire    apply: every photo asks X96Sharp490 and X96Lamp490 after all that was there; every viewfinder RAW goes to X96Lamp490 and X96Move490 as well
             zsl186, bracket149: shutter and ISO of the regular frames pass X96Move490 before the highlight rules (469 to 486) see them
             crg212: the strength of the noise reduction passes X96Sharp490.luma; run: start line
  X96Hold    gone: a frame our own part let go is no sign that GCam does not like our frames"""
import shutil, struct, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
LIB = 'lib/arm64-v8a/libx96cfa187.so'
AT, OFF, OLD = 0x269900, 0x29900, 1144                       # where ae485.c is, the same in the file, its size
TAG = 'X96_489 right frame count on every lens'
NOTE = 'X96_490 blurred frames stay out of the photo (off: x96_blur490_off.txt), DCG keeps blown lamps (off: x96_dcglamp490_off.txt), 50 MP shutter follows movement (off: x96_motion490_off.txt), clean photos are saved faster (off: x96_clean490_off.txt);'
O = 'Ljava/lang/Object;'


def one(a, old, new): assert a.t.count(old) == 1, (old, a.t.count(old)); a.t = a.t.replace(old, new)


def move(t, s, free):
    """shutter in register t, ISO in s: both through X96Move490"""
    c = '    invoke-static {%s, %s}, LX96Move490;->%%s(%s%s)%s\n\n    move-result-object %%s\n\n' % (t, s, O, O, O)
    return c % ('iso', free) + c % ('et', t) + '    move-object %s, %s\n\n' % (s, free)


def patch5(d):
    d = Path(d); new = sorted(p.name for p in (HERE / 'smali').glob('*.smali')); assert new == ['X96Lamp490.smali', 'X96Move490.smali', 'X96Sharp490.smali']
    a = Text(d / 'acquire.smali'); one(a, TAG, NOTE + ' ' + TAG)
    w = '    invoke-static {p1}, Lacquire;->zs(%s)V\n\n' % O; one(a, w, w + ''.join('    invoke-static {p1}, L%s;->shot(%s)V\n\n' % (c, O) for c in ('X96Sharp490', 'X96Lamp490')))
    w = '    invoke-static {p2}, LX96Dark483;->look(%s)V\n\n' % O; one(a, w, w + ''.join('    invoke-static {p2}, L%s;->look(%s)V\n\n' % (c, O) for c in ('X96Lamp490', 'X96Move490')))
    h = '    invoke-static {%%s, %%s, v%%s, v%%s}, Lacquire;->hiso469(%s%sJ)%s\n' % (O, O, O)
    one(a, h % ('v6', 'v8', 2, 3), move('v6', 'v8', 'v7') + h % ('v6', 'v8', 2, 3)); one(a, h % ('v8', 'v10', 4, 5), move('v8', 'v10', 'v9') + h % ('v8', 'v10', 4, 5))
    w = '''    invoke-static {v6, v7}, Lacquire;->iso468(%s%s)%s

    move-result-object v7

    move-object v6, v10

''' % (O, O, O); one(a, w, w + move('v6', 'v7', 'v10'))
    w = '    shl-int/lit8 v9, v9, 0x8\n'; one(a, w, '    invoke-static {v13, v9}, LX96Sharp490;->luma(II)I\n\n    move-result v9\n\n' + w); a.save()
    a = Text(d / 'X96Hold.smali'); w = '    sget-boolean p0, LX96Hold;->refused:Z\n\n    if-nez p0, :cond_2\n\n    invoke-static {}, LX96Hold;->now()J\n'
    one(a, w, '    invoke-static {}, LX96Sharp490;->ours()Z\n\n    move-result p0\n\n    if-nez p0, :cond_2\n\n' + w); a.save()
    for n in new: assert not (d / n).exists(); shutil.copy(HERE / 'smali' / n, d / n)


def patch_lib(b, code, at, size):
    """native/ae490.c in place of ae485.c, at the end of the file; nothing else moves"""
    b = bytearray(b); u = lambda f, o: struct.unpack_from(f, b, o); ph, sh = u('<QQ', 32); n, = u('<H', 56); m, = u('<H', 60); assert sh == OFF + OLD and AT <= at < AT + len(code) and m == 21 and len(b) == sh + 64 * m
    seg = {u('<IIQ', ph + 56 * k): ph + 56 * k for k in range(n)}; last = seg[1, 5, 0x28000]; assert u('<QQQQ', last + 16) == (0x268000, 0x268000, sh - 0x28000, sh - 0x28000)
    code += bytes(-len(code) % 8); table = bytearray(b[sh:]); out = b[:OFF] + code; assert len(out) - 0x28000 < 0x4000
    struct.pack_into('<QQ', out, last + 32, len(out) - 0x28000, len(out) - 0x28000); struct.pack_into('<Q', out, 40, len(out))
    s = 64 * 20; assert struct.unpack_from('<QQQ', table, s + 16) == (AT, OFF, OLD); struct.pack_into('<Q', table, s + 32, len(code))
    dyn, st = 0x28ea0, 0x290e0; e, = [dyn + 24 * k for k in range(24) if out[st + struct.unpack_from('<I', out, dyn + 24 * k)[0]:].startswith(b'Java_X96Cfa187_d\0')]; i, a, z = struct.unpack_from('<HQQ', out, e + 6); assert i == 20 and AT <= a < AT + OLD
    struct.pack_into('<QQ', out, e + 8, at, size); return bytes(out + table)

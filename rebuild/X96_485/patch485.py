"""X96_485. patch5(dir): classes5 of 484 as smali
  dark frames  X96Dark483 (new version): also where GCam plans a dark frame itself, and in lit rooms in the evening
  acquire      hl469: the regular frames keep the light of GCam's plan when the photo gets our dark frames; bracket149 (HDR+ Enhanced), GCam plans a dark frame itself: X96Dark483.plan, as at its other end; start line
patch_lib(bytes, code, address, size): libx96cfa187.so of 484 with native/ae485.c in place of ae484.c, at the end of the file"""
import struct, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
LIB = 'lib/arm64-v8a/libx96cfa187.so'
AT, OFF, OLD = 0x269900, 0x29900, 1128                       # where the code is, the same in the file; so long was the one of 484
TAG = 'X96_484 the reference frame of 483 really is'
NOTE = 'X96_485 dark frames for the lamps also where GCam plans one itself and in lit rooms in the evening;'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); f = d / 'X96Dark483.smali'; new = (HERE / 'smali/X96Dark483.smali').read_text(); assert f.read_text() != new; f.write_text(new)
    a.sub('.method public static hl469(JIJ)[J\n    .locals 14\n', '.method public static hl469(JIJ)[J\n    .locals 14\n\n    invoke-static/range {p0 .. p2}, LX96Dark483;->ours(JI)Z\n\n    move-result v0\n\n    if-eqz v0, :cond_485\n\n    const/4 v0, 0x0\n\n    return-object v0\n\n    :cond_485\n', 'hl469')
    a.sub('    const-string v1, "X96SHORT149"\n\n    invoke-interface {v0, v1, v12}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;\n\n    const-string v1, "X96BRACKET157"\n\n    invoke-interface {v0, v1, v1}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;\n\n',
          '    const-string v1, "X96SHORT149"\n\n    invoke-interface {v0, v1, v12}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;\n\n    const-string v1, "X96BRACKET157"\n\n    invoke-interface {v0, v1, v1}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;\n\n    invoke-static {p0, v8, v9}, LX96Dark483;->plan(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/Object;Ljava/lang/Object;)V\n\n', 'bracket149')
    assert a.t.count(TAG) == 1; a.t = a.t.replace(TAG, NOTE + ' ' + TAG); a.save()


def patch_lib(b, code, at, size):
    b = bytearray(b); u = lambda f, o: struct.unpack_from(f, b, o); ph, sh = u('<QQ', 32); n, = u('<H', 56); m, = u('<H', 60); assert AT <= at < AT + len(code) and m == 21 and sh == OFF + OLD and len(b) == sh + 64 * m
    seg = {u('<IIQ', ph + 56 * k): ph + 56 * k for k in range(n)}; last = seg[1, 5, 0x28000]; assert u('<QQQQ', last + 16) == (0x268000, 0x268000, sh - 0x28000, sh - 0x28000)
    code += bytes(-len(code) % 8); table = bytearray(b[sh:]); out = b[:OFF] + code; assert len(out) - 0x28000 < 0x4000
    struct.pack_into('<QQ', out, last + 32, len(out) - 0x28000, len(out) - 0x28000); struct.pack_into('<Q', out, 40, len(out))
    s = 64 * 20; assert struct.unpack_from('<QQQ', table, s + 16) == (AT, OFF, OLD); struct.pack_into('<Q', table, s + 32, len(code))
    dyn, st = 0x28ea0, 0x290e0; e, = [dyn + 24 * k for k in range(24) if out[st + struct.unpack_from('<I', out, dyn + 24 * k)[0]:].startswith(b'Java_X96Cfa187_d\0')]; i, a, z = struct.unpack_from('<HQQ', out, e + 6); assert i == 20 and AT <= a < AT + OLD
    struct.pack_into('<QQ', out, e + 8, at, size); return bytes(out + table)

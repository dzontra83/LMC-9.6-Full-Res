"""X96_505. patch5(dir): classes5 of X96_504 as smali: new versions of X96Dark483, X96Tap500 and X96Wb487, X96Sky505 (new), one line in acquire.apply (viewfinder data) and the start line
patch_lib(lib, code, at, size): libx96cfa187.so with native/ae505.c in place of ae490.c, at the end of the file; nothing else moves"""
import struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import Smali
LIB = 'lib/arm64-v8a/libx96cfa187.so'
AT, OFF, OLD = 0x269900, 0x29900, 3144                       # where the code is, the same in the file; so long is the one of 490
GAINS = '    sget-object v7, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;\n\n    invoke-interface {p2, v7}, Lpro;->a('
TAG = 'X96_504 exposure bar on the viewfinder after a tap to focus'
NOTE = 'X96_505 outdoors by day the sky keeps its clouds with the sun behind branches (off: x96_sky505_off.txt), 85 mm: 50 MP with the colour of DCG in daylight (off: x96_wb505_off.txt); '
NEW = {'X96Sky505.smali'}


def patch5(d):
    d = Path(d); new = sorted((HERE / 'smali').glob('*.smali')); assert {p.name for p in new if not (d / p.name).exists()} == NEW
    for p in new: (d / p.name).write_bytes(p.read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub(GAINS, '    invoke-static {p2}, LX96Sky505;->seen(Lpro;)V\n\n' + GAINS); a.sub(TAG, NOTE + TAG); a.save()


def patch_lib(b, code, at, size):
    b = bytearray(b); u = lambda f, o: struct.unpack_from(f, b, o); ph, sh = u('<QQ', 32); n, = u('<H', 56); m, = u('<H', 60); assert sh == OFF + OLD and AT <= at < AT + len(code) and m == 21 and len(b) == sh + 64 * m
    seg = {u('<IIQ', ph + 56 * k): ph + 56 * k for k in range(n)}; last = seg[1, 5, 0x28000]; assert u('<QQQQ', last + 16) == (0x268000, 0x268000, sh - 0x28000, sh - 0x28000)
    code += bytes(-len(code) % 8); table = bytearray(b[sh:]); out = b[:OFF] + code; assert len(out) - 0x28000 < 0x4000
    struct.pack_into('<QQ', out, last + 32, len(out) - 0x28000, len(out) - 0x28000); struct.pack_into('<Q', out, 40, len(out))
    s = 64 * 20; assert struct.unpack_from('<QQQ', table, s + 16) == (AT, OFF, OLD); struct.pack_into('<Q', table, s + 32, len(code))
    dyn, st = 0x28ea0, 0x290e0; e, = [dyn + 24 * k for k in range(24) if out[st + struct.unpack_from('<I', out, dyn + 24 * k)[0]:].startswith(b'Java_X96Cfa187_d\0')]; i, a, z = struct.unpack_from('<HQQ', out, e + 6); assert i == 20 and AT <= a < AT + OLD
    struct.pack_into('<QQ', out, e + 8, at, size); return bytes(out + table)

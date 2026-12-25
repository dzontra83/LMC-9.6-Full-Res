"""X96_484. patch5(dir): classes5 of 483 as smali
  dark frames  X96Dark483 (new version); X96Cfa187 gets d(int, long, int), the way to the native part
  acquire      cap260: HDR+ Enhanced keeps the frames that are set as long as they fit into the free memory (260 / 263: 12 below 3000 MB, 8 below 2000 MB); start line
patch_lib(bytes, code, address, size): libx96cfa187.so of 483 with native/ae484.c behind Java_X96Cfa187_d; nothing that was there moves but the table of sections"""
import struct, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
LIB = 'lib/arm64-v8a/libx96cfa187.so'
AT, OFF, END, SHDR, DATA = 0x269900, 0x29900, 0x298d4, 0x298d8, 0x267f00          # where the code goes, the same in the file; end of the last segment, table of sections; end of our part of the data page
TAG = 'X96_483 GR1, dark place,'
NOTE = 'X96_484 the reference frame of 483 really is the one we choose, the room as bright as GCam planned it, HDR+ Enhanced keeps its frames as long as they fit into the memory;'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); f = d / 'X96Dark483.smali'; new = (HERE / 'smali/X96Dark483.smali').read_text(); assert f.read_text() != new; f.write_text(new)
    c = d / 'X96Cfa187.smali'; t = c.read_text(); k = '.method public static native d(I)I\n.end method\n'; assert t.count(k) == 1; c.write_text(t.replace(k, k + '\n.method public static native d(IJI)I\n.end method\n'))
    a.sub('    const/16 v3, 0xbb8\n\n    if-ge v2, v3, :cond_1\n\n    const/16 v4, 0xc\n\n    const/16 v3, 0x7d0\n\n    if-ge v2, v3, :cond_0\n\n    const/16 v4, 0x8\n\n    :cond_0\n',
          '    add-int/lit16 v4, v2, -0x12c\n\n    div-int/lit8 v4, v4, 0x60\n\n    const/16 v3, 0x8\n\n    if-ge v4, v3, :cond_0\n\n    move v4, v3\n\n    :cond_0\n', 'cap260')
    assert a.t.count(TAG) == 1; a.t = a.t.replace(TAG, NOTE + ' ' + TAG); a.save()


def patch_lib(b, code, at, size):
    b = bytearray(b); u = lambda f, o: struct.unpack_from(f, b, o); ph, sh = u('<QQ', 32); n, = u('<H', 56); m, = u('<H', 60); assert AT <= at < AT + len(code) and sh == SHDR and m == 20 and len(b) == SHDR + 64 * m and not any(b[END:SHDR])
    seg = {u('<IIQ', ph + 56 * k): ph + 56 * k for k in range(n)}; last, rw = seg[1, 5, 0x28000], seg[1, 6, 0x260a0]; assert u('<QQQQ', last + 16) == (0x268000, 0x268000, END - 0x28000, END - 0x28000) and u('<QQQQ', rw + 16) == (0x2e0a0, 0x2e0a0, 0x10, 0x267de0 - 0x2e0a0)
    code += bytes(-len(code) % 8); table = bytearray(b[SHDR:]); out = b[:END] + bytes(OFF - END) + code; assert len(out) == OFF + len(code) and OFF - 0x28000 + len(code) < 0x4000
    struct.pack_into('<QQ', out, last + 32, len(out) - 0x28000, len(out) - 0x28000); struct.pack_into('<Q', out, rw + 40, DATA - 0x2e0a0); struct.pack_into('<Q', out, 40, len(out)); struct.pack_into('<H', out, 60, m + 1)
    s = 64 * 15; assert struct.unpack_from('<QQQ', table, s + 16) == (0x2e0b0, 0x260b0, 0x267de0 - 0x2e0b0); struct.pack_into('<Q', table, s + 32, DATA - 0x2e0b0)                   # .bss
    s = 64 * 19; assert struct.unpack_from('<QQQ', table, s + 16) == (0x268000, 0x28000, 0xe9d); t = bytearray(table[s:]); struct.pack_into('<QQQ', t, 16, AT, OFF, len(code)); table += t                 # one more .text
    dyn, st = 0x28ea0, 0x290e0; e, = [dyn + 24 * k for k in range(24) if out[st + struct.unpack_from('<I', out, dyn + 24 * k)[0]:].startswith(b'Java_X96Cfa187_d\0')]; assert struct.unpack_from('<HQQ', out, e + 6) == (8, 0x10e54, 36)
    struct.pack_into('<HQQ', out, e + 6, m, at, size); return bytes(out + table)

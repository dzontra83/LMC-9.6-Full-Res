"""X96_440 classes.dex in place (same size).
Lila;->b(Lsyi;)I (HDR+ camera index for a camera type): first asks Lgf;->x (dead androidx helper, rewritten) for
System property 'Gcam#provide' (index of the selected lens in Gcam's static metadata vector, set by the soft lens switch);
if absent (-1), the original Gcam_FindFirstCamera(type). With all rear lenses in the vector, main and 85 mm share one
camera type, so FindFirstCamera picked the wrong lens's metadata after a switch (CheckPayloadBaseFrameSize failed)."""
import sys, struct, hashlib, zlib
sys.path.insert(0, '/home/claude/lmc-9.6-full-res/tools/dex')
from dex import Dex
def c1(raw):
    open('/tmp/_c1.dex', 'wb').write(raw); d = Dex('/tmp/_c1.dex'); b = bytearray(raw)
    mi = lambda s: [i for i in range(len(d.methods)) if d.mname(i) == s][0]
    cm = lambda s: [m for m in d.code if d.mname(m) == s][0]
    GFX = 'Lgf;->x(Landroid/widget/ListAdapter;Landroid/content/Context;I)I'
    # Lila.b
    co = d.code[cm('Lila;->b(Lsyi;)I')]; w0 = list(struct.unpack_from('<24H', b, co + 16))
    assert struct.unpack_from('<HHHHII', b, co) == (4, 2, 4, 0, 0, 24)
    assert w0[5] == 0x2254 and w0[7] == 0x2053 and w0[9] == 0x3352 and w0[11] == 0x4071 and w0[13] == 0x3210
    fj, fa, fw, ffc = w0[6], w0[8], w0[10], w0[12]
    gx = mi(GFX)
    w = [0x3352, fw, 0x0012, 0x3071, gx, 0x0300, 0x000a, 0x003a, 3, 0x000f,
         0x2254, fj, 0x2053, fa, 0x4071, ffc, 0x3210, 0x020a, 0x020f]
    w += [0] * (24 - len(w)); struct.pack_into('<24H', b, co + 16, *w)
    # Lgf.x
    co = d.code[cm(GFX)]; regs, ins, outs, tries, dbg, n = struct.unpack_from('<HHHHII', b, co)
    assert (ins, tries, n) == (3, 0, 61)
    GP = mi('Ljava/lang/System;->getProperty(Ljava/lang/String;)Ljava/lang/String;'); PI = mi('Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I')
    sk = d.strings.index('Gcam#provide'); assert sk < 0x10000
    w = [0x001a, sk, 0x1071, GP, 0x0000, 0x000c, 0x0038, 7, 0x1071, PI, 0x0000, 0x000a, 0x000f, 0xf012, 0x000f]
    w += [0] * (n - len(w)); struct.pack_into('<HHHHII', b, co, regs, ins, max(outs, 1), 0, 0, n); struct.pack_into('<%dH' % n, b, co + 16, *w)
    b[12:32] = hashlib.sha1(bytes(b[32:])).digest(); b[8:12] = struct.pack('<I', zlib.adler32(bytes(b[12:])))
    return bytes(b)

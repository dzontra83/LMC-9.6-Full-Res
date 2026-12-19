"""X96_437 classes4 in-place: Lmod/lens/IdentifyIds;->getCameraIdList() -> camera_fast_restart.getCameraIdList() by reflection."""
import sys, struct, hashlib, zlib
sys.path.insert(0, '/home/claude/lmc-9.6-full-res/tools/dex')
from dex import Dex
def c4(raw):
    open('/tmp/_c4.dex', 'wb').write(raw); d = Dex('/tmp/_c4.dex'); b = bytearray(raw)
    m = [m for m in d.code if d.mname(m) == 'Lmod/lens/IdentifyIds;->getCameraIdList()[Ljava/lang/String;'][0]
    co = d.code[m]; regs, ins, outs, tries, dbg, n = struct.unpack_from('<HHHHII', b, co)
    assert (regs, ins, outs, tries, n) == (6, 1, 1, 0, 66)
    mi = lambda s: [i for i in range(len(d.methods)) if d.mname(i) == s][0]
    FN = mi('Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;')
    GM = mi('Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;')
    IV = mi('Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;')
    s1 = d.strings.index('camera_fast_restart'); s2 = d.strings.index('getCameraIdList'); ta = d.types.index('[Ljava/lang/String;')
    w = [0x001a, s1, 0x1071, FN, 0x0000, 0x000c,
         0x011a, s2, 0x0212, 0x3071 & 0 | 0x306e, GM, 0x0210, 0x000c,
         0x0112, 0x306e, IV, 0x0210, 0x000c, 0x001f, ta, 0x0011]
    assert len(w) == 21 and max(s1, s2) < 0x10000
    w += [0] * (n - len(w))
    struct.pack_into('<HHH', b, co, 6, 1, 3)
    struct.pack_into('<%dH' % n, b, co + 16, *w)
    b[12:32] = hashlib.sha1(bytes(b[32:])).digest(); b[8:12] = struct.pack('<I', zlib.adler32(bytes(b[12:])))
    return bytes(b)

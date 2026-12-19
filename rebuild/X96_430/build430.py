"""X96_430 = 429 + soft lens switch (opt-in x96_lens430_on.txt). Parent: X96_429 APK.
Usage: python3 build430.py XENIUS_X96_429_UNSIGNED.apk XENIUS_X96_430_UNSIGNED.apk
Changes: classes4.dex, Lmod/lens/mdmitriev/AuxButtonsLayout$1;->onRestart rewritten IN PLACE (same size, existing
method ids and strings only) to call camera_fast_restart.onRestart() by reflection; new classes7.dex (mkfast430.py).
Every other APK entry is copied byte for byte."""
import copy, hashlib, struct, subprocess, sys, zlib
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / '../../tools/dex'))
from dex import Dex
PARENT_APK = 'b3e827af31a99f63fef814d9187525e923d9cd08257dbdbec32f5fb250f8f539'
PARENT_C4 = None   # recorded on first run (printed)
CLS = 'Lmod/lens/mdmitriev/AuxButtonsLayout$1;'
def sha(b): return hashlib.sha256(b).hexdigest()


def patch_c4(blob):
    open('/tmp/c4_430.dex', 'wb').write(blob); d = Dex('/tmp/c4_430.dex')
    (mi,) = [m for m in d.code if d.mname(m) == CLS + '->onRestart()V']
    off = d.code[mi]; regs, ins, outs, tries, dbg, n = struct.unpack_from('<HHHHII', d.b, off)
    assert (regs, ins, outs, tries, n) == (3, 0, 3, 0, 58), (regs, ins, outs, tries, n)
    old = d.dis(mi); assert 'hdr_processing' in old and 'System;->exit' in old
    S = {s: i for i, s in enumerate(d.strings)}
    def meth(sig):
        (i,) = [k for k in range(len(d.methods)) if d.mname(k) == sig]; return i
    FN = meth('Ljava/lang/Class;->forName(Ljava/lang/String;)Ljava/lang/Class;')
    GM = meth('Ljava/lang/Class;->getMethod(Ljava/lang/String;[Ljava/lang/Class;)Ljava/lang/reflect/Method;')
    IV = meth('Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;')
    w = [0x1a | 0 << 8, S['camera_fast_restart'],            # const-string v0
         0x71 | 1 << 12, FN, 0,                            # invoke-static {v0} Class.forName
         0x0c | 0 << 8,                                    # move-result-object v0
         0x1a | 1 << 8, S['onRestart'],                    # const-string v1
         0x12 | 2 << 8,                                    # const/4 v2, 0
         0x6e | 3 << 12, GM, 0 | 1 << 4 | 2 << 8,          # invoke-virtual {v0, v1, v2} getMethod
         0x0c | 0 << 8,                                    # move-result-object v0
         0x12 | 1 << 8,                                    # const/4 v1, 0
         0x6e | 3 << 12, IV, 0 | 1 << 4 | 2 << 8,          # invoke-virtual {v0, v1, v2} invoke(null, null)
         0x0e]                                             # return-void
    w += [0] * (n - len(w))
    b = bytearray(blob); struct.pack_into('<%dH' % n, b, off + 16, *w)
    # dex checksum + signature
    import hashlib as h
    b[12:32] = h.sha1(bytes(b[32:])).digest(); struct.pack_into('<I', b, 8, zlib.adler32(bytes(b[12:])) & 0xffffffff)
    open('/tmp/c4_430n.dex', 'wb').write(b); nd = Dex('/tmp/c4_430n.dex')
    for m in d.code:
        if m != mi: assert nd.dis(m) == d.dis(m)
    print(nd.dis(mi).split('\n')[0]); print('\n'.join(nd.dis(mi).split('\n')[1:14]))
    return bytes(b)


def main(src, out):
    assert not out.exists()
    raw = src.read_bytes(); assert sha(raw) == PARENT_APK, 'parent is not the X96_429 APK'
    c7 = '/tmp/classes7_430.dex'; subprocess.run([sys.executable, str(ROOT / 'mkfast430.py'), c7], check=True)
    c7b = open(c7, 'rb').read()
    sys.path.insert(0, str(ROOT.parent / 'X96_406_410'))
    import build404
    with ZipFile(src) as z:
        assert 'classes7.dex' not in z.namelist()
        c4 = z.read('classes4.dex'); print('parent classes4', sha(c4))
    c4n = patch_c4(c4)
    build404.DEX = 'classes4.dex'
    build404.repack(src, out, c4n)
    with ZipFile(out, 'a', compresslevel=6) as z:
        info = ZipInfo('classes7.dex', date_time=(2025, 11, 20, 0, 0, 0)); info.compress_type = ZIP_DEFLATED
        z.writestr(info, c7b)
    with ZipFile(out) as z:
        assert z.testzip() is None and z.read('classes4.dex') == c4n and z.read('classes7.dex') == c7b
    print('classes4 SHA-256', sha(c4n)); print('classes7 SHA-256', sha(c7b)); print('APK SHA-256', sha(out.read_bytes()))


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))

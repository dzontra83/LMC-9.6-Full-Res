"""X96_481. The highlight stretch of the finished picture (X96_119 / 122 / 245) divides by (p - 152), p = brightness of the brightest 0.1 % (0 to 255), and ran for p = 150 to 239. For p = 150 and 151 the
divisor is negative and the curve goes down instead of up: grey, black, then white. Now it starts at 152 (there the division gives infinity and the limit of 0.35 holds, as before): 150 and 151 stay as
they are, like everything darker. All other values: the same curve as before.
patch_tbin(bytes): libtbin.so, two instructions (final RGB: rgb_run, used by every photo; YUV: hs_run). patch_cfa(bytes): libx96cfa187.so, one instruction (x245_hs, YUV with the shoulder of 245).
patch5(dir): only the start line in the log"""
import re, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'X96_467'))
from patch467 import Text
TBIN, CFA = 'lib/arm64-v8a/libtbin.so', 'lib/arm64-v8a/libx96cfa187.so'
# file offset (= address - shift), the instructions before: sub wA, wP, #240 (or #241 of p + 1); cmn wA, #91; b.hi run      -> cmn wA, #89
SPOT = {TBIN: ((0x28190, 0x4000), (0x1d4ec, 0x4000)), CFA: ((0x11504, 0x4000),)}


def patch(b, name):
    b = bytearray(b)
    for va, shift in SPOT[name]:
        o = va - shift; sub, cmn, bhi = struct.unpack_from('<III', b, o); r = sub & 31
        assert sub & 0xffc00000 == 0x51000000 and (sub >> 10) & 0xfff in (240, 241), hex(va)                      # sub w, w, #imm
        assert cmn == 0x3100001f | 91 << 10 | r << 5 and bhi & 0xff00001f == 0x54000008, hex(va)                  # cmn w, #91; b.hi
        struct.pack_into('<I', b, o + 4, 0x3100001f | 89 << 10 | r << 5)
    return bytes(b)


def patch5(d):
    a = Text(Path(d) / 'acquire.smali'); assert 'X96_481' not in a.t; m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and 'X96_480' in m[0]
    a.t = a.t.replace(m[0], m[0] + '; X96_481 highlight stretch: starts at p99.9 = 152 (150 and 151 turned bright areas black and white)'); a.save()

"""X96_433 in-place patches (same size).
classes2 Lpee;->b (CameraDeviceOpenerImpl#open): the acquire 'open' hook's return value becomes the camera id
  (pc62 move-result-object v10, pc65 check-cast String, pc69 iput Lpee.a, pc71 Lpdn gets v10).
classes5 acquire.apply 'open': if System property 'GetCurrentLens' (set by the 433 soft lens switch) holds an id and the
  requested id is not a front camera (1 / 6), return that id instead (code in the 1307..1376 nop block)."""
import sys, struct, hashlib, zlib
sys.path.insert(0, '/home/claude/lmc-9.6-full-res/tools/dex')
from dex import Dex

def fixsum(b):
    b[12:32] = hashlib.sha1(bytes(b[32:])).digest(); b[8:12] = struct.pack('<I', zlib.adler32(bytes(b[12:])))

def U(b, ins, pc): return struct.unpack_from('<H', b, ins + 2 * pc)[0]
def W(b, ins, pc, *ws):
    for i, w in enumerate(ws): struct.pack_into('<H', b, ins + 2 * (pc + i), w & 0xffff)

def c2(raw):
    d = Dex(raw if isinstance(raw, str) else None) if False else None
    open('/tmp/_c2.dex', 'wb').write(raw); d = Dex('/tmp/_c2.dex'); b = bytearray(raw)
    m = [m for m in d.find('Lpee;', 'b') if m in d.code and d.mname(m).startswith('Lpee;->b(Lpep;ZJJZ)')][0]
    ins = d.code[m] + 16
    assert U(b, ins, 62) == 0 and U(b, ins, 65) & 0xffff == 0x7a54 and U(b, ins, 69) == 0x7c54 and U(b, ins, 71) & 0xff == 0x70
    fa = U(b, ins, 66); assert U(b, ins, 70) == fa
    sidx = d.types.index('Ljava/lang/String;')
    w2 = U(b, ins, 73); assert w2 == (12 << 8 | 14 << 4 | 11), hex(w2)
    W(b, ins, 62, 0x0a0c)                      # move-result-object v10
    W(b, ins, 65, 0x0a1f, sidx)                # check-cast v10, String
    W(b, ins, 69, 0x7a5b, fa)                  # iput-object v10, v7, Lpee;->a
    W(b, ins, 73, 10 << 8 | 14 << 4 | 11)      # Lpdn.<init>(v11, v14, v10)
    fixsum(b); return bytes(b)

def c5(raw):
    open('/tmp/_c5.dex', 'wb').write(raw); d = Dex('/tmp/_c5.dex'); b = bytearray(raw)
    m = [m for m in d.find('Lacquire;', 'apply') if m in d.code][0]; ins = d.code[m] + 16
    sidx = d.types.index('Ljava/lang/String;')
    assert U(b, ins, 1199) == 0x0e1f and U(b, ins, 1200) == sidx
    assert all(U(b, ins, pc) == 0 for pc in range(1307, 1377))
    assert U(b, ins, 1253) == 0x0071; gp = U(b, ins, 1254)                 # System.getProperties
    assert U(b, ins, 1572) & 0xff == 0x72; mg = U(b, ins, 1573)           # Map.get
    assert U(b, ins, 1227) & 0xff == 0x6e; eq = U(b, ins, 1228)           # Object.equals
    s1 = d.strings.index('1'); s6 = d.strings.index('6'); sk = d.strings.index('GetCurrentLens')
    assert max(s1, s6, sk) < 0x10000
    W(b, ins, 1199, 0x0029, 1309 - 1199)                                    # goto/16 block
    code = []
    def em(*w): code.extend(w)
    em(0x0029, 1377 - 1307)                                                 # 1307 fall-through skips block
    em(0x0e1f, sidx)                                                        # 1309 check-cast v14, String
    em(0x011a, s1); em(0x206e, eq, 0xe1); em(0x010a)                        # v1 = "1".equals(v14)
    j1 = len(code); em(0x0139, 0)                                           # if-nez v1 -> back
    em(0x011a, s6); em(0x206e, eq, 0xe1); em(0x010a)
    j2 = len(code); em(0x0139, 0)
    em(0x0071, gp, 0); em(0x010c)                                           # v1 = System.getProperties()
    em(0x021a, sk); em(0x2072, mg, 0x21); em(0x010c)                        # v1 = props.get("GetCurrentLens")
    j3 = len(code); em(0x0138, 0)                                           # if-eqz v1 -> back
    em(0x011f, sidx); em(0x1e07)                                            # check-cast v1; move-object v14, v1
    back = len(code); em(0x0029, 0)                                         # goto/16 1201
    base = 1307
    for j in (j1, j2, j3): code[j + 1] = back - j
    code[back + 1] = (1201 - (base + back)) & 0xffff
    assert base + len(code) <= 1377, len(code)
    W(b, ins, base, *code); fixsum(b); return bytes(b)

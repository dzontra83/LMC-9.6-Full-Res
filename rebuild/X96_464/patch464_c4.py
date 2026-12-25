"""X96_464, classes4: after a tap on another profile the running process keeps the old profile until it is closed.

GCam's Java side reads profile settings live for every viewfinder frame (tbt.G: pref_sensorid_key -> Sensor ID 14 / 17, tbt.w: noise model,
ila.M: merge options), all through LensValue.getCurrentProfileTag(). ModeButton stores the new profile first and closes the app up to 300 ms later.
  Pref.setKeyStringSync: key = pref_lib_profile_selection_key -> mod.add.camera_restart = current profile + 1 (static int nothing else uses)
  LensValue.getCurrentProfileTag: camera_restart != 0 -> use that profile instead of the stored one
  mod.add.onRestart, refused because a photo is processing (settings screen only) -> camera_restart = 0
The new process starts with camera_restart = 0 and reads the stored (new) profile."""
import hashlib, struct, sys, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / 'tools' / 'dex'))
from dex import Dex
from dexpatch import Code, insert, check, relocate
from xasm import fix_outs


def patch(path):
    d = Dex(path); raw = bytes(d.b)
    def one(sig):
        (m,) = [m for m in d.code if d.mname(m) == sig]; return m
    def mid(sig):
        (m,) = [k for k in range(len(d.methods)) if d.mname(k) == sig]; return m
    (pin,) = [i for i, f in enumerate(d.fields) if f == ('Lmod/add;', 'I', 'camera_restart')]
    for m in d.code: assert 'Lmod/add;->camera_restart:' not in d.dis(m)
    key = d.strings.index('pref_lib_profile_selection_key')
    EQ, MV = mid('Ljava/lang/String;->equals(Ljava/lang/Object;)Z'), mid('Lmod/lens/utils;->MenuValue(Ljava/lang/String;)I')
    TAG, SET, RST = (one(s) for s in ('Lmod/lens/LensValue;->getCurrentProfileTag()Ljava/lang/String;',
                                      'Lmod/Fix/Pref;->setKeyStringSync(Ljava/lang/String;Ljava/lang/String;)V', 'Lmod/add;->onRestart()I'))
    u = lambda x: x & 65535
    def tag(p, na):                                       # v0; old pc 6 = if-lez v0 (v0 = profile number)
        return [0x60, pin, 0x38, u(na(0) - (p + 2)), 0x00d8, 0xff00, 0x29, u(na(6) - (p + 6))]
    def store(p, na):                                     # v0 free, v1 = key, v2 = value
        return [0x1a, key, 0x206e, EQ, 0x10, 0x0a, 0x38, u(na(0) - (p + 6)), 0x1071, MV, 1, 0x0a, 0x00d8, 0x0100, 0x67, pin]
    def refused(p, na): return [0x12, 0x67, pin]          # const/4 v0, 0; sput
    new = {}
    for m, at, fn in ((TAG, 0, tag), (SET, 0, store), (RST, 50, refused)):
        c = Code(d.b, d.code[m])
        if m == TAG: assert c.w[6] & 255 == 0x3d and c.w[5] == 0x0a
        if m == RST: assert c.w[6] & 255 == 0x39 and 6 + c.w[7] == 50 and c.w[50] == 0x14
        insert(c, at, fn); fix_outs(c); check(c); new[m] = c.build()
    out = bytearray(relocate(raw, new)); out[8:12] = struct.pack('<I', zlib.adler32(bytes(out[12:])) & 0xffffffff)
    return bytes(out), {d.mname(m) for m in new}


if __name__ == '__main__':
    data, _ = patch(sys.argv[1]); Path(sys.argv[2]).write_bytes(data); print(hashlib.sha256(data).hexdigest())

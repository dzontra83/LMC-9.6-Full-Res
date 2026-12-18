#!/usr/bin/env python3
"""X96_372. Exact parent: X96_371. Only classes6.dex changes, in place (same size): set_progress.create + one string.

Owner 2026-12-15: users can't tell ZSL (HDR+) from HDR+e, both show the ring; "maybe even remove it, just keep the you
can move the phone". ZSL (HDR+) no longer shows the ring X96_358 drew there: only X96_365's "Captured - you can move
the phone" toast. HDR+e keeps GCam's own ring (with 358's 50 MP steps).
  Ring back in ZSL: x96_ring_zsl_on.txt.  x96_ring358_off.txt is gone (it only served to switch 358's rings off).

classes6 carries line info and annotations, which reloc306 does not rebuild, so this is a same-length in-place edit:
  string 'x96_ring358_off.txt' -> 'x96_ring_zsl_on.txt' (19 chars, same place in the sorted string table)
  create pc 29-38 (the ring358_off check)      -> 10 x nop
  create pc 55-76 (HDR+ log line)              -> if (!flag154('x96_ring_zsl_on.txt')) return null; 12 x nop
  pc 77 onwards unchanged: new Ring(frames).
Usage: python3 build372.py XENIUS_X96_371_UNSIGNED.apk XENIUS_X96_372_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path.insert(0, '/home/claude/lmc-9.6-full-res/tools/dex'); sys.path.insert(0, str(D / '../../tools/dex'))
import dex   # noqa: E402
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '8cf3778b6e8976d58489aa75ec0565aaa44c66be23c9b60793ff2f47bfb58f73', 'parent is not exact X96_371'
src6 = zipfile.ZipFile(BASE).read('classes6.dex')
assert hashlib.sha256(src6).hexdigest() == 'ad2a4fa594a704bce7918995a693984cdcc257d87d576633a8036f56ecd9e9a1'
(D / 'base6.dex').write_bytes(src6)
d = dex.Dex(str(D / 'base6.dex')); b = bytearray(src6)
OLD, NEW = 'x96_ring358_off.txt', 'x96_ring_zsl_on.txt'
i = d.strings.index(OLD); assert len(OLD) == len(NEW) and NEW not in d.strings
assert d.strings[i - 1] < NEW < d.strings[i + 1]
so = s.unpack_from('<I', b, s.unpack_from('<I', b, 0x3c)[0] + 4 * i)[0]
assert b[so] == len(OLD) and bytes(b[so + 1:so + 1 + len(OLD)]) == OLD.encode() and b[so + 1 + len(OLD)] == 0
b[so + 1:so + 1 + len(NEW)] = NEW.encode()
CREATE = [m for m, (c, _, n) in enumerate(d.methods) if c == 'Lset_progress;' and n == 'create'][0]
FLAG = [m for m, (c, _, n) in enumerate(d.methods) if c == 'Lacquire;' and n == 'flag154'][0]
co = d.code[CREATE]; ins0 = co + 16
def w(pc): return s.unpack_from('<H', b, ins0 + 2 * pc)[0]
assert [w(29), w(30), w(31), w(32), w(33), w(34), w(35), w(36), w(37)] == [0x001a, i, 0x1071, FLAG, 0, 0x000a, 0x0038, 4, 0x0029]
assert w(53) == 0x0039 and w(55) & 255 == 0x22 and w(57) & 255 == 0x1a and w(77) & 255 == 0x22
def put(pc, words):
    for k, x in enumerate(words): s.pack_into('<H', b, ins0 + 2 * (pc + k), x)
put(29, [0x0000] * 10)
put(55, [0x001a, i, 0x1071, FLAG, 0x0000, 0x000a, 0x0039, 77 - 61, 0x0012, 0x0011] + [0x0000] * 12)
b[12:32] = hashlib.sha1(b[32:]).digest(); s.pack_into('<I', b, 8, zlib.adler32(b[12:]) & 0xffffffff)
helper = bytes(b); (D / 'classes6.dex').write_bytes(helper)
d2 = dex.Dex(str(D / 'classes6.dex'))
assert d2.strings[i] == NEW and len(helper) == len(src6)
diff = [k for k in range(len(src6)) if src6[k] != helper[k] and not 8 <= k < 32]
assert all(so < k <= so + len(NEW) or ins0 + 58 <= k < ins0 + 78 or ins0 + 110 <= k < ins0 + 154 for k in diff), diff[:5]
print('PASS classes6: one string + create pc 29-38 and 55-76, same size;', len(diff), 'bytes changed')
exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        e = copy.copy(entry); e._compresslevel = 6
        if e.filename == 'classes6.dex': header(dst, e); dst.writestr(e, helper)
        else: copyraw(dst, src, e, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for e in dst.infolist():
        assert dst.read(e.filename) == (helper if e.filename == 'classes6.dex' else src.read(e.filename)), e.filename
        if e.compress_type == 0:
            f.seek(e.header_offset + 26); nn, ex = s.unpack('<HH', f.read(4))
            assert (e.header_offset + 30 + nn + ex) % (16384 if e.filename.startswith('lib/') else 4) == 0, e.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes6 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())

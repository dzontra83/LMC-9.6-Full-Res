#!/usr/bin/env python3
"""X200U V2.1: fix ART VerifyError in X2Switch.click (V2 produced only 13 MP photos).

Device log (2026-12-11 20:36): `VerifyError: Verifier rejected class X2Switch: X2Switch.click(Object) [0x4E] register v5
has type java.lang.Object but expected ShutterButton`. acquire.apply calls X2Switch.click for every session/request,
so every hook threw and none of the X200U path ran (no key40, no 50 MP burst): GCam saved its binned 4096x3072 output.

Cause (x200_switch_v2_gen.py line 54): `ip(a,5,3,'shutter')` stores the click(Object) argument v5 into the
ShutterButton field without a check-cast. The only caller (acquire.apply CU 193) tests `instance-of ShutterButton`
before calling, so the cast always succeeds. Fix: `check-cast v5, ShutterButton` before that iput-object.
tools/dex/refck.py (new reference-type check) finds exactly this one problem in V2's 287 helper methods and none after.

Parent: the owner's signed V2 APK (only build available). Only classes5.dex changes; META-INF signature files are
dropped so the output is unsigned (owner signs).

Usage: python3 build_x200u_v21.py XENIUS_X200U_V2_HDRPLUS_UNSIGNED_sign.apk XENIUS_X200U_V21_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '3dd7c1be96a8bf6c8f8fac117a8d2cc804e15442d8997cef938c296fee79b4ea', 'parent is not the owner\'s signed X200U V2 APK'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'e9adb7ca61314b5fa3de304eb0917f8dc7f297220472a8ec0f5853c74c8ec94d'
A = p.A
CLICK = [i for i, m in enumerate(d.methods) if m[0] == 'LX2Switch;' and m[1] == 'click']
assert len(CLICK) == 1; CLICK = CLICK[0]
SH = d.types.index('Lcom/google/android/apps/camera/ui/shutterbutton/ShutterButton;')
p.strings = list(d.strings)
p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = list(range(len(d.strings)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
ops = dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[CLICK] + 12), d.b, d.codes[CLICK] + 16))))
FSH = [i for i, (c, t, n) in enumerate(oldfields) if c == d.types.index('LX2Switch;') and n == 'shutter']; assert len(FSH) == 1
assert ops[78] == [0x5b | 5 << 8 | 3 << 12, FSH[0]], ops[78]           # iput-object v5, v3, X2Switch.shutter (VerifyError 0x4E)
a = A(); a.e(0x1f | 5 << 8, SH)                                     # check-cast v5, ShutterButton
p.IN[CLICK] = {78: a}
CHANGED = (CLICK,)
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)

# Validate: same methods, only click changed, branches land on instructions, try ranges still cover click.
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    r, ni, no, nt, dbg, n = s.unpack_from('<HHHHII', helper, o)
    ww = list(s.unpack_from('<%dH' % n, helper, o + 16)); items = list(hctx['ins'](ww)); starts = {j for j, x in items}
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
    if i not in CHANGED:
        oo = d.codes[i]; assert ww == list(s.unpack_from('<%dH' % d.u4(oo + 12), d.b, oo + 16)), hex(i)
print('PASS classes5: methods equal; only X2Switch.click changed; branches land on instructions')

# the signer sets only the UTF-8 name flag (0x800) on every entry; allow that one, nothing else (no data descriptors)
exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0]
     .replace('assert entry.flag_bits==0 and i.flag_bits==0', 'assert entry.flag_bits & ~0x800 == 0 and i.flag_bits & ~0x800 == 0'))
SKIP = ('META-INF/ANDROID.RSA', 'META-INF/ANDROID.SF', 'META-INF/MANIFEST.MF')
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        if entry.filename in SKIP: continue
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename == 'classes5.dex': header(dst, i); dst.writestr(i, helper)
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and [n for n in src.namelist() if n not in SKIP] == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == (helper if i.filename == 'classes5.dex' else src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()), '(signature files removed)')
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())

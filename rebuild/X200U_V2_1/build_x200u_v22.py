#!/usr/bin/env python3
"""X200U V2.2 = V2.1 + two fixes for the first real capture attempt (device log 2026-12-11 21:05, crash report .Prop).

1. libtbin.so (and, next in line, the 281-era libx96cfa187.so) would not load: `dlopen failed: cannot locate symbol "__aarch64_cas8_acq_rel"` (outline-atomics helpers,
   library linked -nostdlib). TemporalBinning$N could not initialise, so X2Switch.copy threw on the first 50 MP frame
   and the capture was aborted ("capture failed; restoring viewfinder"). native/patch_libtbin.py rewrites the 7 helper
   PLT stubs as their exact LSE instruction + ret and clears their relocations (SM8750 has LSE).
2. App crash: X2Switch.restore() shut down the photo session's ExecutorService while that session still had callbacks
   in flight (onCaptureFailed / onCaptureStarted / onCaptureQueueEmpty ... → RejectedExecutionException on
   CameraDeviceExecutor → FATAL). The shutdown() call is removed (3 nops); the idle single-thread executor of each shot
   is left to the GC. Everything else unchanged.

Parent: exact X200U V2.1 unsigned APK.
Usage: python3 build_x200u_v22.py XENIUS_X200U_V21_UNSIGNED.apk XENIUS_X200U_V22_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys, subprocess
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '38f64ed1f3d8e32846983056265d0e4dc3e75d4f06e35a61fb4b086ada00eec0', 'parent is not exact X200U V2.1'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
LIBS = {'lib/arm64-v8a/libtbin.so': ('1f533dabef128ca3f47621dc3eaa75f7470205e2d5519579e87b4c667c883eed', 'ba1d6853d86a204a6dcd76f754e89f0b3e17ed20c1d684a5752defacf75b65e3'),
        'lib/arm64-v8a/libx96cfa187.so': (None, None)}
NEWLIB = {}
for LIB, (hin, hout) in LIBS.items():
    data = z.read(LIB); print(LIB, 'in', hashlib.sha256(data).hexdigest())
    if hin: assert hashlib.sha256(data).hexdigest() == hin
    (D / 'lib_in.so').write_bytes(data)
    subprocess.run([sys.executable, '-I', str(D / 'native' / 'patch_libtbin.py'), str(D / 'lib_in.so'), str(D / 'lib_out.so')], check=True)
    NEWLIB[LIB] = (D / 'lib_out.so').read_bytes()
    if hout: assert hashlib.sha256(NEWLIB[LIB]).hexdigest() == hout

sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402
assert hashlib.sha256(d.b).hexdigest() == '07b327d908e0e88dd425b0213137d6b0d75a48954d539b6f2e971405a11dcc1a'
REST = [i for i, m in enumerate(d.methods) if m[0] == 'LX2Switch;' and m[1] == 'restore']; assert len(REST) == 1; REST = REST[0]
SHUT = [i for i, m in enumerate(d.methods) if m[0] == 'Ljava/util/concurrent/ExecutorService;' and m[1] == 'shutdown']; assert len(SHUT) == 1
p.strings = list(d.strings); p.SI = {v: i for i, v in enumerate(p.strings)}; p.remap = list(range(len(d.strings)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
ops = dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[REST] + 12), d.b, d.codes[REST] + 16))))
assert ops[23] == [0x1072, SHUT[0], 0], ops[23]                     # invoke-interface {v0}, ExecutorService.shutdown()
p.REPL[REST] = {23: [0, 0, 0]}
CHANGED = (REST,)
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    if i not in CHANGED:
        oo = d.codes[i]; n = d.u4(oo + 12)
        assert list(s.unpack_from('<%dH' % s.unpack_from('<I', helper, o + 12)[0], helper, o + 16)) == list(s.unpack_from('<%dH' % n, d.b, oo + 16)), hex(i)
print('PASS classes5: methods equal; only X2Switch.restore changed (shutdown -> nops)')

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0]
     .replace('assert entry.flag_bits==0 and i.flag_bits==0', 'assert entry.flag_bits & ~0x800 == 0 and i.flag_bits & ~0x800 == 0'))
NEWDATA = {'classes5.dex': helper, **NEWLIB}
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEWDATA: header(dst, i); dst.writestr(i, NEWDATA[i.filename])
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == NEWDATA.get(i.filename, None) or (i.filename not in NEWDATA and dst.read(i.filename) == src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
for t in ('base.dex', 'lib_in.so', 'lib_out.so'): (D / t).unlink()
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
for k, v in NEWLIB.items(): print(k, 'out', hashlib.sha256(v).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())

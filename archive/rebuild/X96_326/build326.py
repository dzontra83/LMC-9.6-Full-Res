#!/usr/bin/env python3
"""X96_326: logging only, on top of X96_324. Goal: find out why the camera window sometimes closes right after entering.
- Every UI build (the `X96_144 UI shutter selected` point) also logs `X96_326 UI build stack: [...]` - the Java call
  stack, which shows whether the window was created fresh (performLaunchActivity) or rebuilt (handleRelaunchActivity).
- If a UI build comes less than 4 s after the previous one (the "closes, opens again" case) it logs
  `X96_326 UI built again within 4 s ...` and dumps this app's last 400 logcat lines (X96_258 dump, forced).
- Every CameraActivity onStop also dumps this app's logcat (X96_258 dump, at most once per 5 s).
  Kill switch for both dumps: the existing Download/x96_logcat258_off.txt.
No capture, session, request, AF or processing change. Parent: exact X96_324. Only classes5.dex changes.

Usage: python3 build326.py XENIUS_X96_324_UNSIGNED.apk XENIUS_X96_326_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'ddc91de42dfc824e2b3866ef0b4e140b7805afdf15f0c44c608d000e6169fac3', 'parent is not exact X96_324'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'de3a50e8e5bfbdaa865f844b718d4588548d356f69b04157898630e6ece7dd01'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
APPLY = M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
LG, DUMP = M('Lacquire;', 'lg'), M('Lacquire;', 'dump258')
CTM = M('Ljava/lang/System;', 'currentTimeMillis'); LVAL = M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
LLV = M('Ljava/lang/Long;', 'longValue', '()J'); MGET = M('Ljava/util/Map;', 'get'); MPUT = M('Ljava/util/Map;', 'put')
CURT = M('Ljava/lang/Thread;', 'currentThread'); GST = M('Ljava/lang/Thread;', 'getStackTrace')
ATS = M('Ljava/util/Arrays;', 'toString', '([Ljava/lang/Object;)Ljava/lang/String;')
CONCAT = M('Ljava/lang/String;', 'concat')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_326 window-close logging; NO WARMUP')
PFX = 'X96_326 UI build stack: '
QUICK = 'X96_326 UI built again within 4 s of the previous build (the previous window closed early) - logcat follows'
WHY_Q, WHY_S, PROP = 'quick re-create (X96_326)', 'activity onStop (X96_326)', 'X96L326'
p.strings = sorted(set(d.strings + [NEWMSG, PFX, QUICK, WHY_Q, WHY_S, PROP])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
o = dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[APPLY] + 12), d.b, d.codes[APPLY] + 16))))
assert o[220][1] == M('Ljava/lang/System;', 'getProperties') and o[223] == [0x010c]          # v1 = Properties
assert o[244][0] & 255 == 0x29 and o[251] == [0x0022, T('Ljava/lang/StringBuilder;')]
assert o[256] == [0x041a, d.strings.index('X96_144 UI shutter selected ns=')] and o[271] == [0x0e11]
assert o[301] == [0x011a, d.strings.index('X96_142 CameraActivity stopped, key40 reset readback=')] and o[316] == [0x0e11]
a = A()
a.inv(0x71, CTM); a.e(0x020b)                                   # v2:v3 = now
a.cs(4, PROP); a.inv(0x72, MGET, 1, 4); a.e(0x050c)             # v5 = previous build time
a.inv(0x71, LVAL, 2, 3); a.e(0x060c); a.inv(0x72, MPUT, 1, 4, 6)
a.inv(0x71, CURT); a.e(0x070c); a.inv(0x6e, GST, 7); a.e(0x070c); a.inv(0x71, ATS, 7); a.e(0x070c)
a.cs(8, PFX); a.inv(0x6e, CONCAT, 8, 7); a.e(0x080c); a.inv(0x71, LG, 8)
a.br(0x38 | 5 << 8, 'end')
a.e(0x051f, T('Ljava/lang/Long;')); a.inv(0x6e, LLV, 5); a.e(0x090b)
a.e(0x099c, 9 << 8 | 2)                                         # sub-long v9, v2, v9
a.e(0x0b16, 4000); a.e(0x0b31, 11 << 8 | 9)                     # cmp-long v11, v9, 4000
a.br(0x3b | 11 << 8, 'end')                                     # if-gez -> end
a.cs(4, QUICK); a.inv(0x71, LG, 4); a.cs(4, WHY_Q); a.c(5, 1); a.inv(0x71, DUMP, 4, 5)
a.label('end')
b = A()
b.cs(1, WHY_S); b.c(2, 0); b.inv(0x71, DUMP, 1, 2)
p.IN[APPLY] = {251: a, 316: b}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (APPLY,)
mo = d.u4(52); maps = [s.unpack_from('<HHII', d.b, mo + 4 + i * 12) for i in range(d.u4(mo))]
assert next(x[2] for x in maps if x[0] == 0x1001) == 198
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)

# Validate: same methods, only bracket149 code changed, branch targets on instruction starts.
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
        oo = d.codes[i]; on = d.u4(oo + 12)
        old = list(s.unpack_from('<%dH' % on, d.b, oo + 16))
        # string indices shift (two new strings); compare after mapping old string ids
        mapped = []
        for j, x in d.ins(old):
            x = list(x)
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert ww == mapped, hex(i)
print('PASS classes5: methods equal; only acquire.apply changed (logging); branches land on instructions')

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename == 'classes5.dex': header(dst, i); dst.writestr(i, helper)
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == (helper if i.filename == 'classes5.dex' else src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())

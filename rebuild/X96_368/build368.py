#!/usr/bin/env python3
"""X96_368. Exact parent: X96_367. Only classes5 changes.

Owner 2026-12-15 10:36 ("a lot of first shot crashes" on the other X300U on 367; "the two telephoto shots ... are too
bright and off. Solve it please"). One change, on by default, with an off file:

1. Tele first 50 MP shot of a camera session: shutter max 1/50 s (the 362 rule) instead of 1/30 s (363).
   Both logs, 12-15 Dec: the camera driver died after the FIRST 50 MP request of a session in 4 of 16 tele ZSL first
   shots stretched to exactly 33.3 ms (viewfinder 10 ms in all 4), and in 0 of 32 tele first shots at any other
   shutter (8-20 ms before 363, 21.6 / 28.9 / 39-50 ms). Later shots of a session at 33.3 ms: 6 of 6 fine. Main camera
   first shots at 33.3 ms: 6 of 6 fine -> main unchanged.
   balET254 / balISO254 pc 94 (tele / teleconverter cap): if Download/x96_telefirst368_off.txt is absent and
   X96FS368 is not set, the cap is 20000000 (1/50 s). fire150 sets X96FS368 where every 50 MP burst path meets
   (pc 3170, also the 366 held burst); apply clears it on onConfigured (new session) before reset150.
Not in this build (checked and dropped): an "EV slider" fix. EXIF ExposureBias of the 10:31:55 tele shot (-1/6) looked
like a slider GCam ignored, but in all 90 decoded photos EXIF = GCam's shot EV (maker note /13/1/5, incl. our 230 / 231
offsets) rounded to the 1/6 EV AE step: GCam writes its own shot EV into the viewfinder request. -1/6 there is our
-0.0865 tele offset. Reading that request back as a "slider" would feed the offset back into itself.

Usage: python3 build368.py XENIUS_X96_367_UNSIGNED.apk XENIUS_X96_368_UNSIGNED.apk
"""

import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '88b9d885034ff857abe91eae17902f770f82f40bfd7d49cd8e26a436d38bf8d0', 'parent is not exact X96_367'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'ec84f2522b13687591a5d8ffbd33e3970930297c0a17ba05fd3afb6a850f1597'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_367' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_368 tele first 50 MP shot of a session max 1/50 s (off: '
                        'x96_telefirst368_off.txt); NO WARMUP')

OFF_TF, FS = 'x96_telefirst368_off.txt', 'X96FS368'
LTF = ('X96_368 tele: first 50 MP shot of this camera session, shutter max 1/50 s (1/30 s from the 2nd shot; '
       'off: x96_telefirst368_off.txt)')
NEW = [NEWMSG, OFF_TF, FS, LTF]
for k in NEW: assert k not in d.strings, k
for k in ['X96BL272', 'X96MANUALNS', 'onConfigured', '3']: assert k in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
A = p.A
S = d.strings.index

BET, BISO, FIRE, APPLY, RUN = (M('Lacquire;', 'balET254'), M('Lacquire;', 'balISO254'), M('Lacquire;', 'fire150'),
                              M('Lacquire;', 'apply'), M('Lacquire;', 'run'))
FLAG, LG, RESET150 = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('Lacquire;', 'reset150')
GETP = M('Ljava/lang/System;', 'getProperties')
MGET, MPUT, MREM = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/util/Map;', 'remove')

# ---- original instructions at the insertion points
for mi in (BET, BISO):
    o = ops(mi)
    assert o[10] == [0x0071, GETP, 0] and o[13] == [0x030c]                          # v3 = properties
    assert o[63] == [0x041a, S('X96MANUALNS')] and o[65] == [0x2072, MGET, 0x0043]     # v3 still the map at 63
    assert o[52] == [0x2512]                                                          # const/4 v5, 2 (tele / '9')
    assert o[88] == [0x0a17, 0xa055, 0x01fc] and o[91] == [0x2412] and o[92] == [0x4533, 5]
    assert o[94] == [0x0a17, 0xa055, 0x01fc] and o[97] == [0x0431, 0x0a08]           # tele cap 1/30 s (363); cmp-long
of, oa = ops(FIRE), ops(APPLY)
assert of[3170] == [0x031a, S('X96BL272')] and of[3172] == [0x3072, MPUT, 0x0239]    # all burst paths meet; v9 = map
assert of[3175] == [0x031a, S('X96SES272')] and of[3177] == [0x3072, MPUT, 0x0a39]
assert oa[3960] == [0xe120, T('Landroid/hardware/camera2/CameraCaptureSession;')]
assert oa[3964] == [0x011a, S('onConfigured')] and oa[3972] == [0x0071, RESET150, 0]
assert oa[3981] == [0x0e1f, T('Landroid/hardware/camera2/CameraCaptureSession;')] and oa[3991] == [0x021a, S('3')]

# ===================================================================================================== 1. tele first shot
# balET254 / balISO254 pc 94 (inside the try; only reached for the tele / teleconverter, v5 == 2): v3 = properties,
# v4 scratch (cmp-long writes it at 97), v10/v11 = the cap. First 50 MP shot of this session -> 1/50 s.
def first(log):
    f = A()
    f.cs(4, OFF_TF); f.inv(0x71, FLAG, 4); f.mr(4); f.ifz(4, 'orig', 0x39)
    f.cs(4, FS); f.inv(0x72, MGET, 3, 4); f.mr(4, 2); f.ifz(4, 'orig', 0x39)
    f.e(0x17 | 10 << 8, 20000000 & 0xffff, 20000000 >> 16)                          # const-wide/32 v10, 20000000
    if log: f.cs(4, LTF); f.inv(0x71, LG, 4)
    f.go(97)
    f.label('orig')
    return f
p.IN[BET] = {94: first(True)}
p.IN[BISO] = {94: first(False)}

# fire150 pc 3170 (every burst path, incl. the 366 held burst): this session has had its first 50 MP request.
fs = A(); fs.cs(3, FS); fs.inv(0x72, MPUT, 9, 3, 3)
p.IN[FIRE] = {3170: fs}

# apply pc 3972 (onConfigured, before reset150): a new session -> its first 50 MP shot is "first" again.
# v1 / v2: v1 is written at 3986, v2 at 3991, neither read before.
oc = A(); oc.inv(0x71, GETP); oc.mr(1, 2); oc.cs(2, FS); oc.inv(0x72, MREM, 1, 2)
p.IN[APPLY] = {3972: oc}

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert users == {RUN}
CHANGED = {BET, BISO, FIRE, APPLY, RUN}
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, oo in hctx['codes'].items():
    n_ = s.unpack_from('<I', helper, oo + 12)[0]; ww = list(s.unpack_from('<%dH' % n_, helper, oo + 16))
    items = list(hctx['ins'](ww)); starts = {j for j, x in items}
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
    if i in CHANGED: continue
    mapped = []
    for j, x in d.ins(code_of(i)):
        x = list(x)
        if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
        elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
        mapped += x
    assert ww == mapped, hex(i)
print('PASS classes5: only balET254, balISO254, fire150, apply (+ startup marker in run) changed; '
      'branches on instructions')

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

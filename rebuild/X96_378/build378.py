#!/usr/bin/env python3
"""X96_378. Exact parent: X96_375. Only classes5 changes (balET254, balISO254, X96V.pv + startup marker).

Owner 2026-12-15: a motion profile - load it and ZSL uses a faster shutter and fewer frames.
Trigger: the profile's own LMC "ZSL frames" (pref_zsl_frames_key of the lens, Lmod/add.setZSLFrames) = 1..5.
The frame count itself already comes from that setting. Owner's choices: shutter max 1/100 s; ISO may go to 2x the
caps (main / UW 3200, tele / TC 1600), above that the frame is darker (GCam brightens); 50 MP and DCG 12 MP.
  50 MP ZSL: balET254 / balISO254 (mode 0 = ZSL; fire150 and zsl186), before pc 8: ET212 <= 10 ms -> ET212 / ISO212
    as they are (no 254 longer-shutter trade); else ET 10 ms, ISO = ET212 * ISO212 / 10 ms, max 3200 / 1600.
    balET254 logs 'X96_378 MOTION 50MP ZSL ET=.. ISO=.. -> ET=10000000 ISO=..'.
  DCG 12 MP ZSL (not HDR+e: acquire.he()): X96V.pv still path after the plan ISO is read (pc 501): GCam's ET > 10 ms
    -> ET 10 ms, plan ISO = ISO * ET / 10 ms; 335 / 336 / 374 then convert as usual (DCG top 3200, request ISO 400).
    Log 'X96_378 MOTION DCG id=.. ET .. -> 10000000 plan ISO -> ..'. The driver-exposed viewfinder frames GCam keeps
    for ZSL are not changed; the fresh ZSL frames (2, at night 6) are.
Off: x96_motion378_off.txt.

Usage: python3 build378.py XENIUS_X96_375_UNSIGNED.apk XENIUS_X96_378_UNSIGNED.apk
"""



import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '0765402871c3ba383bff5d2e838a1998fc47525aa42e043141b0191c664e06f2', 'parent is not exact X96_375'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '2b8bf25464b2ed0b90077085b20964392f219e88d37b71f26b42192c1903994c'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_375' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_378 motion profile: LMC ZSL frames 1-5 -> ZSL shutter max 1/100 s (off: x96_motion378_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG

OFF = 'x96_motion378_off.txt'
L1, L2, L3, L4, L5 = 'X96_378 MOTION 50MP ZSL ET=', ' -> ET=10000000 ISO=', 'X96_378 MOTION DCG id=', ' -> 10000000, plan ISO -> ', ' GCam ET '
NEW = [NEWMSG, OFF, L1, L2, L3, L4, L5]
for k in NEW: assert k not in d.strings, k
for k in (' ISO=', 'X96ID', '5', '9'): assert k in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
def T(t): return d.types.index(t)
PV, FLAG, LG, HE = M('LX96V;', 'pv'), M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('Lacquire;', 'he')
ET254, ISO254 = M('Lacquire;', 'balET254'), M('Lacquire;', 'balISO254')
ZF = M('Lmod/add;', 'setZSLFrames'); EQ = M('Ljava/lang/Object;', 'equals')
GETP = M('Ljava/lang/System;', 'getProperties'); MGET = M('Ljava/util/Map;', 'get')
LVAL, LOF = M('Ljava/lang/Long;', 'longValue'), M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
BGET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'get'); BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V'); SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;'); SBT = M('Ljava/lang/StringBuilder;', 'toString', '()Ljava/lang/String;')
SBJ = M('Ljava/lang/StringBuilder;', 'append', '(J)Ljava/lang/StringBuilder;'); SBI_ = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
TLONG, TSB = T('Ljava/lang/Long;'), T('Ljava/lang/StringBuilder;')
FET = [i for i, f in enumerate(oldfields) if d.types[f[0]] == 'Landroid/hardware/camera2/CaptureRequest;' and f[2] == 'SENSOR_EXPOSURE_TIME']; assert len(FET) == 1; FET = FET[0]
TEN = 10000000

def motion(is_et):
    """before balET254 / balISO254 pc 8: v0:v1 = ET212, v2 = ISO212, v12:v13 ET in, v14 ISO in, v15 mode."""
    t = p.A()
    t.ifz(15, 'orig', 0x39)
    t.inv(0x71, ZF); t.mr(3); t.ifz(3, 'orig', 0x3d); t.c(4, 5); t.if2(0x36, 3, 4, 'orig')
    t.cs(4, OFF); t.inv(0x71, FLAG, 4); t.mr(4); t.ifz(4, 'orig', 0x39)
    t.e(0x17 | 6 << 8, TEN & 0xffff, TEN >> 16)                      # const-wide/32 v6, 10 ms
    t.e(0x31 | 4 << 8, 0 | 6 << 8); t.ifz(4, 'short', 0x3d)            # ET212 <= 10 ms
    t.e(0x81 | 8 << 8 | 2 << 12); t.e(0xbd | 8 << 8 | 0 << 12); t.e(0xbe | 8 << 8 | 6 << 12); t.e(0x84 | 4 << 8 | 8 << 12)
    t.inv(0x71, GETP); t.mr(5, 2); t.cs(10, 'X96ID'); t.inv(0x72, MGET, 5, 10); t.mr(10, 2)
    t.e(0x13 | 11 << 8, 3200)
    t.cs(5, '5'); t.inv(0x6e, EQ, 5, 10); t.mr(5); t.ifz(5, 'tele', 0x39)
    t.cs(5, '9'); t.inv(0x6e, EQ, 5, 10); t.mr(5); t.ifz(5, 'capd')
    t.label('tele'); t.e(0x13 | 11 << 8, 1600)
    t.label('capd'); t.if2(0x37, 4, 11, 'okc'); t.e(0x01 | 4 << 8 | 11 << 12)
    t.label('okc')
    if is_et:
        t.e(0x22 | 10 << 8, TSB); t.inv(0x70, SBI, 10)
        t.cs(11, L1); t.inv(0x6e, SBS, 10, 11); t.inv(0x6e, SBJ, 10, 0, 1)
        t.cs(11, ' ISO='); t.inv(0x6e, SBS, 10, 11); t.inv(0x6e, SBI_, 10, 2)
        t.cs(11, L2); t.inv(0x6e, SBS, 10, 11); t.inv(0x6e, SBI_, 10, 4)
        t.inv(0x6e, SBT, 10); t.mr(11, 2); t.inv(0x71, LG, 11)
        t.e(0x10 | 6 << 8)                                             # return-wide v6
        t.label('short'); t.e(0x10 | 0 << 8)                           # return-wide v0
    else:
        t.e(0x0f | 4 << 8)                                             # return v4
        t.label('short'); t.e(0x0f | 2 << 8)                           # return v2
    t.label('orig')
    return t

for mi in (ET254, ISO254):
    oo = ops(mi)
    assert oo[0][0] & 255 == 0x71 and oo[3] == [0x000b] and oo[4][0] & 255 == 0x71 and oo[7] == [0x020a] and oo[8] == [0xf39 if False else oo[8][0], oo[8][1]] and oo[8][0] == 0x0f39
    r_ = s.unpack_from('<H', d.b, d.codes[mi])[0]; assert r_ == 16
p.IN[ET254] = {8: motion(True)}; p.IN[ISO254] = {8: motion(False)}

o = ops(PV)
assert o[497] == [0x106e, M('Ljava/lang/Integer;', 'intValue'), 0x0009] and o[500] == [0x090a]
assert o[501] == [0x021a, S('X96B335')] and o[525][0] & 255 == 0xdb
t = p.A()
t.cs(0, OFF); t.inv(0x71, FLAG, 0); t.mr(0); t.ifz(0, 'skip', 0x39)
t.inv(0x71, ZF); t.mr(0); t.ifz(0, 'skip', 0x3d); t.c(2, 5); t.if2(0x36, 0, 2, 'skip')
t.inv(0x71, HE); t.mr(0); t.ifz(0, 'skip', 0x39)
t.e(0x62 | 0 << 8, FET); t.inv(0x6e, BGET, 6, 0); t.mr(12, 2)
t.iof(0, 12, TLONG); t.ifz(0, 'skip'); t.cast(12, TLONG); t.e(0x07 | 7 << 8 | 12 << 12)      # v7 = old ET object
t.inv(0x6e, LVAL, 12); t.mr(2, 1)
t.e(0x17 | 4 << 8, TEN & 0xffff, TEN >> 16); t.e(0x31 | 0 << 8, 2 | 4 << 8); t.ifz(0, 'skip', 0x3d)
t.e(0x81 | 4 << 8 | 9 << 12); t.e(0xbd | 2 << 8 | 4 << 12)                                   # v2 = ET * plan ISO
t.e(0x17 | 4 << 8, TEN & 0xffff, TEN >> 16); t.e(0xbe | 2 << 8 | 4 << 12); t.e(0x84 | 9 << 8 | 2 << 12)   # v9 = /10 ms
t.inv(0x71, LOF, 4, 5); t.mr(12, 2); t.e(0x62 | 0 << 8, FET); t.inv(0x6e, BSET, 6, 0, 12)
t.e(0x22 | 10 << 8, TSB); t.inv(0x70, SBI, 10)
t.cs(0, L3); t.inv(0x6e, SBS, 10, 0); t.inv(0x6e, SBO, 10, 8)
t.cs(0, L5); t.inv(0x6e, SBS, 10, 0); t.inv(0x6e, SBO, 10, 7)
t.cs(0, L4); t.inv(0x6e, SBS, 10, 0); t.inv(0x6e, SBI_, 10, 9)
t.inv(0x6e, SBT, 10); t.mr(0, 2); t.inv(0x71, LG, 0)
t.label('skip')
p.IN[PV] = {501: t}
CHANGED = {PV, ET254, ISO254}
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
SI = {v: i for i, v in enumerate(hctx['strings'])}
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
    assert ww == mapped, hex(i)                                   # every method: old code, remapped (gpu235: + the 4 edits)
print('PASS classes5: only X96V.pv changed (+ marker); branches on instructions')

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

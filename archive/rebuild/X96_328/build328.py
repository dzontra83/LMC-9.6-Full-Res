#!/usr/bin/env python3
"""X96_328 (fixed rebuild of the failed 327: X96C.result150 outs 3 -> 4, ART rejected X96C).
X96_328 = X96_326 + Experimental item 5 "Gentle HDR+e burst" (Download/x96_gentle328_on.txt, default OFF).
Why: the first long HDR+e burst after the camera opens sometimes gets no answer at all from the HAL (2 of 9 first
bursts in the 313/315/323 logs; 324's watchdog restarts the camera). 325 ruled out the still-request keys. Hypothesis:
the HAL is not ready for a long full-size queue (20+ frames of 120-200 ms) as its first full-size request.
What (switch on, HDR+ Enhanced, 2+ requests): fire150 submits the first request of the burst alone and keeps the
rest in System property X96R328; X96C.result150 (current generation, inside its catch-all try) submits the rest when
the first frame's result arrives. Same requests, exposures, callback and handler; only the submission is split
(about one frame of extra latency). X96BL272 still holds the full list, so retries are unchanged. A stale X96R328 is
cleared at every fire. If the first frame never answers, the 324 watchdog acts as before; when the rest is sent,
the watchdog heartbeat is cleared again, so a stall of the rest is caught too.
Logs: `X96_328 gentle HDR+e: first frame alone, rest after its result`, `X96_328 rest of burst submitted`.
Switch off: same behaviour as 326. Parent: exact X96_326. Only classes5.dex changes.

Usage: python3 build328.py XENIUS_X96_326_UNSIGNED.apk XENIUS_X96_328_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '9f54b792c5964965feec47948a86c531d68cd80d8a5b852a329f6726d5e8d07b', 'parent is not exact X96_326'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '08f81bb49e193e481a5d8739a7b38134ea2cedd4cab311e3c5b19e48569520a2'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
assert hashlib.sha256(d.b).hexdigest() == '08f81bb49e193e481a5d8739a7b38134ea2cedd4cab311e3c5b19e48569520a2'
FIRE, MK153, RES = M('Lacquire;', 'fire150'), M('Lacquire;', 'marker153'), M('LX96C;', 'result150')
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V'); TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
LG, FLAG, HE, VPARM = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154'), M('Lacquire;', 'he'), M('Lacquire;', 'vparm191')
MGET, MPUT, MREM = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/util/Map;', 'remove')
LSIZE, LGET = M('Ljava/util/List;', 'size'), M('Ljava/util/List;', 'get')
AINIT, AADD = M('Ljava/util/ArrayList;', '<init>', '()V'), M('Ljava/util/ArrayList;', 'add', '(Ljava/lang/Object;)Z')
BURST = M('Landroid/hardware/camera2/CameraCaptureSession;', 'captureBurst')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_328 gentle HDR+e opt-in; NO WARMUP')
SW, PROP = 'x96_gentle328_on.txt', 'X96R328'
LAB = 'Gentle HDR+e burst: first frame alone, rest after it arrives (328)'
LOG1 = 'X96_328 gentle HDR+e: first frame alone, rest after its result'
LOG2 = 'X96_328 rest of burst submitted'
p.strings = sorted(set(d.strings + [NEWMSG, SW, PROP, LAB, LOG1, LOG2])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
AL = T('Ljava/util/ArrayList;')

# A. fire150 (v9 Properties, v10 session, v2 list, v0 X96C callback, v5 handler; v1 v3 v4 v6 v8 free here).
o = ops_of(FIRE)
assert o[2303] == [0x1071, VPARM, 10] and o[2306] == [0x406e, BURST, 0x502a]
assert o[2309] == [0x031a, d.strings.index('X96BL272')] and o[2261] == [0x0222, AL]
assert o[2240] == [0x0022, T('LX96C;')] and o[2250] == [0x051a, d.strings.index('X96H')]
a = A()
a.cs(3, PROP); a.inv(0x72, MREM, 9, 3)                         # a stale rest list never survives into a new shot
a.cs(3, SW); a.inv(0x71, FLAG, 3); a.mr(3); a.ifz(3, 'orig')
a.inv(0x71, HE); a.mr(3); a.ifz(3, 'orig')                     # HDR+ Enhanced only
a.inv(0x72, LSIZE, 2); a.mr(1); a.c(3, 2); a.if2(0x34, 1, 3, 'orig')   # fewer than 2 requests: unchanged
a.e(0x22 | 3 << 8, AL); a.inv(0x70, AINIT, 3)                  # v3 = [first]
a.c(4, 0); a.inv(0x72, LGET, 2, 4); a.mr(4, 2); a.inv(0x6e, AADD, 3, 4)
a.e(0x22 | 8 << 8, AL); a.inv(0x70, AINIT, 8)                  # v8 = rest
a.c(6, 1); a.label('loop'); a.if2(0x35, 6, 1, 'done')
a.inv(0x72, LGET, 2, 6); a.mr(4, 2); a.inv(0x6e, AADD, 8, 4); a.e(0x06d8, 0x0106); a.go('loop')
a.label('done'); a.cs(4, PROP); a.inv(0x72, MPUT, 9, 4, 8)
a.cs(4, LOG1); a.inv(0x71, LG, 4)
a.inv(0x71, VPARM, 10); a.inv(0x6e, BURST, 10, 3, 0, 5)
a.go(2309)
a.label('orig')
p.IN[FIRE] = {2303: a}

# B. X96C.result150 at CU 12 (current generation only, inside its catch-all try): submit the rest once.
r = ops_of(RES)
assert r[4] == [0x011a, d.strings.index('X96CB148')] and r[10][0] & 255 == 0x33 and r[12][0] == 0x0162
b = A()
b.cs(1, PROP); b.inv(0x72, MREM, 0, 1); b.mr(2, 2); b.ifz(2, 'go')
b.cast(2, T('Ljava/util/List;'))
b.cs(3, 'X96H'); b.inv(0x72, MGET, 0, 3); b.mr(3, 2); b.cast(3, T('Landroid/os/Handler;'))
b.inv(0x6e, BURST, 7, 2, 6, 3)
b.cs(1, 'X96WD324'); b.inv(0x72, MREM, 0, 1)                 # watchdog must see a frame of the rest, not only the first
b.cs(1, LOG2); b.inv(0x71, LG, 1)
b.label('go')
p.IN[RES] = {12: b}; p.OUTS[RES] = 4                        # captureBurst {session, list, cb, handler}

# C. menu 4 -> 5 items, whitelist.
od, ot, ok = ops_of(DLG), ops_of(TOG), ops_of(MK153)
assert od[51] == [0x0313, 4] and all(od[j] == [0] for j in range(109, 202)) and od[202][0] & 255 == 0x6e
assert ot[0] == [0x0013, 4] and all(ot[j] == [0] for j in range(24, 61)) and ot[61][0] & 255 == 0x46
assert ok[113] == [0x0029, 15] and ok[105] == [0x011a, d.strings.index('x96_ui0322_on.txt')]
EQS = ok[107][1]
u = A(); u.c(6, 4); u.cs(7, LAB); u.e(0x074d, 0x0604); u.cs(7, SW); u.inv(0x71, FLAG, 7); u.mr(8); u.e(0x084e, 0x0605)
v = A(); v.c(2, 4); v.cs(3, SW); v.e(0x034d, 0x0201)
w = A(); w.cs(1, SW); w.inv(0x6e, EQS, 1, 5); w.mr(0); w.br(0x39, 115)
p.REPL[DLG] = {51: [0x0313, 5]}; p.REPL[TOG] = {0: [0x0013, 5]}
p.IN[DLG] = {109: u}; p.IN[TOG] = {24: v}; p.IN[MK153] = {113: w}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (FIRE, RES, DLG, TOG, MK153)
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
    for j, x in items:                                       # ART: invoke argument count must fit outs
        op = x[0] & 255
        if 0x6e <= op <= 0x72: assert (x[0] >> 12) <= no, ('outs', hex(i), j, x[0] >> 12, no)
        elif 0x74 <= op <= 0x78: assert (x[0] >> 8) <= no, ('outs/range', hex(i), j)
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
print('PASS classes5: methods equal; only fire150, X96C.result150, the two X96E onClick methods and marker153 changed; branches land on instructions')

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

#!/usr/bin/env python3
"""X96_319: send vivo.control.gyroID like vivo's stock camera (landscape AF test, opt-in).
Stock sets the session key vivo.control.gyroID on EVERY session (c5/h.m) from SessionParam.mGyroid, which the base
module fills with c9/d.y() = SensorManager.getDefaultSensor(TYPE_GYROSCOPE).getVersion() (1 if no gyro). GCam/RawR/Ray
never send it. 318 log fb9b82c9: at the same darkness (ISO 4551, 60 ms) portrait preview AF stays FOCUSED on every
frame, landscape keeps going to PASSIVE_SCAN with the lens moving; correct jpeg.orientation (318) did not change that.
Continuous AF rescans on detected camera motion; a wrong gyro identity/axis mapping would be orientation-dependent.

- acquire.startGyro205: after getDefaultSensor(4), store Sensor.getVersion() (reflection) as X96GYROV319, log it.
- acquire.apply session-key block (cameras 3/4/5/9): if Experimental item 7 / Download/x96_gyro319_on.txt, add
  vivo.control.gyroID = that value; log `X96_319 session key vivo.control.gyroID=N`.
- Menu item 7 + marker153 list entry.
Parent: exact X96_318. Only classes5.dex changes.

Usage: python3 build319.py XENIUS_X96_318_UNSIGNED.apk XENIUS_X96_319_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'ba2fa4a174214477004ebfdfd2faedc888368dc9355ab9f7e270eb522ab607ee', 'parent is not exact X96_318'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'ea69839456fcf591921d57616d8fb47193a6434f0377f2b788ffa31efc77970a'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
START, APPLY, MK153 = M('Lacquire;', 'startGyro205'), M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'), M('Lacquire;', 'marker153')
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V'); TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
FLAG, LG = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg')
GETPROPS = M('Ljava/lang/System;', 'getProperties'); MGET = M('Ljava/util/Map;', 'get'); MPUT = M('Ljava/util/Map;', 'put')
GETMETHOD = M('Ljava/lang/Class;', 'getMethod'); INVOKE = M('Ljava/lang/reflect/Method;', 'invoke')
KINIT = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V'); PICQ = M('Lpic;', 'q')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V'); SBTS = M('Ljava/lang/StringBuilder;', 'toString')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;'); SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
T_SENSOR, T_CLASSA, T_OBJA, T_INT, T_KEY, T_SB = T('Landroid/hardware/Sensor;'), T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;'), T('Ljava/lang/Integer;'), T('Landroid/hardware/camera2/CaptureRequest$Key;'), T('Ljava/lang/StringBuilder;')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_316 advance_fullsize opt-in; X96_317 menu fix; X96_318 preview orientation opt-in; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_319 gyroID opt-in; NO WARMUP')
MK = 'x96_gyro319_on.txt'
LAB = 'Send vivo gyro ID like the stock camera (319, AF test)'
NEWS = [NEWMSG, MK, LAB, 'X96GYROV319', 'getVersion', 'vivo.control.gyroID', 'X96_319 gyroscope version=',
        'X96_319 session key vivo.control.gyroID=', 'X96_319 gyroID not sent: gyroscope version unknown']
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
def newarr(a, dst, size_reg, t): a.e(0x23 | dst << 8 | size_reg << 12, t)
def log_obj(a, prefix, robj, sb, tmp):
    a.e(0x22 | sb << 8, T_SB); a.inv(0x70, SBI, sb); a.cs(tmp, prefix); a.inv(0x6e, SBS, sb, tmp); a.inv(0x6e, SBO, sb, robj)
    a.inv(0x6e, SBTS, sb); a.mr(sb, 2); a.inv(0x71, LG, sb)

# A. startGyro205: v1 = SensorManager, v2 = gyroscope Sensor (non-null) at CU 92; v3..v6 free until 92 rewrites v3/v4.
og = ops_of(START); assert og[86][1] == M('Landroid/hardware/SensorManager;', 'getDefaultSensor') and og[89] == [0x020c] and og[90][0] == 0x0238 and og[92][0] == 0x0322
a = A()
a.e(0x1c | 3 << 8, T_SENSOR); a.cs(4, 'getVersion'); a.c(5, 0); newarr(a, 5, 5, T_CLASSA); a.inv(0x6e, GETMETHOD, 3, 4, 5); a.mr(3, 2)
a.c(5, 0); newarr(a, 5, 5, T_OBJA); a.inv(0x6e, INVOKE, 3, 2, 5); a.mr(3, 2)
a.inv(0x71, GETPROPS); a.mr(4, 2); a.cs(5, 'X96GYROV319'); a.inv(0x72, MPUT, 4, 5, 3)
log_obj(a, 'X96_319 gyroscope version=', 3, 5, 6)
p.IN[START] = {92: a}

# B. apply session-key block: before the 316 block (const-string v2,'x96_afs316_on.txt'). v0 = camera id, v14 = pic.
oa = ops_of(APPLY)
AT = [j for j, x in oa.items() if x == [0x021a, d.strings.index('x96_afs316_on.txt')]]; assert len(AT) == 1; AT = AT[0]
assert oa[AT - 3][0] & 0xff == 0x6e and oa[AT - 3][1] == PICQ
b = A()
b.cs(2, MK); b.inv(0x71, FLAG, 2); b.mr(2); b.br(0x38 | 2 << 8, 'skip')
b.inv(0x71, GETPROPS); b.mr(2, 2); b.cs(3, 'X96GYROV319'); b.inv(0x72, MGET, 2, 3); b.mr(3, 2); b.br(0x39 | 3 << 8, 'have')
b.cs(2, 'X96_319 gyroID not sent: gyroscope version unknown'); b.inv(0x71, LG, 2); b.go('skip')
b.label('have')
b.e(0x22 | 2 << 8, T_KEY); b.cs(4, 'vivo.control.gyroID'); b.e(0x1c | 1 << 8, T_INT); b.inv(0x70, KINIT, 2, 4, 1)
b.e(0x1f | 3 << 8, T_INT); b.inv(0x6e, PICQ, 14, 2, 3)
log_obj(b, 'X96_319 session key vivo.control.gyroID=', 3, 2, 4)
b.label('skip')
p.IN[APPLY] = {AT: b}

# C. menu item 7 + marker153.
od, ot, ok = ops_of(DLG), ops_of(TOG), ops_of(MK153)
assert od[51] == [0x0313, 6] and all(od[j] == [0] for j in range(135, 148)) and od[122] == [0x5612]
assert ot[0] == [0x0013, 6] and all(ot[j] == [0] for j in range(34, 39)) and ot[29] == [0x5212]
assert ok[81] == [0x0029, 15] and ok[73] == [0x011a, d.strings.index('x96_ori318_on.txt')]
EQS = ok[75][1]
u = A(); u.c(6, 6); u.cs(7, LAB); u.e(0x074d, 0x0604); u.cs(7, MK); u.inv(0x71, FLAG, 7); u.mr(8); u.e(0x084e, 0x0605)
v = A(); v.c(2, 6); v.cs(3, MK); v.e(0x034d, 0x0201)
w = A(); w.cs(1, MK); w.inv(0x6e, EQS, 1, 5); w.mr(0); w.br(0x39, 83)
p.REPL[DLG] = {51: [0x0313, 7]}; p.REPL[TOG] = {0: [0x0013, 7]}
p.IN[DLG] = {135: u}; p.IN[TOG] = {34: v}; p.IN[MK153] = {81: w}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (START, APPLY, DLG, TOG, MK153)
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
print('PASS classes5: methods equal; only startGyro205, apply, the two X96E onClick methods and marker153 changed; branches land on instructions')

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

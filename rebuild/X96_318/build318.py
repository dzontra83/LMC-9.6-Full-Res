#!/usr/bin/env python3
"""X96_318: tell the camera HAL how the phone is held, like vivo's stock camera does (landscape AF test).
Stock (ImageRotationAddition.updateDeviceOrientation) re-submits its PREVIEW request with android.jpeg.orientation =
(sensorOrientation + deviceOrientation) % 360 every time the phone turns. GCam's activity is portrait-locked and never
puts the device rotation into preview requests. With key40 the HAL runs vivo-camera behaviour, so it may be missing it.

Opt-in: Experimental item 6 / Download/x96_ori318_on.txt.
- LX96V.sm (every main preview result): lazily registers an accelerometer listener (GCam's own class `idz`, made
  and registered through reflection; it stores values[0] in field `l`), snaps x to device orientation 0/90/270 with
  hysteresis (|x|>6 m/s^2 landscape, |x|<3 portrait), and on a change calls LX96V.ri() to re-send the viewfinder
  request.
- LX96V.ov (every main preview builder): sets android.jpeg.orientation = (90 + device) % 360 (main sensor 90 deg)
  and logs old/new on change.
- acquire.stopGyro205 (activity stop / gyro stop): unregisters the listener.
- X96E menu item 6 and marker153 list entry.
Parent: exact X96_317. Only classes5.dex changes.

Usage: python3 build318.py XENIUS_X96_317_UNSIGNED.apk XENIUS_X96_318_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'e7e01bb57d82c57344c988f006e0df6773bd09dac960f4cc330f43a6ee1d529c', 'parent is not exact X96_317'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '35db7052e4626c795962b765896653c542910b4a722fb3af83b083260750f778'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t):
    return d.types.index(t)
SM, OV, STOP, MK153 = M('LX96V;', 'sm'), M('LX96V;', 'ov'), M('Lacquire;', 'stopGyro205'), M('Lacquire;', 'marker153')
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V'); TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
FLAG, LG, RI = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('LX96V;', 'ri')
GETPROPS = M('Ljava/lang/System;', 'getProperties'); MGET = M('Ljava/util/Map;', 'get'); MPUT = M('Ljava/util/Map;', 'put'); MREM = M('Ljava/util/Map;', 'remove')
FORNAME = M('Ljava/lang/Class;', 'forName'); GETMETHOD = M('Ljava/lang/Class;', 'getMethod'); GETDF = M('Ljava/lang/Class;', 'getDeclaredField')
INVOKE = M('Ljava/lang/reflect/Method;', 'invoke'); FGET = M('Ljava/lang/reflect/Field;', 'get'); FSETACC = M('Ljava/lang/reflect/Field;', 'setAccessible')
SYSSVC = M('Landroid/content/Context;', 'getSystemService'); GDS = M('Landroid/hardware/SensorManager;', 'getDefaultSensor')
IVALUEOF = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'); IINT = M('Ljava/lang/Integer;', 'intValue'); FFLOAT = M('Ljava/lang/Float;', 'floatValue')
KINIT = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
BGET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'get'); BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
OEQ = M('Ljava/lang/Object;', 'equals'); SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V'); SBTS = M('Ljava/lang/StringBuilder;', 'toString')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;'); SBN = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
T_CLASS, T_CLASSA, T_OBJA = T('Ljava/lang/Class;'), T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;')
T_CTX, T_SM, T_SENSOR, T_INT, T_FLT = T('Landroid/content/Context;'), T('Landroid/hardware/SensorManager;'), T('Landroid/hardware/Sensor;'), T('Ljava/lang/Integer;'), T('Ljava/lang/Float;')
T_FIELD, T_STR, T_KEY, T_BLD, T_SB = T('Ljava/lang/reflect/Field;'), T('Ljava/lang/String;'), T('Landroid/hardware/camera2/CaptureRequest$Key;'), T('Landroid/hardware/camera2/CaptureRequest$Builder;'), T('Ljava/lang/StringBuilder;')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_316 advance_fullsize opt-in; X96_317 menu fix; NO WARMUP'
NEWMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_316 advance_fullsize opt-in; X96_317 menu fix; X96_318 preview orientation opt-in; NO WARMUP'
MK = 'x96_ori318_on.txt'
LAB = 'Tell the camera how the phone is held, main (318, AF test)'
NEWS = [NEWMSG, MK, LAB, 'X96ACC318', 'X96ACCF318', 'X96ACCSM318', 'X96ORI318', 'X96ORIA318', 'android.app.ActivityThread',
        'currentApplication', 'sensor', 'idz', 'getDeclaredConstructors', 'java.lang.reflect.Constructor', 'newInstance',
        'registerListener', 'unregisterListener', 'android.hardware.SensorEventListener', 'TYPE', 'l',
        'X96_318 accelerometer listener registered', 'X96_318 accelerometer listener removed', 'X96_318 device orientation=',
        'android.jpeg.orientation', 'X96_318 preview android.jpeg.orientation=', ' (was ', ') device=']
p.strings = sorted(set(d.strings + NEWS))
p.SI = {v: i for i, v in enumerate(p.strings)}
assert len(p.strings) < 65536
p.remap = [p.SI[v] for v in d.strings]
p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi):
    return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
def newarr(a, dst, size_reg, t): a.e(0x23 | dst << 8 | size_reg << 12, t)
def aput_o(a, v, arr, idx): a.e(0x4d | v << 8, arr | idx << 8)
def ccls(a, r, t): a.e(0x1c | r << 8, t)
def cast(a, r, t): a.e(0x1f | r << 8, t)
def chigh(a, r, hi): a.e(0x15 | r << 8, hi)
def cmp(a, op, dst, x, y): a.e(op | dst << 8, x | y << 8)
def mv(a, dst, src): a.e(0x01 | dst << 8 | src << 12)

# ---------- A. LX96V.sm: registration + orientation tracking (before CU 2; v15 = this; use v0..v14) ----------
om = ops_of(SM); assert om[0] == [0x0f08, 23] and 2 in om
a = A()
a.cs(0, MK); a.inv(0x71, FLAG, 0); a.mr(0); a.br(0x38, 'end')
a.inv(0x71, GETPROPS); a.mr(1, 2)
a.cs(2, 'X96ACC318'); a.inv(0x72, MGET, 1, 2); a.mr(3, 2); a.br(0x39 | 3 << 8, 'have')
a.inv(0x72, MPUT, 1, 2, 2)                                     # one attempt only: placeholder (the key string)
a.cs(4, 'android.app.ActivityThread'); a.inv(0x71, FORNAME, 4); a.mr(4, 2)
a.c(5, 0); newarr(a, 6, 5, T_CLASSA); a.cs(7, 'currentApplication'); a.inv(0x6e, GETMETHOD, 4, 7, 6); a.mr(4, 2)
newarr(a, 6, 5, T_OBJA); a.c(7, 0); a.inv(0x6e, INVOKE, 4, 7, 6); a.mr(4, 2); cast(a, 4, T_CTX)
a.cs(5, 'sensor'); a.inv(0x6e, SYSSVC, 4, 5); a.mr(4, 2); cast(a, 4, T_SM)              # v4 = SensorManager
a.cs(5, 'idz'); a.inv(0x71, FORNAME, 5); a.mr(5, 2)                                     # v5 = class idz
ccls(a, 6, T_CLASS); a.cs(7, 'getDeclaredConstructors'); a.c(8, 0); newarr(a, 8, 8, T_CLASSA)
a.inv(0x6e, GETMETHOD, 6, 7, 8); a.mr(6, 2)
a.c(8, 0); newarr(a, 8, 8, T_OBJA); a.inv(0x6e, INVOKE, 6, 5, 8); a.mr(6, 2); cast(a, 6, T_OBJA)
a.c(7, 0); a.e(0x46 | 6 << 8, 6 | 7 << 8)                                               # aget-object v6, v6, v7 (constructor)
a.cs(7, 'java.lang.reflect.Constructor'); a.inv(0x71, FORNAME, 7); a.mr(7, 2); a.cs(8, 'newInstance')
a.c(9, 1); newarr(a, 9, 9, T_CLASSA); ccls(a, 10, T_OBJA); a.c(11, 0); aput_o(a, 10, 9, 11)
a.inv(0x6e, GETMETHOD, 7, 8, 9); a.mr(7, 2)                                             # Constructor.newInstance(Object[])
a.c(8, 15); newarr(a, 8, 8, T_OBJA); a.c(9, 14); aput_o(a, 4, 8, 9)                     # 15 args, last = SensorManager
a.c(9, 1); newarr(a, 9, 9, T_OBJA); a.c(10, 0); aput_o(a, 8, 9, 10)
a.inv(0x6e, INVOKE, 7, 6, 9); a.mr(6, 2)                                                # v6 = new idz(...)
ccls(a, 7, T_SM); a.cs(8, 'registerListener'); a.c(9, 3); newarr(a, 9, 9, T_CLASSA)
a.cs(10, 'android.hardware.SensorEventListener'); a.inv(0x71, FORNAME, 10); a.mr(10, 2); a.c(11, 0); aput_o(a, 10, 9, 11)
ccls(a, 10, T_SENSOR); a.c(11, 1); aput_o(a, 10, 9, 11)
ccls(a, 10, T_INT); a.cs(11, 'TYPE'); a.inv(0x6e, GETDF, 10, 11); a.mr(10, 2); a.c(11, 0); a.inv(0x6e, FGET, 10, 11); a.mr(10, 2)
a.c(11, 2); aput_o(a, 10, 9, 11)
a.inv(0x6e, GETMETHOD, 7, 8, 9); a.mr(7, 2)                                             # registerListener(L,Sensor,int)
a.c(8, 1); a.inv(0x6e, GDS, 4, 8); a.mr(8, 2)                                           # TYPE_ACCELEROMETER
a.c(9, 3); newarr(a, 9, 9, T_OBJA); a.c(10, 0); aput_o(a, 6, 9, 10); a.c(10, 1); aput_o(a, 8, 9, 10)
a.c(10, 3); a.inv(0x71, IVALUEOF, 10); a.mr(10, 2); a.c(11, 2); aput_o(a, 10, 9, 11)       # SENSOR_DELAY_NORMAL
a.inv(0x6e, INVOKE, 7, 4, 9)
a.cs(7, 'l'); a.inv(0x6e, GETDF, 5, 7); a.mr(7, 2); a.c(8, 1); a.inv(0x6e, FSETACC, 7, 8)
a.cs(8, 'X96ACCF318'); a.inv(0x72, MPUT, 1, 8, 7)
a.cs(8, 'X96ACCSM318'); a.inv(0x72, MPUT, 1, 8, 4)
a.inv(0x72, MPUT, 1, 2, 6)
a.cs(0, 'X96_318 accelerometer listener registered'); a.inv(0x71, LG, 0)
a.go('end')
a.label('have')
a.e(0x20 | 4 << 8 | 3 << 12, T_STR); a.br(0x39 | 4 << 8, 'end')                         # placeholder: registration failed
a.cs(4, 'X96ACCF318'); a.inv(0x72, MGET, 1, 4); a.mr(4, 2); a.br(0x38 | 4 << 8, 'end'); cast(a, 4, T_FIELD)
a.inv(0x6e, FGET, 4, 3); a.mr(4, 2); cast(a, 4, T_FLT); a.inv(0x6e, FFLOAT, 4); a.mr(4)   # v4 = accel x (m/s^2)
a.cs(5, 'X96ORI318'); a.inv(0x72, MGET, 1, 5); a.mr(6, 2)
a.c(7, -1); a.br(0x38 | 6 << 8, 'cur'); cast(a, 6, T_INT); a.inv(0x6e, IINT, 6); a.mr(7)
a.label('cur'); mv(a, 8, 7)
chigh(a, 9, 0xC0C0); cmp(a, 0x2e, 10, 4, 9); a.br(0x3b | 10 << 8, 'c2'); a.c(8, 90); a.go('dec')     # x < -6 -> 90
a.label('c2'); chigh(a, 9, 0x40C0); cmp(a, 0x2d, 10, 4, 9); a.br(0x3d | 10 << 8, 'c3'); a.c(8, 270); a.go('dec')  # x > 6 -> 270
a.label('c3'); chigh(a, 9, 0x4040); cmp(a, 0x2e, 10, 4, 9); a.br(0x3b | 10 << 8, 'dec')        # |x| < 3 -> 0
chigh(a, 9, 0xC040); cmp(a, 0x2d, 10, 4, 9); a.br(0x3d | 10 << 8, 'dec'); a.c(8, 0)
a.label('dec'); a.if2(0x32, 8, 7, 'end')
a.inv(0x71, IVALUEOF, 8); a.mr(9, 2); a.inv(0x72, MPUT, 1, 5, 9)
a.e(0x22 | 10 << 8, T_SB); a.inv(0x70, SBI, 10); a.cs(11, 'X96_318 device orientation='); a.inv(0x6e, SBS, 10, 11)
a.inv(0x6e, SBN, 10, 8); a.inv(0x6e, SBTS, 10); a.mr(10, 2); a.inv(0x71, LG, 10)
a.inv(0x6e, RI, 15)
a.label('end')
p.IN[SM] = {2: a}

# ---------- B. LX96V.ov: write the orientation into every main preview builder (CU 0; v13 this, v14 builder) ----------
oo = ops_of(OV); assert oo[0][0] & 0xff == 0x52
b = A()
b.cs(0, MK); b.inv(0x71, FLAG, 0); b.mr(0); b.br(0x38, 'oend')
b.inv(0x71, GETPROPS); b.mr(1, 2); b.cs(2, 'X96ORI318'); b.inv(0x72, MGET, 1, 2); b.mr(3, 2); b.br(0x38 | 3 << 8, 'oend')
cast(b, 3, T_INT); b.inv(0x6e, IINT, 3); b.mr(3)
b.e(0xd0 | 4 << 8 | 3 << 12, 90); b.e(0xd4 | 4 << 8 | 4 << 12, 360)                    # v4 = (90 + device) % 360
b.e(0x22 | 5 << 8, T_KEY); b.cs(6, 'android.jpeg.orientation'); ccls(b, 7, T_INT); b.inv(0x70, KINIT, 5, 6, 7)
cast(b, 14, T_BLD); b.inv(0x6e, BGET, 14, 5); b.mr(8, 2)
b.inv(0x71, IVALUEOF, 4); b.mr(9, 2); b.inv(0x6e, BSET, 14, 5, 9)
b.cs(2, 'X96ORIA318'); b.inv(0x72, MGET, 1, 2); b.mr(10, 2); b.inv(0x6e, OEQ, 9, 10); b.mr(11); b.br(0x39 | 11 << 8, 'oend')
b.inv(0x72, MPUT, 1, 2, 9)
b.e(0x22 | 10 << 8, T_SB); b.inv(0x70, SBI, 10)
b.cs(11, 'X96_318 preview android.jpeg.orientation='); b.inv(0x6e, SBS, 10, 11); b.inv(0x6e, SBN, 10, 4)
b.cs(11, ' (was '); b.inv(0x6e, SBS, 10, 11); b.inv(0x6e, SBO, 10, 8)
b.cs(11, ') device='); b.inv(0x6e, SBS, 10, 11); b.inv(0x6e, SBN, 10, 3)
b.inv(0x6e, SBTS, 10); b.mr(10, 2); b.inv(0x71, LG, 10)
b.label('oend')
p.IN[OV] = {0: b}

# ---------- C. acquire.stopGyro205: unregister (CU 0, inside its catch-all try; regs 3 -> 8, outs 2 -> 3) ----------
ou = ops_of(STOP); assert ou[0][0] == 0x0071 and ou[0][1] == GETPROPS
c = A()
c.inv(0x71, GETPROPS); c.mr(0, 2); c.cs(1, 'X96ACC318'); c.inv(0x72, MREM, 0, 1); c.mr(2, 2); c.br(0x38 | 2 << 8, 'uend')
c.e(0x20 | 3 << 8 | 2 << 12, T_STR); c.br(0x39 | 3 << 8, 'uend')
c.cs(1, 'X96ACCSM318'); c.inv(0x72, MGET, 0, 1); c.mr(3, 2); c.br(0x38 | 3 << 8, 'uend')
ccls(c, 4, T_SM); c.cs(5, 'unregisterListener'); c.c(6, 1); newarr(c, 6, 6, T_CLASSA)
c.cs(7, 'android.hardware.SensorEventListener'); c.inv(0x71, FORNAME, 7); c.mr(7, 2); c.c(1, 0); aput_o(c, 7, 6, 1)
c.inv(0x6e, GETMETHOD, 4, 5, 6); c.mr(4, 2)
c.c(5, 1); newarr(c, 5, 5, T_OBJA); c.c(1, 0); aput_o(c, 2, 5, 1); c.inv(0x6e, INVOKE, 4, 3, 5)
c.cs(1, 'X96ORI318'); c.inv(0x72, MREM, 0, 1); c.cs(1, 'X96ORIA318'); c.inv(0x72, MREM, 0, 1)
c.cs(1, 'X96_318 accelerometer listener removed'); c.inv(0x71, LG, 1)
c.label('uend')
p.IN[STOP] = {0: c}; p.REGS[STOP] = 8; p.OUTS[STOP] = 3

# ---------- D. menu item 6 + marker153 list ----------
od, ot, ok = ops_of(DLG), ops_of(TOG), ops_of(MK153)
assert od[51] == [0x0313, 5] and all(od[j] == [0] for j in range(122, 135)) and od[109] == [0x4612]
assert ot[0] == [0x0013, 5] and all(ot[j] == [0] for j in range(29, 34)) and ot[24] == [0x4212]
assert ok[73] == [0x0029, 15] and ok[71] == [0x0039, 4] and ok[65] == [0x011a, d.strings.index('x96_afs316_on.txt')]
EQS = ok[67][1]
u = A(); u.c(6, 5); u.cs(7, LAB); u.e(0x074d, 0x0604); u.cs(7, MK); u.inv(0x71, FLAG, 7); u.mr(8); u.e(0x084e, 0x0605)
v = A(); v.c(2, 5); v.cs(3, MK); v.e(0x034d, 0x0201)
w = A(); w.cs(1, MK); w.inv(0x6e, EQS, 1, 5); w.mr(0); w.br(0x39, 75)
p.REPL[DLG] = {51: [0x0313, 6]}; p.REPL[TOG] = {0: [0x0013, 6]}
p.IN[DLG] = {122: u}; p.IN[TOG] = {29: v}; p.IN[MK153] = {73: w}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (SM, OV, STOP, DLG, TOG, MK153)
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
print('PASS classes5: methods equal; only sm, ov, stopGyro205, the two X96E onClick methods and marker153 changed; branches land on instructions')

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

"""X96_383 autofocus changes. All offsets refer to the hash-checked X96_382 classes5."""
import struct
import dexinfo as d
import reloc306 as p

V = 'LX96V;'
AC = 'Lacquire;'
C2 = 'Landroid/hardware/camera2/'
RQ, RS, CH, BU = (C2 + n + ';' for n in ('CaptureRequest', 'CaptureResult', 'CameraCharacteristics', 'CaptureRequest$Builder'))
OBJ, INT, LONG, FLOAT, STR, SB = ('Ljava/lang/' + n + ';' for n in ('Object', 'Integer', 'Long', 'Float', 'String', 'StringBuilder'))
ARR = '[' + OBJ
CLOCK = 'Landroid/os/SystemClock;'
AB = 'CONTROL_AE_ANTIBANDING_MODE'
CAP = 'CONTROL_AE_AVAILABLE_ANTIBANDING_MODES'
STABLE_OFF = 'x96_afstable383_off.txt'
HOLD_OFF = 'x96_afhold383_off.txt'
FLICKER_OFF = 'x96_antiflicker383_off.txt'
LOCK = 'X96_383 AF_STABLE lock d='
KEEP = 'X96_383 AF_STABLE no usable sample, keeping AF'
HOLD = 'X96_383 AF_HOLD start d='
RELEASE = 'X96_383 AF_HOLD release'
TAP = 'X96_383 AF_HOLD tap/cancel release'
BAND = 'X96_383 preview AUTO -> 50Hz'
BAND_OK = 'X96AB50Cap383'
AGE = ' age_ms='
LAST = ' last_d='
LOG_REQ = ' req_AB='
LOG_RES = ' res_AB='
LATEST = 'X96_383 VF distance before AF decision='
ORIG = 'X96_076 AF left on (no focus lock), viewfinder focus was '
MAX_AGE = 1500
GAP = 250
HOLD_MS = 850
DWELL = 500
F = {
    'af383Shot': ARR,          # atomic publication [Float D, Long elapsed-ms, camera ID, session]
    'af383N': 'I',             # consecutive stationary samples, compared with the first
    'af383Anchor': 'F',
    'af383Since': 'J',
    'af383Last': 'J',
    'af383Light': 'J',         # ET in ns times ISO, at start of run
    'af383Held': FLOAT,        # non-null only while reissuing the preview under our hold
    'af383Until': 'J',
    'af383Pause': 'J',
    'af383Session': OBJ,
    'af383Issued': OBJ,        # identify our own immutable repeating request in hc()
    'af383Sensor': 'J',       # reject duplicate and out-of-order callbacks
}
TYPE = d.types.index


def method(cls, name, sig=None):
    ids = [i for i, (c, n, s) in enumerate(d.methods) if (c, n) == (cls, name) and (sig is None or sig == s)]
    assert len(ids) == 1, (cls, name, sig, ids)
    return ids[0]


def field(cls, name):
    (idx,) = [i for i, (c, _, n) in enumerate(p.FIELDS) if d.types[c] == cls and n == name]
    return idx


def ops(mi):
    co = d.codes[mi]
    return dict(d.ins(list(struct.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))))


def prepare():
    old = [(c, t, d.strings[n]) for c, t, n in (struct.unpack_from('<HHI', d.b, d.u4(84) + i*8) for i in range(d.u4(80)))]
    (marker,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
                 if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_382' in marker and marker.endswith('; NO WARMUP')
    new = marker.replace('; NO WARMUP', '; X96_383 stable 50 MP AF, bounded main preview hold, main preview 50Hz; NO WARMUP')
    strings = [new, AB, CAP, STABLE_OFF, HOLD_OFF, FLICKER_OFF, LOCK, KEEP, HOLD,
               RELEASE, TAP, BAND, BAND_OK, AGE, LAST, LOG_REQ, LOG_RES, LATEST, *F]
    p.strings = sorted(set(d.strings + strings))
    p.SI = {s: i for i, s in enumerate(p.strings)}
    p.remap = [p.SI[new if s == marker else s] for s in d.strings]
    added = [(TYPE(V), TYPE(t), n) for n, t in F.items()]
    # Refer to the platform's public fields directly. No hidden APIs, new method IDs or new types.
    for cls, name in ((RQ, AB), (RS, AB), (CH, CAP)):
        added.append((TYPE(cls), TYPE(cls[:-1] + '$Key;'), name))
    p.FIELDS = sorted(old + added, key=lambda x: (x[0], x[2], x[1]))
    p.FREMAP = [p.FIELDS.index(x) for x in old]
    p.NEW_BY_CLASS = {TYPE(V): [(field(V, n), 0x41) for n in F]}  # public volatile
    p.IN, p.REPL, p.REGS, p.OUTS = {}, {}, {}, {}
    return marker, new


class A(p.A):
    def mov(self, dst, src):
        self.e(0x07 | dst << 8 | src << 12)

    def wide(self, r, value):
        self.e(0x16 | r << 8, value)

    def bin(self, op, dst, a, b):
        self.e(op | dst << 8, a | b << 8)

    def call(self, cls, name, out, *regs, kind=2, op=0x6e, sig=None):
        assert all(0 <= r < 16 for r in regs) and len(regs) <= 4
        self.inv(op, method(cls, name, sig), *regs)
        if out is not None:
            self.mr(out, kind)

    def stat(self, cls, name, out, *regs, kind=2, sig=None):
        self.call(cls, name, out, *regs, op=0x71, kind=kind, sig=sig)

    def now(self, r):
        self.stat(CLOCK, 'elapsedRealtime', r, kind=1)

    def skip_if_off(self, key, label, tmp=0):
        self.cs(tmp, key)
        self.stat(AC, 'flag154', tmp, tmp, kind=0)
        self.ifz(tmp, label, 0x39)

    def prop(self, props, key, out, tmp):
        self.cs(tmp, key)
        self.call('Ljava/util/Map;', 'get', out, props, tmp, op=0x72)

    def var(self, r, name, owner=5, write=False):
        cls, typ, _ = p.FIELDS[field(V, name)]
        suffix = {'J': 1, 'I': 0, 'F': 0}.get(d.types[typ], 2)
        self.e((0x59 if write else 0x52) + suffix | r << 8 | owner << 12, field(V, name))

    def store(self, r, name, owner=5):
        self.var(r, name, owner, True)

    def getkey(self, cls, src, key, out, tmp=0):
        self.e(0x62 | tmp << 8, field(RQ if cls == BU else cls, key))
        self.call(cls, 'get', out, src, tmp)

    def setkey(self, builder, key, r, tmp=0):
        self.e(0x62 | tmp << 8, field(RQ, key))
        self.call(BU, 'set', None, builder, tmp, r)

    def unbox(self, r, cls, bad, tmp=0, dst=None):
        assert r != tmp
        self.iof(tmp, r, TYPE(cls))
        self.ifz(tmp, bad)
        self.cast(r, TYPE(cls))
        self.call(cls, {INT: 'intValue', FLOAT: 'floatValue', LONG: 'longValue'}[cls],
                  r if dst is None else dst, r, kind=1 if cls == LONG else 0)

    def eqstr(self, r, s, miss, tmp=0):
        self.cs(tmp, s)
        self.call(OBJ, 'equals', tmp, tmp, r, kind=0)
        self.ifz(tmp, miss)

    def valid(self, r, fail, tmp=0):
        # DEX cmpl-float yields -1 on NaN. A positive infinity fails the second test.
        self.c(tmp, 0)
        self.bin(0x2d, tmp, r, tmp)
        self.ifz(tmp, fail, 0x3d)
        self.c(tmp, 0x7f800000)
        self.bin(0x2e, tmp, r, tmp)
        self.ifz(tmp, fail, 0x3b)

    def log(self, msg, tmp=0):
        self.cs(tmp, msg)
        self.stat(AC, 'lg', None, tmp)

    def msg(self, sb, tmp, *parts):
        self.e(0x22 | sb << 8, TYPE(SB))
        self.call(SB, '<init>', None, sb, op=0x70, sig='()V')
        for part in parts:
            if isinstance(part, str):
                self.cs(tmp, part)
                regs, typ = [tmp], STR
            else:
                typ, r = part
                regs = [r, r+1] if typ == 'J' else [r]
            self.call(SB, 'append', None, sb, *regs, sig='(' + typ + ')' + SB)
        self.call(SB, 'toString', tmp, sb)
        self.stat(AC, 'lg', None, tmp)

    def clear(self, owner, tmp, hold=False):
        self.c(tmp, 0)
        self.store(tmp, 'af383Shot', owner)
        self.store(tmp, 'af383N', owner)
        if hold:
            self.store(tmp, 'af383Held', owner)
            self.store(tmp, 'af383Issued', owner)

    def idle(self, cls, src, key, bad, label):
        self.getkey(cls, src, key, 1)
        self.ifz(1, label)
        self.unbox(1, INT, bad)
        self.ifz(1, bad, 0x39)
        self.label(label)

    def continuous(self, r, fail, label, tmp=0):
        self.c(tmp, 3)
        self.if2(0x32, r, tmp, label)
        self.c(tmp, 4)
        self.if2(0x33, r, tmp, fail)
        self.label(label)

    def normal_profile(self, fail, label, tmp=0, frames=1):
        self.stat('Lmod/add;', 'setZSLFrames', frames, kind=0)
        self.ifz(frames, label, 0x3d)
        self.c(tmp, 5)
        self.if2(0x36, frames, tmp, label)
        self.cs(tmp, 'x96_motion378_off.txt')
        self.stat(AC, 'flag154', tmp, tmp, kind=0)
        self.ifz(tmp, fail)
        self.label(label)


def frame():
    """X96V.vf receives the actual request/result, independent of the ISO and RAW paths."""
    mi = method(V, 'vf')
    assert ops(mi)[49][0] == 0x5159 and ops(mi)[51][0] == 0x5052
    # Extra locals. Restore all three parameters to the registers expected by 382.
    p.REGS[mi] = 16
    prologue = A()
    for i in range(3):
        prologue.mov(5+i, 13+i)
    a = A()
    # v5 this, v6 preview request, v7 result, v8:9 elapsed ms, v10:11 light,
    # v12 camera, v13 session, v14 AF state, v15 measured diopters.
    a.now(8)
    a.stat('Ljava/lang/System;', 'getProperties', 4)
    a.prop(4, 'X96CAM', 12, 0)
    a.cs(0, '3')
    a.call(OBJ, 'equals', 0, 0, 12, kind=0)
    a.ifz(0, 'rear', 0x39)
    a.eqstr(12, '5', 'forget')
    a.label('rear')
    a.prop(4, 'X96S', 13, 0)
    a.var(0, 'af383Session')
    a.if2(0x32, 0, 13, 'session_ok')
    a.clear(5, 0, True)
    a.store(13, 'af383Session')
    a.wide(0, 0)
    a.store(0, 'af383Sensor')
    a.label('session_ok')
    a.prop(4, 'X96MANUALNS', 1, 0)
    a.ifz(1, 'release', 0x39)
    a.var(0, 'af383Pause')
    a.bin(0x31, 0, 8, 0)
    a.ifz(0, 'release', 0x3a)
    a.idle(RQ, 6, 'CONTROL_AF_TRIGGER', 'release', 'af_idle')
    a.idle(RQ, 6, 'CONTROL_AE_PRECAPTURE_TRIGGER', 'release', 'ae_idle')
    a.getkey(RS, 7, 'SENSOR_TIMESTAMP', 1)
    a.unbox(1, LONG, 'release', dst=2)
    a.var(0, 'af383Sensor')
    a.bin(0x31, 0, 2, 0)
    a.ifz(0, 'end', 0x3d)
    a.store(2, 'af383Sensor')
    a.getkey(RS, 7, 'SENSOR_EXPOSURE_TIME', 1)
    a.unbox(1, LONG, 'release', dst=10)
    a.wide(2, 0)
    a.bin(0x31, 0, 10, 2)
    a.ifz(0, 'release', 0x3d)
    a.getkey(RS, 7, 'SENSOR_SENSITIVITY', 1)
    a.unbox(1, INT, 'release')
    a.ifz(1, 'release', 0x3d)
    a.e(0x1281)  # int-to-long v2:v3, v1
    a.bin(0x9d, 10, 10, 2)
    a.var(4, 'af383Held')
    a.ifz(4, 'unheld')
    a.var(0, 'af383Until')
    a.bin(0x31, 0, 8, 0)
    a.ifz(0, 'release', 0x3b)
    a.var(0, 'm')
    a.ifz(0, 'release', 0x39)
    a.go('scene')
    a.label('unheld')
    a.var(0, 'af383N')
    a.ifz(0, 'timed_run', 0x39)
    a.var(0, 'af383Shot')
    a.ifz(0, 'read')
    a.go('scene')
    a.label('timed_run')
    a.var(0, 'af383Last')
    a.bin(0x9c, 0, 8, 0)
    a.wide(2, GAP)
    a.bin(0x31, 0, 0, 2)
    a.ifz(0, 'restart', 0x3c)
    a.label('scene')
    # One stop relative to start, not relative to a drifting previous frame.
    a.var(0, 'af383Light')
    a.bin(0x9b, 2, 0, 0)
    a.bin(0x31, 2, 10, 2)
    a.ifz(2, 'release', 0x3c)
    a.bin(0x9b, 2, 10, 10)
    a.bin(0x31, 2, 0, 2)
    a.ifz(2, 'release', 0x3c)
    a.ifz(4, 'end', 0x39)  # never train on an AF-OFF request produced by us
    a.go('read')
    a.label('restart')
    a.clear(5, 0)
    a.label('read')
    a.getkey(RQ, 6, 'CONTROL_AF_MODE', 1)
    a.unbox(1, INT, 'forget')
    a.c(0, 1)
    a.if2(0x32, 1, 0, 'auto')
    a.continuous(1, 'forget', 'auto')
    a.getkey(RS, 7, 'CONTROL_AF_STATE', 1)
    a.unbox(1, INT, 'forget', dst=14)
    a.c(0, 2)
    a.if2(0x32, 14, 0, 'focused')
    a.c(0, 4)
    a.if2(0x33, 14, 0, 'forget')
    a.label('focused')
    a.getkey(RS, 7, 'LENS_FOCUS_DISTANCE', 1)
    a.unbox(1, FLOAT, 'forget', dst=15)
    a.valid(15, 'forget')
    a.getkey(RS, 7, 'LENS_STATE', 1)
    a.unbox(1, INT, 'forget')
    a.ifz(1, 'stationary')
    a.c(0, 1)
    a.if2(0x33, 1, 0, 'forget')
    # A moving lens that still claims PASSIVE_FOCUSED must never supply a new lock.
    # Resist only an actual excursion, never hold every subject that sits still.
    a.var(0, 'af383N')
    a.ifz(0, 'end')
    a.c(0, 2)
    a.if2(0x33, 14, 0, 'break_run')
    a.var(0, 'af383Shot')
    a.ifz(0, 'break_run')
    a.eqstr(12, '3', 'break_run')
    a.var(0, 'af383Since')
    a.var(2, 'af383Last')
    a.bin(0x9c, 0, 2, 0)
    a.wide(2, DWELL)
    a.bin(0x31, 0, 0, 2)
    a.ifz(0, 'break_run', 0x3a)
    # Wait for a measurable jump (squared distance >= 0.3^2 diopters).
    a.var(1, 'af383Anchor')
    a.bin(0xa7, 1, 15, 1)
    a.bin(0xa8, 1, 1, 1)
    a.cf(0, .09)
    a.bin(0x2d, 0, 1, 0)
    a.ifz(0, 'end', 0x3a)
    a.skip_if_off(HOLD_OFF, 'break_run')
    a.var(0, 'm')
    a.ifz(0, 'break_run', 0x39)
    a.var(0, 'exp152')
    a.ifz(0, 'break_run')
    a.getkey(RQ, 6, 'CONTROL_AF_MODE', 1)
    a.unbox(1, INT, 'break_run')
    a.continuous(1, 'break_run', 'idle_caf')
    a.getkey(RQ, 6, 'CONTROL_AF_REGIONS', 1)
    a.stat(V, 'ee', 0, 1, kind=0)
    a.ifz(0, 'break_run')
    a.normal_profile('break_run', 'normal')
    for name in ('rl', 'rw', 'ro', 'rc'):
        a.var(0, name)
        a.ifz(0, 'break_run')
    a.var(4, 'af383Shot')
    a.ifz(4, 'break_run')
    a.c(0, 0)
    a.bin(0x46, 4, 4, 0)
    a.cast(4, TYPE(FLOAT))
    a.wide(0, HOLD_MS)
    a.bin(0x9b, 0, 8, 0)
    a.store(0, 'af383Until')
    a.store(4, 'af383Held')
    a.call(V, 'ri', None, 5)
    a.go('end')
    a.label('break_run')
    # A closely spaced false-focus sequence can retain the last good sample for the
    # burst, but it must not count as uninterrupted stationary time for a later hold.
    a.c(0, 0)
    a.store(0, 'af383N')
    a.go('end')
    a.label('stationary')
    a.var(3, 'af383N')
    a.ifz(3, 'new_run')
    a.var(1, 'af383Anchor')
    a.bin(0xa7, 1, 15, 1)
    a.bin(0xa8, 1, 1, 1)
    a.cf(0, .01)
    a.bin(0x2e, 0, 1, 0)
    a.ifz(0, 'count', 0x3d)
    a.label('new_run')
    a.clear(5, 3)
    a.store(8, 'af383Since')
    a.store(10, 'af383Light')
    a.store(15, 'af383Anchor')
    a.label('count')
    a.store(8, 'af383Last')
    a.e(0x03d8, 0x0103)
    a.store(3, 'af383N')
    a.c(0, 4)
    a.if2(0x32, 14, 0, 'publish')  # explicit FOCUSED_LOCKED wins once stationary
    a.c(0, 3)
    a.if2(0x34, 3, 0, 'end')
    a.label('publish')
    a.c(0, 4)
    a.e(0x0423, TYPE(ARR))  # new-array v4, v0, Object[]
    a.stat(FLOAT, 'valueOf', 1, 15)
    a.stat(LONG, 'valueOf', 2, 8, 9, sig='(J)' + LONG)
    for i, val in enumerate((1, 2, 12, 13)):
        a.c(0, i)
        a.bin(0x4d, val, 4, 0)
    a.store(4, 'af383Shot')
    a.go('end')
    a.label('release')
    a.var(4, 'af383Held')
    a.clear(5, 0, True)
    a.ifz(4, 'end')
    a.log(RELEASE)
    a.call(V, 'ri', None, 5)
    a.go('end')
    a.label('forget')
    a.clear(5, 0, True)
    a.label('end')
    p.IN[mi] = {0: prologue, 51: a}



def burst():
    mi = method(AC, 'fire150')
    old = ops(mi)
    for pc, s in ((1576, 'X96FD'), (1589, ORIG), (1677, 'X96ID'), (1703, 'x96_tele_aflock208_off.txt'),
                  (1711, 'X96FD'), (1778, 'x96_main_aflock212_on.txt'), (1786, 'X96FD')):
        assert old[pc][1] == d.strings.index(s)
    assert old[1675] == [0x39, 1901 - 1675]
    assert old[1901][1] == method('Landroid/media/ImageReader;', 'getSurface')
    # 1576 only logs. Replace its misleading prediction with the measured value.
    p.remap[d.strings.index(ORIG)] = p.SI[LATEST]
    a = A()
    a.skip_if_off(STABLE_OFF, 'original')
    a.prop(9, 'X96ID', 4, 0)
    a.call(C2 + 'CameraDevice;', 'getId', 3, 14)
    a.call(OBJ, 'equals', 0, 3, 4, kind=0)
    a.ifz(0, 1901)
    a.cs(0, '3')
    a.call(OBJ, 'equals', 0, 0, 3, kind=0)
    a.ifz(0, 'tele')
    a.normal_profile(1849, 'eligible')
    a.go('choose')
    a.label('tele')
    a.eqstr(3, '5', 1901)
    a.skip_if_off('x96_tele_aflock208_off.txt', 1774)
    a.label('choose')
    a.idle(BU, 12, 'CONTROL_AF_TRIGGER', 1901, 'shutter_idle')
    a.getkey(BU, 12, 'CONTROL_AF_MODE', 1)
    a.unbox(1, INT, 1901)
    a.continuous(1, 1901, 'still_caf')
    a.stat(V, 'g', 0)
    a.var(4, 'af383Shot', 0)
    a.ifz(4, 'keep')
    a.c(0, 3)
    a.bin(0x46, 1, 4, 0)
    a.if2(0x33, 1, 10, 'keep')
    a.c(0, 2)
    a.bin(0x46, 1, 4, 0)
    a.call(OBJ, 'equals', 0, 3, 1, kind=0)
    a.ifz(0, 'keep')
    a.c(0, 1)
    a.bin(0x46, 1, 4, 0)
    a.unbox(1, LONG, 'keep', dst=6)
    a.now(0)
    a.bin(0x9c, 6, 0, 6)
    a.wide(0, 0)
    a.bin(0x31, 0, 6, 0)
    a.ifz(0, 'keep', 0x3a)
    a.wide(0, MAX_AGE)
    a.bin(0x31, 0, 6, 0)
    a.ifz(0, 'keep', 0x3b)
    a.c(0, 0)
    a.bin(0x46, 2, 4, 0)
    a.unbox(2, FLOAT, 'keep', dst=1)
    a.valid(1, 'keep')
    # Set distance first. Never set mode OFF when no valid distance is available.
    a.setkey(12, 'LENS_FOCUS_DISTANCE', 2)
    a.c(0, 0)
    a.stat(INT, 'valueOf', 1, 0, sig='(I)' + INT)
    a.setkey(12, 'CONTROL_AF_MODE', 1)
    a.prop(9, 'X96FD', 4, 0)
    a.msg(3, 0, LOCK, (OBJ, 2), LAST, (OBJ, 4), AGE, ('J', 6))
    a.go(1901)
    a.label('keep')
    a.log(KEEP)
    a.eqstr(3, '3', 1774)
    a.go(1849)
    a.label('original')
    p.IN[mi] = {1677: a}


def lifecycle():
    r = A()
    r.clear(5, 0, True)
    r.store(0, 'af383Session')
    r.wide(1, 0)
    r.store(1, 'af383Pause')
    r.store(1, 'af383Sensor')
    p.IN[method(V, 'rz')] = {1: r}
    # pv has already filtered capture intent to preview/ZSL. Both START and CANCEL
    # must drop the old sample before prepared requests are passed to stock tap AF.
    mi = method(V, 'pv')
    old = ops(mi)
    assert old[1405] == [0x838, 1434 - 1405] and old[1452] == [0x4112]
    a = A()
    a.var(0, 'af383Held', 13)
    a.ifz(0, 'clear')
    a.log(TAP)
    a.label('clear')
    # A trigger can be a one-shot. Mark the hold expired, but remember we
    # owe a restore until the next frame or a replacement repeating request.
    a.clear(13, 0)
    a.wide(2, 0)
    a.store(2, 'af383Until', 13)
    a.now(2)
    a.wide(4, 300)
    a.bin(0x9b, 2, 2, 4)
    a.store(2, 'af383Pause', 13)
    p.IN[mi] = {1407: a}
    # Building a request doesn't imply submission. hc() confirms the replacement.
    f = A()
    f.getkey(BU, 6, 'CONTROL_AF_MODE', 1)
    f.unbox(1, INT, 'reset')
    f.ifz(1, 'ready', 0x39)
    f.label('reset')
    f.clear(13, 0)
    f.wide(2, 0)
    f.store(2, 'af383Until', 13)
    f.label('ready')
    p.IN[mi][1452] = f
    h = A()
    h.var(3, 'af383Issued', 9)
    h.ifz(3, 'done')
    h.if2(0x32, 3, 0, 'done')
    h.clear(9, 3, True)
    h.label('done')
    p.IN[method(V, 'hc')] = {24: h}


def resend():
    # Build one immutable request in ri(), restoring the retained builder before
    # submission. rs()/ov() and the 136 dark-mode/AE behavior remain unchanged.
    mi = method(V, 'ri')
    old = ops(mi)
    assert old[28][1] == method('Lpic;', 'p') and old[31] == [0x60c]
    p.REGS[mi] = 16
    pro = A()
    pro.mov(9, 15)
    for reg in (12, 13, 14):
        pro.c(reg, 0)
    a = A()
    a.var(10, 'af383Held', 9)
    a.ifz(10, 'stock')
    a.var(6, 'm', 9)
    a.ifz(6, 'cancel', 0x39)
    a.cast(5, TYPE(BU))
    a.getkey(BU, 5, 'CONTROL_AF_MODE', 7, 6)
    a.unbox(7, INT, 'cancel', tmp=6, dst=8)
    a.continuous(8, 'cancel', 'caf', tmp=6)
    for key in ('CONTROL_AF_TRIGGER', 'CONTROL_AE_PRECAPTURE_TRIGGER'):
        a.getkey(BU, 5, key, 8, 6)
        a.ifz(8, key)
        a.unbox(8, INT, 'cancel', tmp=6)
        a.ifz(8, 'cancel', 0x39)
        a.label(key)
    a.getkey(BU, 5, 'CONTROL_AF_REGIONS', 8, 6)
    a.stat(V, 'ee', 8, 8, kind=0)
    a.ifz(8, 'cancel')
    a.getkey(BU, 5, 'LENS_FOCUS_DISTANCE', 8, 6)
    a.c(6, 0)
    a.stat(INT, 'valueOf', 11, 6, sig='(I)' + INT)
    a.mov(13, 7)
    a.mov(14, 8)
    a.mov(12, 5)
    a.setkey(5, 'LENS_FOCUS_DISTANCE', 10, 6)
    a.setkey(5, 'CONTROL_AF_MODE', 11, 6)
    a.call('Lpic;', 'p', 6, 0)
    a.setkey(5, 'CONTROL_AF_MODE', 7, 11)
    a.setkey(5, 'LENS_FOCUS_DISTANCE', 8, 11)
    a.c(12, 0)
    a.store(6, 'af383Issued', 9)
    a.msg(11, 8, HOLD, (OBJ, 10))
    a.go(32)
    a.label('cancel')
    a.c(6, 0)
    a.store(6, 'af383Held', 9)
    a.label('stock')
    # If building the immutable request failed, restore both original keys
    # before the existing catch block logs the error. v0 holds its exception.
    err = A()
    err.ifz(12, 'done')
    err.cast(12, TYPE(BU))
    err.setkey(12, 'CONTROL_AF_MODE', 13, 1)
    err.setkey(12, 'LENS_FOCUS_DISTANCE', 14, 1)
    err.label('done')
    err.clear(15, 1, True)
    p.IN[mi] = {0: pro, 28: a, 81: err}



def antibanding():
    # Existing camera-characteristics reads. Remember positive support for ID 3.
    # A missing capability leaves AUTO intact. No extra camera opens or sensor clients.
    for mi, pc, camera, chars in ((method(AC, 'sz'), 44, 13, 5),
                                   (method(AC, 'startGyro205'), 58, 10, 1)):
        a = A()
        a.eqstr(camera, '3', 'done', tmp=2)
        a.getkey(CH, chars, CAP, 3, 2)
        a.iof(2, 3, TYPE('[I'))
        a.ifz(2, 'done')
        a.cast(3, TYPE('[I'))
        a.e(0x3421)  # array-length v4, v3
        a.label('loop')
        a.ifz(4, 'done')
        a.e(0x04d8, 0xff04)
        a.bin(0x44, 2, 3, 4)
        a.c(6, 1)
        a.if2(0x33, 2, 6, 'loop')
        a.stat('Ljava/lang/System;', 'getProperties', 2)
        a.cs(3, BAND_OK)
        a.call('Ljava/util/Map;', 'put', None, 2, 3, camera, op=0x72)
        a.label('done')
        p.IN[mi] = {pc: a}
    # Only idle auto-exposed main preview/ZSL requests, original mode AUTO.
    a = p.IN[method(V, 'pv')][1452]
    a.skip_if_off(FLICKER_OFF, 'ab_end')
    a.stat('Ljava/lang/System;', 'getProperties', 4)
    for key in ('X96CAM', BAND_OK):
        a.prop(4, key, 1, 0)
        a.eqstr(1, '3', 'ab_end')
    a.prop(4, 'X96MANUALNS', 1, 0)
    a.ifz(1, 'ab_end', 0x39)
    a.getkey(BU, 6, 'CONTROL_AE_MODE', 1)
    a.unbox(1, INT, 'ab_end')
    a.ifz(1, 'ab_end', 0x3d)
    a.getkey(BU, 6, AB, 1)
    a.unbox(1, INT, 'ab_end')
    a.c(0, 3)
    a.if2(0x33, 0, 1, 'ab_end')
    a.c(0, 1)
    a.stat(INT, 'valueOf', 1, 0, sig='(I)' + INT)
    a.setkey(6, AB, 1)
    a.log(BAND)
    a.label('ab_end')
    # Record actual submitted and returned modes. The builder hook alone is inconclusive.
    a = A()
    for cls, reg, name in ((RQ, 4, LOG_REQ), (RS, 5, LOG_RES)):
        a.cs(1, name)
        a.call(SB, 'append', None, 0, 1, sig='(' + STR + ')' + SB)
        a.getkey(cls, reg, AB, 2, 1)
        a.call(SB, 'append', None, 0, 2, sig='(' + OBJ + ')' + SB)
    p.IN[method(V, 'trace152')] = {185: a}


def assemble():
    marker = prepare()
    frame()
    burst()
    lifecycle()
    resend()
    antibanding()
    # Initialize rollback registers before the protected part of ri(). All four
    # prologue instructions are non-throwing moves/constants. The handler must
    # never see an uninitialized register, even on the very first field read.
    relocate = p.relcode
    ri = method(V, 'ri')

    def relocate_with_init(mi, co):
        code = bytearray(relocate(mi, co))
        if mi == ri:
            prefix = p.IN[ri][0].w
            assert all((w & 255) in (0x07, 0x12) for w in prefix)
            assert struct.unpack_from('<H', code, 6)[0] == 1
            n = struct.unpack_from('<I', code, 12)[0]
            off = 16 + 4 * ((n + 1) // 2)
            start, count = struct.unpack_from('<IH', code, off)
            assert start == 0 and count > len(prefix)
            struct.pack_into('<IH', code, off, len(prefix), count - len(prefix))
        return code

    p.relcode = relocate_with_init
    try:
        data = bytes(p.build())
    finally:
        p.relcode = relocate
    return data, set(p.IN), marker



"""Autofocus patch for the exact X96_383 classes5.dex. No new method/type IDs."""
import struct

from af383 import (A, AC, ARR, BU, C2, CLOCK, FLOAT, INT, LONG, OBJ, STR, TYPE, V,
                   field, method, ops, d, p, LOCK, KEEP, LATEST)

DARK_OFF = 'x96_darkfix384_off.txt'
TAP_OFF = 'x96_tap384_off.txt'
MEDIAN_OFF = 'x96_median384_off.txt'
FLOOR = .01  # D. Covers the reported main 0.0006710193 and tele 0.0057 far stops.
RECT = 'Landroid/graphics/Rect;'
METER = C2 + 'params/MeteringRectangle;'
CLS = 'Ljava/lang/Class;'
REFLECT = 'Ljava/lang/reflect/Method;'
DARK = 'X96_384 DARK keeping continuous AF and metering, 10s hold bypassed'
CANCEL = 'X96_384 TAP cancel, released dark state'
REGION = 'X96_384 TAP centered AF box, weight=1000, AE unchanged'
FAR = 'X96_384 FAR no forced lock d='
RENAME = {s: s.replace('X96_383', 'X96_384') for s in (LOCK, KEEP, LATEST)}
ADD = {'af384Prev': 'F', 'af384Older': 'F', 'af384Far': 'I'}


def prepare():
    old = [(c, t, d.strings[n]) for c, t, n in
           (struct.unpack_from('<HHI', d.b, d.u4(84) + i*8) for i in range(d.u4(80)))]
    (marker,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
                 if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert marker.endswith('main preview 50Hz; NO WARMUP') and 'X96_383' in marker
    new = marker.replace('; NO WARMUP',
                         '; X96_384 main continuous dark AF, tighter taps, far guard, median focus; NO WARMUP')
    extra = [new, DARK_OFF, TAP_OFF, MEDIAN_OFF, DARK, CANCEL, REGION, FAR, 'getRect',
             *RENAME.values(), *ADD]
    p.strings = sorted(set(d.strings + extra))
    p.SI = {s: i for i, s in enumerate(p.strings)}
    p.remap = [p.SI[new if s == marker else RENAME.get(s, s)] for s in d.strings]
    p.FIELDS = sorted(old + [(TYPE(V), TYPE(t), n) for n, t in ADD.items()],
                      key=lambda x: (x[0], x[2], x[1]))
    p.FREMAP = [p.FIELDS.index(x) for x in old]
    p.NEW_BY_CLASS = {TYPE(V): [(field(V, n), 0x41) for n in ADD]}
    p.IN, p.REPL, p.REGS, p.OUTS = {}, {}, {}, {}
    return marker, new


def main_only(a, miss, tmp=0, props=13, cam=14):
    a.stat('Ljava/lang/System;', 'getProperties', props)
    a.prop(props, 'X96CAM', cam, tmp)
    a.eqstr(cam, '3', miss, tmp)


def dark():
    mi = method(V, 'sm')
    op = ops(mi)
    assert op[386][0] == 0x1217 and op[484] == [0x2a12] and op[539][1] == p.FREMAP.index(field(V, 'm'))
    # At 386 m==0. Do not retake the viewfinder during an AUTO tap / manual focus.
    # v1..12 contain live values used by the stock state machine and its logger.
    a = A()
    a.skip_if_off(DARK_OFF, 'stock')
    main_only(a, 'stock')
    a.continuous(7, 456, 'stock')
    # At 484 m==1 and the old machine is about to switch to m==2. Keep m==1,
    # including the original central AF/AE metering and dark exit threshold.
    # Do not lock AE, request AF AUTO or arm the 10 s timer.
    b = A()
    b.skip_if_off(DARK_OFF, 'stock')
    main_only(b, 'stock')
    b.var(14, 'st', 15)
    b.c(13, 8)
    b.if2(0x33, 14, 13, 539)
    b.log(DARK)
    b.go(539)
    b.label('stock')
    p.IN[mi] = {386:a, 484:b}
    # 383 already clears its snapshot and pauses on either trigger. START also
    # resets the dark state. Apply that reset to CANCEL on ID 3, before the
    # following continuous requests are built. Leave trigger values untouched.
    mi = method(V, 'pv')
    assert ops(mi)[1435] == [0x1112] and ops(mi)[1436][0] == 0x1833
    c = A()
    c.c(1, 2)
    c.if2(0x33, 8, 1, 'stock')
    c.skip_if_off(DARK_OFF, 'stock')
    main_only(c, 'stock', props=2, cam=1)
    c.c(1, 0)
    for n in ('m', 'st', 'ae'):
        c.store(1, n, 13)
    c.stat('Ljava/lang/System;', 'currentTimeMillis', 2, kind=1)
    c.store(2, 'tt', 13)
    c.log(CANCEL)
    c.label('stock')
    p.IN[mi] = {1435:c}


def tap():
    """Tighten one positive AUTO focus rectangle without changing the AE region.

    req152 has its own catch handler. The only builder write is at the very end.
    The original caller still runs its trigger cleanup and preview hooks if a
    platform rejects the region or does not implement the public getRect API.
    """
    mi = method(V, 'req152')
    assert ops(mi)[0][0] == 0x22
    p.REGS[mi] = 16
    p.OUTS[mi] = 5
    a = A()
    a.mov(4, 14)
    a.mov(5, 15)
    a.getkey(BU, 4, 'CONTROL_CAPTURE_INTENT', 1)
    a.unbox(1, INT, 'done')
    a.c(0, 1)
    a.if2(0x32, 1, 0, 'preview')
    a.c(0, 5)
    a.if2(0x33, 1, 0, 'done')
    a.label('preview')
    a.getkey(BU, 4, 'CONTROL_AF_MODE', 1)
    a.unbox(1, INT, 'done')
    a.c(0, 1)
    a.if2(0x33, 1, 0, 'done')
    a.skip_if_off(TAP_OFF, 'done')
    main_only(a, 'done', props=2, cam=1)
    a.prop(2, 'X96MANUALNS', 1, 0)
    a.ifz(1, 'done', 0x39)
    a.idle(BU, 4, 'CONTROL_AE_PRECAPTURE_TRIGGER', 'done', 'idle_ae')
    a.getkey(BU, 4, 'CONTROL_AF_TRIGGER', 1)
    a.ifz(1, 'region')
    a.unbox(1, INT, 'done')
    a.ifz(1, 'region')
    a.c(0, 1)
    a.if2(0x33, 1, 0, 'done')
    a.label('region')
    a.getkey(BU, 4, 'CONTROL_AF_REGIONS', 1)
    a.iof(0, 1, TYPE('['+METER))
    a.ifz(0, 'done')
    a.cast(1, TYPE('['+METER))
    a.e(0x1221)  # array-length v2, v1
    a.c(0, 1)
    a.if2(0x33, 2, 0, 'done')
    a.c(0, 0)
    a.bin(0x46, 3, 1, 0)
    a.ifz(3, 'done')
    a.cast(3, TYPE(METER))
    a.call(METER, 'getMeteringWeight', 1, 3, kind=0)
    a.ifz(1, 'done', 0x3d)
    a.c(0, 1000)
    a.if2(0x35, 1, 0, 'done')  # includes a builder that was adjusted before
    # The parent has no getRect method ID. Use its existing reflection calls
    # for the public MeteringRectangle.getRect() method.
    a.e(0x021c, TYPE(METER))
    a.cs(1, 'getRect')
    a.c(0, 0)
    a.e(0x0623, TYPE('['+CLS))
    a.call(CLS, 'getMethod', 2, 2, 1, 6)
    a.e(0x0623, TYPE(ARR))
    a.call(REFLECT, 'invoke', 6, 2, 3, 6)
    a.iof(0, 6, TYPE(RECT))
    a.ifz(0, 'done')
    a.cast(6, TYPE(RECT))
    # Inset by one quarter on every edge, keeping the exact center. Skip
    # already-small rectangles. v9:12 become left,top,right,bottom.
    for origin, dimension, low, high in [('left','width',9,11), ('top','height',10,12)]:
        a.e(0x6052 | low << 8, field(RECT, origin))
        a.call(RECT, dimension, high, 6, kind=0)
        a.c(0, 96)
        a.if2(0x34, high, 0, 'done')
        a.e(0x0ddb, 0x0400 | high)  # div-int/lit8 v13, vHigh, 4
        a.bin(0x90, high, low, high)
        a.bin(0x91, high, high, 13)
        a.bin(0x90, low, low, 13)
    a.e(0x0822, TYPE(RECT))
    a.e(0x0576, method(RECT, '<init>', '(IIII)V'), 8)  # invoke-direct/range
    a.e(0x0722, TYPE(METER))
    a.c(0, 1000)
    a.call(METER, '<init>', None, 7, 8, 0, op=0x70)
    a.c(0, 1)
    a.e(0x0123, TYPE('['+METER))
    a.c(0, 0)
    a.bin(0x4d, 7, 1, 0)
    a.setkey(4, 'CONTROL_AF_REGIONS', 1)
    a.log(REGION)
    a.label('done')
    p.IN[mi] = {0:a}


def median():
    mi = method(V, 'vf')
    op = ops(mi)
    assert op[364][1] == p.FREMAP.index(field(C2+'CaptureResult;', 'LENS_STATE'))
    assert op[385][1] == p.FREMAP.index(field(V, 'af383N'))
    assert op[573] == [0x4012] and op[579] == [0x4012]
    a = A()
    a.cf(0, FLOOR)
    a.bin(0x2d, 0, 15, 0)
    a.ifz(0, 'ok', 0x3c)
    # Discard any previous near subject rather than treating the far stop as a
    # usable manual focus value. Rate-limit logging to one line per transition.
    a.var(0, 'af384Far')
    a.ifz(0, 629, 0x39)
    a.c(0, 1)
    a.store(0, 'af384Far')
    a.msg(3, 0, FAR, ('F', 15))
    a.go(629)
    a.label('ok')
    a.c(0, 0)
    a.store(0, 'af384Far')

    # Repeated tele callbacks often alternate lens moving / stationary with
    # essentially the same diopters. Ignore a small moving reading. It cannot
    # extend last-sample age, supply a distance, or count towards preview dwell.
    b = A()
    b.skip_if_off(MEDIAN_OFF, 'old')
    b.c(0, 2)
    b.if2(0x33, 14, 0, 'old')
    b.var(0, 'af383N')
    b.ifz(0, 'old')
    b.var(1, 'af383Anchor')
    b.bin(0xa7, 1, 15, 1)
    b.bin(0xa8, 1, 1, 1)
    b.cf(0, .01)
    b.bin(0x2e, 0, 1, 0)
    b.ifz(0, 'old', 0x3c)
    b.store(8, 'af383Since')
    b.go(638)
    b.label('old')

    # 383 has already checked elapsed time, sensor timestamp, scene, camera,
    # focus state, stationary lens and 0.10 D agreement with the run anchor.
    # v3 is the post-increment count. After any reset the first two samples
    # overwrite both old slots before either can take part in a median.
    c = A()
    c.skip_if_off(MEDIAN_OFF, 'publish')
    c.var(1, 'af384Prev')
    c.var(2, 'af384Older')
    c.store(1, 'af384Older')
    c.store(15, 'af384Prev')
    c.c(0, 4)
    c.if2(0x32, 14, 0, 'publish')  # honor a stationary explicit tap above the floor
    c.c(0, 3)
    c.if2(0x34, 3, 0, 'publish')
    # Sort three floats in registers. The center element is the distance that
    # 383 packages in the volatile per-session snapshot. Keep live telemetry raw.
    for j, (x,y) in enumerate(((1,2), (2,15), (1,2))):
        next_label = 'sorted'+str(j)
        c.bin(0x2d, 0, x, y)
        c.ifz(0, next_label, 0x3d)
        for dst,src in ((4,x), (x,y), (y,4)):
            c.e(0x01 | dst << 8 | src << 12)
        c.label(next_label)
    c.e(0x2f01)  # move v15, v2
    c.label('publish')
    p.IN[mi] = {364:a, 385:b, 573:c}
    reset = A()
    reset.store(0, 'af384Far')
    p.IN[method(V, 'rz')] = {18:reset}


def shutter():
    # Also protect the final AF-OFF writes, including the 382 paths which the
    # 383 stable-lock opt-out can still reach. Manual focus never enters here.
    mi = method(AC, 'fire150')
    old = ops(mi)
    p.IN[mi] = {}
    for pc, val, tmp, fallback in [(1864, 1, 0, 1923), (1993, 0, 1, 2035), (2068, 0, 1, 2110)]:
        assert old[pc][1] == p.FREMAP.index(field(C2+'CaptureRequest;',
                                                 'LENS_FOCUS_DISTANCE' if pc == 1864 else 'CONTROL_AF_MODE'))
        a = A()
        a.cf(tmp, FLOOR)
        a.bin(0x2d, tmp, val, tmp)
        a.ifz(tmp, fallback, 0x3d)
        if pc != 1864:
            a.c(tmp, 0x7f800000)
            a.bin(0x2e, tmp, val, tmp)
            a.ifz(tmp, fallback, 0x3b)
        p.IN[mi][pc] = a


def assemble():
    marker = prepare()
    dark()
    tap()
    median()
    shutter()
    return bytes(p.build()), set(p.IN), marker

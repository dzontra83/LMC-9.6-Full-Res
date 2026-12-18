"""X96_415 = 414 + vivo per-still ids requestId/frameFlag/globalCaptureId (off: x96_ids415_off.txt). 414 = 413 + RawR Q35 vivo keys (off: x96_rawrkeys414_off.txt). 413 = 412 + YUV companion stream (RawR-style; off: x96_yuv413_off.txt). 412: Was opt-in in 411: skip the 329 first-frame wait on a proven warm same session.

410 behaviour (verified in bytecode): on ID3, flag154('x96_gfirst358_on.txt') is
hard-wired false (406), so set_progress.put('burst') returns null, fire150 falls
to 3354 (v3=1; remove X96G329) and the 329 same-session sentinel can never match:
every ID3 shot waits for its first frame (~0.55-0.6 s).

412: active unless /sdcard/Download/x96_warm411_off.txt exists (then = 410):
  result150   : after the 329 first frame arrived and the rest of the burst was
                submitted, store X96W411 = that session.
  fire150 3354: if marker AND X96W411 is the same session object -> log and take
                the existing 329 bypass (goto 3514). Otherwise original 3354.
  onCaptureFailed / onCaptureBufferLost / onCaptureSequenceAborted and the 366
  stall soft-reset / restart paths: remove X96W411 (next shot is protected).
Cold start, lens change and reopen create a new session object -> never match.
No new fields, no new types; state is one System.properties key.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A as Old, method, TYPE

MAP = 'Ljava/util/Map;'; SYS = 'Ljava/lang/System;'; AC = 'Lacquire;'
MARK = 'x96_warm411_off.txt'
KEY = 'X96W411'
SKIP_LOG = 'X96_411 warm same-session: 329 first-frame wait skipped'
NEWM = 145   # inserted (unused, return-void) helper ztemp411 shifts methods >=145


class A(Old):
    def inv(self, op, m, *rs):
        super().inv(op, m + (m >= NEWM), *rs)


def fire_insert():
    """Before fire150 3354. Temps v3/v4 (both overwritten by the original 3354/3355);
    v9 = System.getProperties(), v10 = capture session."""
    a = A()
    a.cs(3, MARK)
    a.stat(AC, 'flag154', 3, 3, kind=0)
    a.ifz(3, 'cold', 0x39)                         # off-marker present -> exact 410 path
    a.prop(9, KEY, 3, 4)                           # v3 = props.get(X96W411)
    a.if2(0x33, 3, 10, 'cold')                     # if-ne: not this session -> 410 path
    a.log(SKIP_LOG, 3)
    a.go(3514)                                     # existing 329 same-session bypass target
    a.label('cold')
    return a


def mark_insert():
    """result150 before 38 (inside the 'rest of burst submitted' block).
    v0 = props, v1 free (overwritten at 38), v7 = session."""
    a = A()
    a.cs(1, KEY)
    a.call(MAP, 'put', None, 0, 1, 7, op=0x72)
    return a


def clear_insert(props, tmp, load=False):
    a = A()
    if load:
        a.stat(SYS, 'getProperties', props)
    a.cs(tmp, KEY)
    a.call(MAP, 'remove', None, props, tmp, op=0x72)
    return a



YUVOFF = 'x96_yuv413_off.txt'
YKEY = 'X96Y413'
YLOG = ' +YUV 320x240 (413)'
IR = 'Landroid/media/ImageReader;'
OC = 'Landroid/hardware/camera2/params/OutputConfiguration;'


def yuv_insert():
    """apply (method 147) before old 6052, right after the RAW16 8192x6144 OutputConfiguration
    was added to the output list v10. Adds an idle 320x240 YUV_420_888 output (configured, never
    targeted), as RawR does for vivo full-size stills. v1-v9 are free here; v10 = output list,
    v11 = session log StringBuilder. Exceptions fall into apply's existing handler."""
    a = A()
    a.cs(1, YUVOFF)
    a.stat(AC, 'flag154', 1, 1, kind=0)
    a.ifz(1, 'yskip', 0x39)                        # off-marker present -> 412 behaviour
    a.c(1, 320); a.c(2, 240); a.c(3, 35); a.c(4, 2)
    a.e(0x16 | 5 << 8, 3)                          # const-wide/16 v5, 3 (USAGE_CPU_READ_OFTEN)
    m = method(IR, 'newInstance', '(IIIIJ)' + IR)
    a.e(0x0677, m + (m >= NEWM), 1)                # invoke-static/range {v1..v6}
    a.mr(7, 2)
    a.call(IR, 'getSurface', 8, 7)
    a.e(0x22 | 9 << 8, TYPE(OC))                   # new-instance v9, OutputConfiguration
    a.call(OC, '<init>', None, 9, 8, op=0x70, sig='(Landroid/view/Surface;)V')
    a.call('Ljava/util/ArrayList;', 'add', 1, 10, 9, kind=0, sig='(Ljava/lang/Object;)Z')
    a.stat(SYS, 'getProperties', 9)
    a.cs(1, YKEY)
    a.call(MAP, 'put', None, 9, 1, 7, op=0x72)
    a.cs(2, YLOG)
    a.call('Ljava/lang/StringBuilder;', 'append', None, 11, 2, sig='(Ljava/lang/String;)Ljava/lang/StringBuilder;')
    a.label('yskip')
    return a


RKOFF = 'x96_rawrkeys414_off.txt'
RKPROP = 'X96RK414'
RKLOG = 'X96_414 RawR keys: session+viewfinder ai_highresolution 1, is_ProRaw_on 2, is_pro_mode 1, scenery.subfunction 5'
KEYT = 'Landroid/hardware/camera2/CaptureRequest$Key;'
INT = 'Ljava/lang/Integer;'
RAWR_SESSION = [('vivo.control.ai_highresolution', 1), ('vivo.control.is_ProRaw_on', 2),
                ('vivo.control.is_pro_mode', 1), ('vivo.control.scenery.subfunction', 5)]


def rawr_session_insert():
    """apply (147) before old 5353, i.e. right after 'check-cast v14, Lpic' on the session/viewfinder
    key path. v0 = camera id string, v14 = Lpic request wrapper; v1-v4 are temps here.
    Main (3) and tele (5): set exactly RawR's four session+request keys and jump to old 5641,
    skipping ultra_highresolution, echo.mode, scenery/uiSwitch_state handling. X96RK414 tells
    fire150 to drop its non-RawR still keys."""
    a = A()
    a.stat(SYS, 'getProperties', 2)
    a.cs(3, RKPROP)
    a.call(MAP, 'remove', None, 2, 3, op=0x72)
    a.cs(1, RKOFF)
    a.stat(AC, 'flag154', 1, 1, kind=0)
    a.ifz(1, 'orig', 0x39)
    a.cs(1, '3')
    a.call('Ljava/lang/Object;', 'equals', 1, 1, 0, kind=0)
    a.ifz(1, 'yes', 0x39)
    a.cs(1, '5')
    a.call('Ljava/lang/Object;', 'equals', 1, 1, 0, kind=0)
    a.ifz(1, 'orig')
    a.label('yes')
    a.call(MAP, 'put', None, 2, 3, 3, op=0x72)
    for name, val in RAWR_SESSION:
        a.e(0x22 | 2 << 8, TYPE(KEYT))
        a.cs(3, name)
        a.e(0x1c | 4 << 8, TYPE(INT))
        a.call(KEYT, '<init>', None, 2, 3, 4, op=0x70, sig='(Ljava/lang/String;Ljava/lang/Class;)V')
        a.c(3, val)
        a.stat(INT, 'valueOf', 3, 3, sig='(I)' + INT)
        a.call('Lpic;', 'q', None, 14, 2, 3)
    a.log(RKLOG, 1)
    a.go(5641)
    a.label('orig')
    return a


def still_skip(target):
    """fire150 before one non-RawR still key block: if X96RK414 is set, jump past it.
    v9 = System properties; v2/v3 are rewritten by the skipped block anyway."""
    a = A()
    a.prop(9, RKPROP, 2, 3)
    a.ifz(2, 'keep')
    a.go(target)
    a.label('keep')
    return a


IDOFF = 'x96_ids415_off.txt'
IDLOG = 'X96_415 still ids: requestId = frameFlag = stamp ms, globalCaptureId = stamp + 5'
LONG = 'Ljava/lang/Long;'
BLD = 'Landroid/hardware/camera2/CaptureRequest$Builder;'
IDS = [('vivo.control.requestId', 0), ('vivo.control.frameFlag', 0), ('vivo.control.globalCaptureId', 5)]


def ids_insert():
    """fire150 before old 478, right after v12 = createCaptureRequest(STILL). Adds vivo's per-still
    int64 ids exactly like vivo's camera / RawR (VendorGatePreset.h). v2-v7 are dead here
    (checked: written before any read on every path from 478); v12 = builder."""
    a = A()
    a.cs(2, IDOFF)
    a.stat(AC, 'flag154', 2, 2, kind=0)
    a.ifz(2, 'idskip', 0x39)
    a.stat(SYS, 'currentTimeMillis', 5, kind=1)    # v5:v6 = stamp ms
    for name, off in IDS:
        a.e(0x22 | 2 << 8, TYPE(KEYT))
        a.cs(3, name)
        a.e(0x1c | 4 << 8, TYPE(LONG))
        a.call(KEYT, '<init>', None, 2, 3, 4, op=0x70, sig='(Ljava/lang/String;Ljava/lang/Class;)V')
        if off:
            a.e(0x16 | 3 << 8, off)                 # const-wide/16 v3, off
            a.e(0x9b | 3 << 8, 5 | 3 << 8)          # add-long v3, v5, v3
        else:
            a.e(0x04 | 3 << 8 | 5 << 12)            # move-wide v3, v5
        a.stat(LONG, 'valueOf', 3, 3, 4, sig='(J)' + LONG)
        a.call(BLD, 'set', None, 12, 2, 3)
    a.log(IDLOG, 2)
    a.label('idskip')
    return a


def helper():
    # ztemp411(Object,Object)V: unused placeholder required by the relocator.
    return bytearray(s.pack('<HHHHII', 2, 2, 0, 0, 0, 1) + s.pack('<H', 0x000e))


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact')
              and x.endswith('; X96_406 thermal default; ID3 GCamfirst OFF')]
    new = old + '; X96_412 warm same-session 329 skip ON by default (off: x96_warm411_off.txt); X96_413 YUV companion 320x240 (off: x96_yuv413_off.txt); X96_414 RawR keys (off: x96_rawrkeys414_off.txt); X96_415 vivo still ids (off: x96_ids415_off.txt)'
    p.strings = sorted(set(d.strings + [new, MARK, KEY, SKIP_LOG, 'ztemp411', YUVOFF, YKEY, YLOG, RKOFF, RKPROP, RKLOG, IDOFF, IDLOG] + [n for n, _ in RAWR_SESSION] + [n for n, _ in IDS]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN = {188: {478: ids_insert(), 3354: fire_insert(), 496: still_skip(514), 532: still_skip(550), 568: still_skip(586)},
            27: {38: mark_insert()},
            24: {9: clear_insert(0, 1)},
            22: {9: clear_insert(0, 1)},
            25: {0: clear_insert(0, 1, load=True)},
            245: {764: clear_insert(0, 1), 794: clear_insert(0, 1)},
            147: {5353: rawr_session_insert(), 6052: yuv_insert()}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = helper()
    return bytes(p.build()), {188, 27, 24, 22, 25, 245, 147}, (old, new)

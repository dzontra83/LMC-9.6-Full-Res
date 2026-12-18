"""X96_418b = 413 + RawR-style decision frame before the first (non-warm) 50 MP still, pacing count +1 (off: x96_dec418_off.txt). 413 = 412 + YUV companion stream (RawR-style; off: x96_yuv413_off.txt). 412: Was opt-in in 411: skip the 329 first-frame wait on a proven warm same session.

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
BLD = 'Landroid/hardware/camera2/CaptureRequest$Builder;'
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


DECOFF = 'x96_dec418_off.txt'
DECLOG = 'X96_418b decision frame first (cold shot, pacing +1): YUV companion, current_ui_module 74 (+ai 1, ProRaw 2, pro_mode 1, scenery 5)'
KEYT = 'Landroid/hardware/camera2/CaptureRequest$Key;'
INT = 'Ljava/lang/Integer;'
DEC_KEYS = [('com.vivo.current_ui_module', 74), ('vivo.control.ai_highresolution', 1),
            ('vivo.control.is_ProRaw_on', 2), ('vivo.control.is_pro_mode', 1),
            ('vivo.control.scenery.subfunction', 5)]


def decision_insert():
    """fire150 before old 3147, right after the burst list v2 = new ArrayList(). Main/tele: build one
    PREVIEW-template request that targets only the 413 YUV companion and carries RawR's decision key
    (current_ui_module 74) plus its viewfinder keys, and put it first in the burst. The 329 gentle
    path then sends it alone and the 50 MP frames only after its result, like RawR waiting for the
    decision. v3,v4,v6,v7,v8,v14 are dead here (checked); v9 props, v10 session, v2 list."""
    a = A()
    a.cs(3, DECOFF)
    a.stat(AC, 'flag154', 3, 3, kind=0)
    a.ifz(3, 'dskip', 0x39)
    a.prop(9, KEY, 6, 3)                           # 411 warm proof: same session already succeeded
    a.if2(0x32, 6, 10, 'dskip')                    # if-eq -> warm shot, no decision needed
    a.prop(9, 'X96CAM', 6, 3)
    a.cs(3, '3')
    a.call('Ljava/lang/Object;', 'equals', 3, 3, 6, kind=0)
    a.ifz(3, 'dyes', 0x39)
    a.cs(3, '5')
    a.call('Ljava/lang/Object;', 'equals', 3, 3, 6, kind=0)
    a.ifz(3, 'dskip')
    a.label('dyes')
    a.prop(9, YKEY, 7, 3)
    a.ifz(7, 'dskip')
    a.cast(7, TYPE(IR))
    a.call(IR, 'getSurface', 7, 7)
    a.call('Landroid/hardware/camera2/CameraCaptureSession;', 'getDevice', 8, 10)
    a.c(3, 1)                                      # TEMPLATE_PREVIEW
    a.call('Landroid/hardware/camera2/CameraDevice;', 'createCaptureRequest', 8, 8, 3)
    a.call(BLD, 'addTarget', None, 8, 7)
    for name, val in DEC_KEYS:
        a.e(0x22 | 4 << 8, TYPE(KEYT))
        a.cs(6, name)
        a.e(0x1c | 14 << 8, TYPE(INT))
        a.call(KEYT, '<init>', None, 4, 6, 14, op=0x70, sig='(Ljava/lang/String;Ljava/lang/Class;)V')
        a.c(6, val)
        a.stat(INT, 'valueOf', 6, 6, sig='(I)' + INT)
        a.call(BLD, 'set', None, 8, 4, 6)
    a.call(BLD, 'build', 8, 8)
    a.call('Ljava/util/ArrayList;', 'add', 3, 2, 8, kind=0, sig='(Ljava/lang/Object;)Z')
    # 358 pacing counts results: the decision frame's result must not take a 50 MP slot.
    a.prop(9, 'X96M358', 6, 3)
    a.ifz(6, 'dlog')
    a.cast(6, TYPE(INT))
    a.call(INT, 'intValue', 6, 6, kind=0)
    a.e(0xd8 | 6 << 8, 6 | 1 << 8)                 # add-int/lit8 v6, v6, 1
    a.stat(INT, 'valueOf', 6, 6, sig='(I)' + INT)
    a.cs(3, 'X96M358')
    a.call(MAP, 'put', None, 9, 3, 6, op=0x72)
    a.label('dlog')
    a.log(DECLOG, 3)
    a.label('dskip')
    return a


def helper():
    # ztemp411(Object,Object)V: unused placeholder required by the relocator.
    return bytearray(s.pack('<HHHHII', 2, 2, 0, 0, 0, 1) + s.pack('<H', 0x000e))


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact')
              and x.endswith('; X96_406 thermal default; ID3 GCamfirst OFF')]
    new = old + '; X96_412 warm same-session 329 skip ON by default (off: x96_warm411_off.txt); X96_413 YUV companion 320x240 (off: x96_yuv413_off.txt); X96_418b decision frame on cold shots (off: x96_dec418_off.txt)'
    p.strings = sorted(set(d.strings + [new, MARK, KEY, SKIP_LOG, 'ztemp411', YUVOFF, YKEY, YLOG, DECOFF, DECLOG] + [n for n, _ in DEC_KEYS]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN = {188: {3147: decision_insert(), 3354: fire_insert()},
            27: {38: mark_insert()},
            24: {9: clear_insert(0, 1)},
            22: {9: clear_insert(0, 1)},
            25: {0: clear_insert(0, 1, load=True)},
            245: {764: clear_insert(0, 1), 794: clear_insert(0, 1)},
            147: {6052: yuv_insert()}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = helper()
    return bytes(p.build()), {188, 27, 24, 22, 25, 245, 147}, (old, new)

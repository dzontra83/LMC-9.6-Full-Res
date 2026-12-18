"""X96_416 = 413 + 50 MP still also targets the binned RAW stream like RawR (off: x96_bin416_off.txt). 413 = 412 + YUV companion stream (RawR-style; off: x96_yuv413_off.txt). 412: Was opt-in in 411: skip the 329 first-frame wait on a proven warm same session.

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


BINOFF = 'x96_bin416_off.txt'
BKEY = 'X96B416'
BPAT = 'f20m'          # Surface name of a RAW_SENSOR ImageReader: ImageReader-4080x3064f20m50-...
BLOG = ' +binned RAW target (416)'
BLOG2 = ' +binned RAW target by index 1 (416b)'
FLOG = 'X96_416 50 MP still also targets binned RAW '
OBJ_ = 'Ljava/lang/Object;'


def yuv_bin_insert():
    """apply before old 6052: 413 YUV companion, then find GCam's binned RAW_SENSOR output among the
    original outputs v14 (OutputConfiguration list) by its Surface name and keep that Surface in
    X96B416 for fire150. getSurface is called by reflection (no method id in this DEX)."""
    a = yuv_insert()
    a.stat(SYS, 'getProperties', 2)
    a.cs(3, BKEY)
    a.call(MAP, 'remove', None, 2, 3, op=0x72)
    a.cs(1, BINOFF)
    a.stat(AC, 'flag154', 1, 1, kind=0)
    a.ifz(1, 'bskip', 0x39)
    a.call('Ljava/util/List;', 'size', 4, 14, kind=0, op=0x72)
    a.c(5, 0)
    a.label('bloop')
    a.if2(0x35, 5, 4, 'bfall')                     # if-ge v5, v4 -> no name match
    a.call('Ljava/util/List;', 'get', 6, 14, 5, op=0x72, sig='(I)' + OBJ_)
    a.e(0xd8 | 5 << 8, 5 | 1 << 8)                 # add-int/lit8 v5, v5, 1
    a.call(OBJ_, 'getClass', 7, 6)
    a.cs(8, 'getSurface')
    a.c(1, 0)
    a.call('Ljava/lang/Class;', 'getMethod', 7, 7, 8, 1)
    a.call('Ljava/lang/reflect/Method;', 'invoke', 7, 7, 6, 1)
    a.ifz(7, 'bloop')
    a.call(OBJ_, 'toString', 8, 7)
    a.cs(1, ' [out ')
    a.call('Ljava/lang/StringBuilder;', 'append', None, 11, 1, sig='(Ljava/lang/String;)Ljava/lang/StringBuilder;')
    a.call('Ljava/lang/StringBuilder;', 'append', None, 11, 8, sig='(Ljava/lang/String;)Ljava/lang/StringBuilder;')
    a.cs(1, BPAT)
    a.call('Ljava/lang/String;', 'contains', 1, 8, 1, kind=0)
    a.ifz(1, 'bloop')
    a.call(MAP, 'put', None, 2, 3, 7, op=0x72)
    a.cs(2, BLOG)
    a.call('Ljava/lang/StringBuilder;', 'append', None, 11, 2, sig='(Ljava/lang/String;)Ljava/lang/StringBuilder;')
    a.go('bskip')
    a.label('bfall')                               # no RAW name found: GCam's output #1 is its binned RAW (stream 1 in the dump)
    a.c(5, 2)
    a.if2(0x34, 4, 5, 'bskip')                     # if-lt size, 2
    a.c(5, 1)
    a.call('Ljava/util/List;', 'get', 6, 14, 5, op=0x72, sig='(I)' + OBJ_)
    a.call(OBJ_, 'getClass', 7, 6)
    a.cs(8, 'getSurface')
    a.c(1, 0)
    a.call('Ljava/lang/Class;', 'getMethod', 7, 7, 8, 1)
    a.call('Ljava/lang/reflect/Method;', 'invoke', 7, 7, 6, 1)
    a.ifz(7, 'bskip')
    a.call(MAP, 'put', None, 2, 3, 7, op=0x72)
    a.cs(2, BLOG2)
    a.call('Ljava/lang/StringBuilder;', 'append', None, 11, 2, sig='(Ljava/lang/String;)Ljava/lang/StringBuilder;')
    a.label('bskip')
    return a


def bin_target_insert():
    """fire150 before old 2255 (after addTarget of the 50 MP reader). v13 and v0 are rewritten
    right after (2258 / 2263). If X96B416 holds the binned RAW Surface, target it too."""
    a = A()
    a.prop(9, BKEY, 13, 0)
    a.ifz(13, 'tskip')
    a.e(0x1f | 13 << 8, TYPE('Landroid/view/Surface;'))
    a.call(BLD, 'addTarget', None, 12, 13)
    a.log(FLOG, 0)
    a.label('tskip')
    return a


def helper():
    # ztemp411(Object,Object)V: unused placeholder required by the relocator.
    return bytearray(s.pack('<HHHHII', 2, 2, 0, 0, 0, 1) + s.pack('<H', 0x000e))


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact')
              and x.endswith('; X96_406 thermal default; ID3 GCamfirst OFF')]
    new = old + '; X96_412 warm same-session 329 skip ON by default (off: x96_warm411_off.txt); X96_413 YUV companion 320x240 (off: x96_yuv413_off.txt); X96_416b still also targets binned RAW (off: x96_bin416_off.txt)'
    p.strings = sorted(set(d.strings + [new, MARK, KEY, SKIP_LOG, 'ztemp411', YUVOFF, YKEY, YLOG, BINOFF, BKEY, BPAT, BLOG, BLOG2, FLOG, 'getSurface', ' [out ']))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN = {188: {2255: bin_target_insert(), 3354: fire_insert()},
            27: {38: mark_insert()},
            24: {9: clear_insert(0, 1)},
            22: {9: clear_insert(0, 1)},
            25: {0: clear_insert(0, 1, load=True)},
            245: {764: clear_insert(0, 1), 794: clear_insert(0, 1)},
            147: {6052: yuv_bin_insert()}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = helper()
    return bytes(p.build()), {188, 27, 24, 22, 25, 245, 147}, (old, new)

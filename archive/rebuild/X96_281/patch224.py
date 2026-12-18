#!/usr/bin/env python3
"""X96_224 = X96_223 rev 2 + quieter per-frame log + RAW probe opt-in + reader pump while GCam waits.
Owner 16:49: 'Do all' (speed-ups / cleanup list after log 20cdff45).

1) Per-frame trace lines (AF_RAW, CBACK, FRAME_MAP, JOIN, EXIF_INPUT, NATIVE_TCR, GAIN_OUTPUT, META_JOIN, FM_MATCH,
   HOT_QUAD, EDGE_FILL, the GR3 / GR1 per-frame line, AF_OVERRIDE, still-request lines, GYRO calls, the session request
   dump) are verbose-only now: lg() drops them unless x96_verbose_log.txt exists (X96_173 mechanism). Every lg() line
   opens, appends and closes Download/x96.txt; about 10 such lines per 50 MP frame, several inside the frame prep that
   GCam waits for. Shot, frame (RAW50 / hdr+ frame), PREP_MS, BEGIN, KEEP / PREV, errors stay.
2) X96_213 RAW probe (200-370 ms on the first frame of every shot, diagnostics only) is opt-in: x96_diag_on.txt
   (was on unless x96_probe213_off.txt).
3) X96_224 pump: when GCam waits for a 50 MP frame and none is queued, next150's 10 ms wait loop also tries the
   reader once (receive150 under the acquire lock). If an image could not be acquired earlier because all 32 were
   in use ('X96_150 receive exception'), it is picked up as soon as a buffer is free instead of waiting for another
   frame callback that may never come (the last frames of a burst)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_224' in src: sys.exit('already patched for 224')
assert hashlib.sha256(src.encode()).hexdigest().startswith('d89e961b'), 'expected the exact X96_223 rev 2 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

QUIET = ('X96_151 AF_RAW ', 'X96_138 CBACK ', 'X96_147 FRAME_MAP ', 'X96_153 JOIN ', 'X96_157 EXIF_INPUT ', 'X96_192 NATIVE_TCR ',
         'X96_161 GAIN_OUTPUT ', 'X96_148 META_JOIN ', 'X96_148 FM_MATCH ', 'X96_210 HOT_QUAD ', 'X96_216 EDGE_FILL ',
         'X96_115 GR3: ', 'X96_217 GR1: quad', 'X96_152 AF_OVERRIDE ', 'X96 main request intent', 'X96 gcam still request',
         'X96_205 GYRO client given', 'X96 {')
rep("    for prefix in ('X96 zsl exposure ', 'X96 raw | ', 'X96_151 AF_VF ', 'X96_152 AF_REQ ', 'X96_152 AF_FRAME ', 'X96_076 libpatch lens='):\n",
    "    for prefix in ('X96 zsl exposure ', 'X96 raw | ', 'X96_151 AF_VF ', 'X96_152 AF_REQ ', 'X96_152 AF_FRAME ', 'X96_076 libpatch lens=') + %r:   # X96_224: per-frame traces verbose-only\n" % (QUIET,))
rep("    a=A(); a.L('t0'); a.cs(0,S('x96_probe213_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')\n",
    "    a=A(); a.L('t0'); a.cs(0,S('x96_diag_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')   # X96_224: RAW probe opt-in\n")

# pump224(): try the reader once under the acquire lock; any exception (all 32 images in use, reader closed) ignored.
NEW = r'''
    # X96_224: pump224() - one acquire attempt on the 50 MP reader while GCam waits (next150 wait loop).
    a=A(); a.t21(0x1c,0,tME); a.raw(0x1d); a.L('t0')
    a.inv(0x71,getp,[]); a.mro(1); a.cs(2,S('X96R')); a.inv(0x72,mget,[1,2]); a.mro(3); a.b21(0x38,3,'out'); a.t21(0x1f,3,g.T(IR))
    a.inv(0x71,g.M(ME,'receive150','('+IR+')V'),[3])
    a.L('out'); a.raw(0x1e); a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d|1<<8); a.raw(0x1e); a.raw(0x000e)
    w=a.done(); code_pump224=(4,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep("    code_take150=locked150('takeInner150','('+OBJ+PRW+')'+PNG,2,True)\n",
    "    code_take150=locked150('takeInner150','('+OBJ+PRW+')'+PNG,2,True)\n" + NEW)
rep("a.raw(0x16|5<<8,10); a.inv(0x71,g.M('Landroid/os/SystemClock;','sleep','(J)V'),[5,6]); a.go('wait')",
    "a.inv(0x71,g.M(ME,'pump224','()V'),[]); a.raw(0x16|5<<8,10); a.inv(0x71,g.M('Landroid/os/SystemClock;','sleep','(J)V'),[5,6]); a.go('wait')   # X96_224 pump")
rep("('closePrev223','()V',0x9,code_closePrev223),", "('closePrev223','()V',0x9,code_closePrev223), ('pump224','()V',0x9,code_pump224),")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())

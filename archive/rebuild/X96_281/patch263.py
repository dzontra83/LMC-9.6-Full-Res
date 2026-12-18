#!/usr/bin/env python3
"""X96_263 helper part. Owner 18:55 (log z32): "instant crash after first HDR+e, tried another, the first one didn't finish".
z32: the first GR1 HDR+e shot handed all 20 frames to GCam by 18:54:03.4. The next shutter press ran 262's wait262 on GCam's
shot thread (Lila.B -> fi). That thread is a serial executor which GCam also needs to finish the previous shot, so shot 1
stopped, its 23 frames stayed held (20 given + 3 unused paced spares, which only the next burst's reset closes), and each
press waited the full 15 s (three times, frames held 23 -> 23), then a capture error and a force stop.
- fi() calls the locked fire150 directly again: no wait on GCam's thread (wait262 kept, not called).
- 260's HDR+e frame cut is the default again; it only acts when free memory at the shutter is below 3000 MB (12 frames)
  or 2000 MB (8 frames), i.e. when a shot starts while the previous one still processes. A first shot keeps every frame.
  Off: Download/x96_framecut263_off.txt (all frames, risk of a low-memory kill on quick shots).
- prev262 (logcat of the previous run) only with Download/x96_prevlog262_on.txt: in z32 its dumps came back empty, and the
  EXIT_SELF records were the app's own restarts (X96_217 mode change -> camera restart)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_263' in src: sys.exit('already patched for 263')
assert hashlib.sha256(src.encode()).hexdigest().startswith('cdb1c41391b4'), 'expected the exact X96_262 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("    a=A(); a.inv(0x71,g.M(ME,'wait262','()V'),[]); a.inv(0x71,g.M(ME,'fiL262','('+OBJ+OBJ+')V'),[0,1]); a.raw(0x0e)",
    "    a=A(); a.inv(0x71,g.M(ME,'fiL262','('+OBJ+OBJ+')V'),[0,1]); a.raw(0x0e)   # X96_263: no wait on GCam's shot thread")
rep("    a.cs(1,S('x96_framecut262_on.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'r')   # X96_262: opt-in",
    "    a.cs(1,S('x96_framecut263_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'r')   # X96_263: default on again")
rep("    a=A(); a.L('t0'); a.b21(0x39,11,'r')\n    a.cs(0,S('x96_logcat258_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')",
    "    a=A(); a.L('t0'); a.b21(0x39,11,'r')\n    a.cs(0,S('x96_prevlog262_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')   # X96_263: opt-in")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

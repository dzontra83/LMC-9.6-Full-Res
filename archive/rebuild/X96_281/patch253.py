#!/usr/bin/env python3
"""X96_253 helper part: warm the GPU remosaic when a 50 MP session opens in ER mode (once per app run), so the first ER
shot does not pay the GPU context + shader compile (~1.2 s on the owner's first 253 shot). At the session's
'+RAW16 8192x6144' point: quick_save (50 MP mode) == 0 (ER) and property X96WARM253 not yet set -> set it, start one
TemporalBinning$W thread (W.run = N.w()). libtbin's N.w with no job running = the warm-up (native: skipped with
x96_ergpu252_off.txt; a frame that arrives while it runs uses the CPU)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_253' in src: sys.exit('already patched for 253')
assert hashlib.sha256(src.encode()).hexdigest().startswith('1b4d7fe8cc4b'), 'expected the exact X96_251 rev 2 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("""    app(a, 11, 2, ' +RAW16 8192x6144')
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0])
    a.raw(0x11 | 10 << 8)""",
"""    app(a, 11, 2, ' +RAW16 8192x6144')
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0])
    # X96_253: ER mode -> warm the GPU remosaic once per app run (a worker thread: N.w with no job = warm-up)
    a.cs(1, S('quick_save')); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I'), [1]); a.mr(1); a.b21(0x39, 1, 'nw253')
    a.inv(0x71, getp, []); a.mro(9); a.cs(1, S('X96WARM253')); a.inv(0x72, mget, [9, 1]); a.mro(2); a.b21(0x39, 2, 'nw253')
    a.inv(0x72, mput, [9, 1, 1])
    a.t21(0x22, 1, tW); a.inv(0x70, winit, [1]); a.t21(0x22, 2, tTHR); a.inv(0x70, thi, [2, 1]); a.inv(0x6e, ths, [2])
    a.L('nw253')
    a.raw(0x11 | 10 << 8)""")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

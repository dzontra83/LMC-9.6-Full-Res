#!/usr/bin/env python3
"""X96_248 = X96_247 with the white-balance shift made local (helper part; native: x248_grid + wbg texture in x242_nr.glsl).
The 247 markers stay: x96_wb247_on.txt -> flags |= 70 << 16, x96_wb247_strong.txt -> 100 << 16 (was 50 / 80; the local
shift is gated off in deep shadows, so it can go further on the lit surfaces). GPU_NR log line gets n(22): grid tiles
measured, and the cast values are now ln(B/G) ln(R/G) x1000 (global, weighted mean of the tiles)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_248' in src: sys.exit('already patched for 248')
assert hashlib.sha256(src.encode()).hexdigest().startswith('333f1db6'), 'expected the exact X96_247 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("strong 80 before on 50\n", "strong 80 before on 50; X96_248: 100 / 70 (local shift)\n")
rep("a.raw(0x15|9<<8,80);", "a.raw(0x15|9<<8,100);")
rep("a.raw(0x15|9<<8,50);", "a.raw(0x15|9<<8,70);")
rep("X96_247 WB shift x100, cast (B-Y)/Y (R-Y)/Y x1000, share x1000 (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,22);",
    "X96_248 local WB shift x100, global cast ln(B/G) ln(R/G) x1000, share x1000, tiles (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,23);")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

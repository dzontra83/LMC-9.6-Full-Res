#!/usr/bin/env python3
"""X96_256 helper part: the X96_242 GPU_NR log line reads one more value, n(33) = gentler bright-area luma NR on (1) /
off (0, Download/x96_nrbright256_off.txt). The NR change itself is native (x242_nr.glsl / x242gpu.inc)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_256' in src: sys.exit('already patched for 256')
assert hashlib.sha256(src.encode()).hexdigest().startswith('5993dcd6eadc'), 'expected the exact X96_255 helper_gen.py'
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:90]; src = src.replace(a, b)
rep("strips (upload wait write-back) (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,33);",
    "strips (upload wait write-back) | X96_256 bright-area NR gentler (rc < 0: CPU path used):'))\n    a.c4(1,0); a.c16(2,34);")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

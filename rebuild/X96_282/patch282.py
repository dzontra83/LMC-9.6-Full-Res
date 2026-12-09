#!/usr/bin/env python3
"""X96_282 helper part. Owner 17:55 (14 mm GR1 shot, ISO 72, noisy, 2-px column stripe in flat sky/water):
"less sabre sharp, let's cut it down to 1.1 on all lenses".
- GR1 Sabre sharpness boost (217/219): < ISO 800 x1.15 -> x1.10, ISO 800-1599 x1.075 -> x1.05, >= 1600 stays x1.0.
  GR1 only (all three lenses); ER/GR3 untouched. x96_sabresharp217_off.txt still turns it off."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_282' in src: sys.exit('already patched for 282')
assert hashlib.sha256(src.encode()).hexdigest().startswith('93533d0a094d'), 'expected the exact X96_281 helper_gen.py'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:90], src.count(old)); src = src.replace(old, new)
rep("    #   requested ISO (< 800 x1.15, 800-1599 x1.075, >= 1600 x1.0; native t());",
    "    #   requested ISO (X96_282: < 800 x1.10, 800-1599 x1.05, >= 1600 x1.0; native t());")
rep("a.c16(2,1150); a.c16(1,800); a.b22(0x34,5,1,'set'); a.c16(2,1075);", "a.c16(2,1100); a.c16(1,800); a.b22(0x34,5,1,'set'); a.c16(2,1050);")
rep("' | sharpness x1.15 from open", "' | sharpness x1.10 from open")
rep("a.L('sh'); a.c16(2,1150);", "a.L('sh'); a.c16(2,1100);")
rep("'x1.15 (GR1) written to '", "'x1.10 (GR1) written to '")
p.write_text(src); print('patched for 282')

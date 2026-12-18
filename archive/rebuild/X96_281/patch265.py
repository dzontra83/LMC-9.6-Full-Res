#!/usr/bin/env python3
"""X96_265 helper part. Owner 19:21: 264 crashed at start - "VerifyError: Verifier rejected class acquire: void
acquire.probe161(): bad exception entry: startAddr=0 endAddr=0". 264 emptied probe161 (clamp probe marker retired) but
kept its try range, now 0 instructions long; ART rejects the whole helper class. probe161 is now a bare return-void
without a try. test_265 checks every try range in the DEX is non-empty and inside its method."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_265' in src: sys.exit('already patched for 265')
assert hashlib.sha256(src.encode()).hexdigest().startswith('a0f6f53cfb79'), 'expected the exact X96_264 helper_gen.py'
a = ("    a=A(); a.L('t0'); a.L('t1'); a.L('ret'); a.raw(0x0e)   # X96_264: clamp probe marker retired\n"
     "    a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_probe161=(3,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n")
assert src.count(a) == 1
src = src.replace(a, "    a=A(); a.raw(0x0e); code_probe161=(1,0,0,a.done())   # X96_265: clamp probe retired, no try (264: empty try -> VerifyError)\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

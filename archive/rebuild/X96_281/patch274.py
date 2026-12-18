#!/usr/bin/env python3
"""X96_274 helper part. Owner 09:29 (log 9b0f41de): 273 worked (no crash; 'X96_273 50 MP stand-in built'), but the
failed shot froze the app for ~20 s: every later frame request of the shot waited the full 4 s for a 50 MP frame
that never came (09:27:39.8, 43.9, 48.0, 52.1, 56.1), so the owner left for the gallery.
next150: once the shot's stand-in exists (X96SB273, set only after a 4 s miss with no 50 MP frame taken), a request
that finds no ready frame returns at once instead of waiting; a 50 MP frame already queued is still taken."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_274' in src: sys.exit('already patched for 274')
assert hashlib.sha256(src.encode()).hexdigest().startswith('d74253951179'), 'expected the exact X96_273 helper_gen.py'
old = "a.mro(1); a.b21(0x39,1,'got264')\n    a.inv(0x71,g.M('Landroid/os/SystemClock;','elapsedRealtime','()J'),[]); a.mrw(5);"
assert src.count(old) == 1, src.count(old)
src = src.replace(old, "a.mro(1); a.b21(0x39,1,'got264')\n    a.cs(1,S('X96SB273')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x39,1,'none')   # X96_274: stand-in shot, no wait\n    a.inv(0x71,g.M('Landroid/os/SystemClock;','elapsedRealtime','()J'),[]); a.mrw(5);")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

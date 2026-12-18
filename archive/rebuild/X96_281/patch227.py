#!/usr/bin/env python3
"""X96_227 = X96_225 vf_gen.py + dark mode waits for a running tap-focus scan (X96V.sm dark gate).
226 reverted (owner 18:06 'Still wrong', log 2335dccb):
- continuous-PICTURE AF on the tele in the dark ended at infinity twice (fd 0.0057 / 0.0002 after 3.7 s / 1.7 s
  scans) and hunted up to 4.4 s; continuous-VIDEO (225) is kept.
- the 12 fps floor did nothing: 80 ms exposure fits under 1/12 s, viewfinder frames stayed 110-140 ms apart, ISO is
  already at its 12800 ceiling (a higher floor would only darken the preview).
New: tap focus scans in this light took over 2 s, and the dark gate (2 s after the tap) switched to continuous-video
mid-scan (log: 'dark on' with af=3 at +3.4 s and +2.0 s; the tap never reached FOCUSED_LOCKED). Dark entry now also
waits while CONTROL_AF_STATE is ACTIVE_SCAN (3), at most TAPMS (6000) ms after the tap.
x96_tapwait227_off.txt = 225 behaviour (2 s only)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'vf_gen.py'); src = p.read_text()
if 'X96_227' in src: sys.exit('already patched for 227')
assert hashlib.sha256(src.encode()).hexdigest().startswith('1fa88d9c1a5a'), 'expected the exact 225 vf_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

rep("    elapsed('tt'); cw(18, 2000); cmpw(16, 18); a.b21(0x3d, 13, 'gx')\n",
    "    elapsed('tt'); cw(18, 2000); cmpw(16, 18); a.b21(0x3d, 13, 'gx')\n"
    "    # X96_227: tap AF still scanning (AF_STATE 3) -> no dark entry yet, up to 6 s after the tap (v16:v17 = elapsed)\n"
    "    a.c4(13, 3); a.b22(0x33, 1, 13, 'tw0'); cw(18, 6000); cmpw(16, 18); a.b21(0x3b, 13, 'tw0')\n"
    "    a.cs(0, S('x96_tapwait227_off.txt')); a.inv(0x71, g.M(ME, 'flag154', '(' + STR + ')Z'), [0]); a.mr(13); a.b21(0x38, 13, 'gx')\n"
    "    a.L('tw0')\n")
p.write_text(src)
print('patched', p, hashlib.sha256(src.encode()).hexdigest()[:12])

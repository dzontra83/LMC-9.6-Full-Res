"""X96_502 on the smali of X96_501's classes5: GCam's own vignette off, shadows and middle tones brighter in daylight with a file (X96Corner502, new, called at two places of acquire.apply)"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
for p in ('X96_467', 'X9U_016'): sys.path.insert(0, str(ROOT.parent / p))
from patch016 import Smali
OB = 'Ljava/lang/Object;'; T = 'LX96Corner502;->'
START = 'X96_502 no vignette of GCam\'s in little light (off: x96_corner502_off.txt), brighter shadows in daylight only with x96_shade502_on.txt; '


def patch5(d):
    d = Path(d); (d / 'X96Corner502.smali').write_bytes((ROOT / 'smali/X96Corner502.smali').read_bytes())
    a = Smali(d / 'acquire.smali'); a.sub('X96_501 even colour in dark skies', START + 'X96_501 even colour in dark skies')
    k = 'invoke-static {}, LX96Tap500;->shot()V'; a.swap('apply', k, k + '\ninvoke-static {p1}, ' + T + 'shot(' + OB + ')V')                            # GCam prepares a photo
    k = 'invoke-static {p2}, LX96Tap500;->plan(' + OB + ')V'; a.swap('apply', k, k + '\ninvoke-static {p1}, ' + T + 'plan(' + OB + ')V'); a.save()      # and plans its exposure

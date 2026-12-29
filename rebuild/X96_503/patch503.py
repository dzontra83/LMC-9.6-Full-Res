"""X96_503 on the smali of X96_502's classes5: brighter shadows and middle tones in daylight on by default (X96Corner502.plan asks for an off file now, not an on file), start line"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
for p in ('X96_467', 'X9U_016'): sys.path.insert(0, str(ROOT.parent / p))
from patch016 import Smali
OLD = "X96_502 no vignette of GCam\\'s in little light (off: x96_corner502_off.txt), brighter shadows in daylight only with x96_shade502_on.txt; "
NEW = "X96_503 brighter shadows in daylight (off: x96_shade503_off.txt); X96_502 no vignette of GCam\\'s in little light (off: x96_corner502_off.txt); "


def patch5(d):
    d = Path(d); f = d / 'X96Corner502.smali'; assert f.exists(); f.write_bytes((ROOT / 'smali/X96Corner502.smali').read_bytes())
    t = (d / 'acquire.smali').read_text(); old = OLD if OLD in t else OLD.replace("\\'", "'"); a = Smali(d / 'acquire.smali'); a.sub(old, NEW if old is OLD else NEW.replace("\\'", "'")); a.save()

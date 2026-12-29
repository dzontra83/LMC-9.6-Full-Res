"""X96_518 on 517's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D5)        the room limit of 517 also with faces in the picture (X96Room517.limit); a test switch for GR3's dark frame (X96Short518, called in acquire.zsl186)"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
TOUCHED = ('X96Room517', 'acquire')
OLD = 'X96_517 lamps in GR1: '
NEW = 'X96_518 the limit of 517 also with faces in the picture, not after a tap; GR3\\\'s dark frame for a whole flicker of the lamps only with x96_bento10ms518_on.txt; ' + OLD


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        for c in TOUCHED: (t / (c + '.smali')).write_text(D.text('L%s;' % c))
        a = Smali(t / 'X96Room517.smali')                                                                   # floor over 0: after a tap, or with faces (500). Only the tap counts now
        a.swap('limit', 'sget v3, LX96Tap500;->floor:F\nconst/4 v1, 0x0\ncmpl-float v3, v3, v1\nif-gtz v3, <x>', 'sget v3, LX96Tap500;->floor:F\nconst/4 v1, 0x0\ncmpl-float v3, v3, v1\nif-lez v3, :x518\nsget-boolean v3, LX96Tap500;->tapped:Z\nif-nez v3, \\g<x>\n:x518'); a.save()
        a = Smali(t / 'acquire.smali'); a.sub(OLD, NEW); set_ = 'sget-object v1, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;\ninvoke-virtual {p0, v1, v8}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V'
        a.swap('zsl186', set_, 'invoke-static {v8, v9}, LX96Short518;->plan(Ljava/lang/Object;Ljava/lang/Object;)[Ljava/lang/Object;\nmove-result-object v10\nconst/4 v1, 0x0\naget-object v8, v10, v1\nconst/4 v1, 0x1\naget-object v9, v10, v1\n' + set_); a.save()
        for c in TOUCHED: ch[c] = D.take('L%s;' % c, (t / (c + '.smali')).read_text())
    D.new((HERE / 'smali/X96Short518.smali').read_text()); return ch

"""X96_506 (vivo X300 Ultra) and X9U_028 (OPPO Find X9 Ultra): an Ultra HDR photo stays one with a LUT.
patch4(dir): classes4 as smali, one line in LutHelper.applyLutToFile, between the EXIF and the moment the new file takes the place of the photo
patch5(dir, old, new): classes5 as smali: X96Uhdr506 (new) and the start line"""
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467')); sys.path.insert(0, str(HERE.parent / 'X9U_016'))
from patch016 import Smali
EXIF = '    invoke-static {v6, v0}, Lcom/gcam/lut/processor/LutHelper;->copyExif(Ljava/lang/String;Ljava/lang/String;)V\n'
CHANGED = {'classes4.dex': {'Lcom/gcam/lut/processor/LutHelper;->applyLutToFile'}, 'classes5.dex': {'Lacquire;->run'}}
NOTE = 'photos with a LUT stay UHDR (off: x96_lutuhdr506_off.txt)'


def patch4(d): a = Smali(Path(d) / 'com/gcam/lut/processor/LutHelper.smali'); a.sub(EXIF, EXIF + '\n    invoke-static {v2, v5}, LX96Uhdr506;->keep(Ljava/io/File;Ljava/io/File;)V\n'); a.save()


def patch5(d, old, new):
    d = Path(d); n = sorted((HERE / 'smali').glob('*.smali')); assert n and all(not (d / p.name).exists() for p in n)
    for p in n: shutil.copy(p, d / p.name)
    a = Smali(d / 'acquire.smali'); a.sub(old, new); a.save()

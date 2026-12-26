"""X96_495: the LUT gets into every saved photo, also when the gallery is opened before the photo is ready.
patch4(dir): classes4 as smali, one class: MyLutProcessor, LMC's LUT step. awaitFileReady asks X96Saved495.on / ready first; run calls X96Saved495.apply, which calls LutHelper.applyLutToFile
patch5(dir): classes5 as smali: X96Saved495 is new; acquire.run: start line"""
import shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
NOTE, TAG = 'X96_495 LUT gets into every saved photo (off: x96_lutsave495_off.txt); ', 'X96_494 every lens reads its own settings at the start too'
HEAD = '.method private static awaitFileReady(Ljava/lang/String;)Z\n    .locals 7\n\n'
ASK = """    invoke-static {}, LX96Saved495;->on()Z

    move-result v0

    if-eqz v0, :lmc495

    invoke-static {p0}, LX96Saved495;->ready(Ljava/lang/String;)Z

    move-result v0

    return v0

    :lmc495
"""
SIG = ';->%s(Landroid/content/Context;Ljava/lang/String;Ljava/lang/String;IF)Z'
OLD, NEW = ('invoke-static {v7, v8, v1, v10, v11}, L' + c + SIG % m for c, m in (('com/gcam/lut/processor/LutHelper', 'applyLutToFile'), ('X96Saved495', 'apply')))


def patch4(d): a = Text(Path(d) / 'com/gcam/lut/processor/MyLutProcessor.smali'); a.sub(HEAD, HEAD + ASK); a.sub(OLD, NEW); a.save()


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); a.sub(TAG, NOTE + TAG); a.save()
    n = sorted((HERE / 'smali').glob('*.smali')); assert [q.name for q in n] == ['X96Saved495.smali'] and not (d / n[0].name).exists(); shutil.copy(n[0], d / n[0].name)

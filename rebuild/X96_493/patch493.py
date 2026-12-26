"""X96_493: a LUT file is read correctly up to white, for the saved photo and for the viewfinder.
patch4(dir): classes4 as smali, one class: r2.a, LMC's reader. c asks X96Cube493.c first and returns its picture; null = LMC's own way as before
patch5(dir): classes5 as smali: X96Cube493 is new; acquire.run: start line"""
import shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
NOTE, TAG = 'X96_493 LUT files read correctly up to white (off: x96_lutwhite493_off.txt); ', 'X96_492 FILTERS on = the LUT is live'
HEAD = '.method public static c(Ljava/lang/String;)Landroid/graphics/Bitmap;\n    .locals 17\n\n'
ASK = """    invoke-static/range {p0 .. p0}, LX96Cube493;->c(Ljava/lang/String;)Landroid/graphics/Bitmap;

    move-result-object v0

    if-eqz v0, :lmc493

    return-object v0

    :lmc493
"""


def patch4(d): a = Text(Path(d) / 'r2/a.smali'); a.sub(HEAD, HEAD + ASK); a.save()


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); a.sub(TAG, NOTE + TAG); a.save()
    n = sorted((HERE / 'smali').glob('*.smali')); assert [q.name for q in n] == ['X96Cube493.smali'] and not (d / n[0].name).exists(); shutil.copy(n[0], d / n[0].name)

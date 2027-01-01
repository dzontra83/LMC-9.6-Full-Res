"""X96_522 on 521's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D5)        X96Light521: in the evening and indoors the dark places too (second bit, x96_dark522_off.txt), new lines for the log; start line"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
from patch016 import Smali
OLD = 'X96_521 lamps, the sun and bright windows without burnt patches'
NEW = 'X96_522 lamps in GR3 too, one even colour across a lamp, no colour stains on dark things in the evening (off, only the last: x96_dark522_off.txt); ' + OLD


def patch5(D):
    ch = {}
    with tempfile.TemporaryDirectory() as t: p = Path(t) / 'acquire.smali'; p.write_text(D.text('Lacquire;')); a = Smali(p); a.sub(OLD, NEW); a.save(); ch['acquire'] = D.take('Lacquire;', p.read_text())
    ch['X96Light521'] = D.take('LX96Light521;', (HERE / 'smali/X96Light521.smali').read_text()); return ch

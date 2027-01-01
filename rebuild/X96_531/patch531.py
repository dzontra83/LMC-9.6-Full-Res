"""X96_531 on 530's classes5, with tools/dex/pysmali.py (no apktool, no JDK).
patch5(D)        X96Base529.light is no longer private; X96Bright530 as in smali/; acquire: start line"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent
sys.path[:0] = [str(R.parent / 'tools/dex'), str(R / 'X96_467'), str(R / 'X9U_016')]
OLD = 'X96_530 rooms under lamps: bright hair is not burnt'
NEW = 'X96_531 the step of 530 for bright hair runs now; ' + OLD


def patch5(D):
    def change(c, o, n): s = D.text('L%s;' % c); assert s.count(o) == 1, (c, o, s.count(o)); D.take('L%s;' % c, s.replace(o, n))
    change('acquire', OLD, NEW)
    change('X96Base529', '.method private static light([D)D', '.method static light([D)D')
    D.take('LX96Bright530;', (HERE / 'smali/X96Bright530.smali').read_text())

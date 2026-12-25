"""X96_479. patch5(dir): classes5 of 478 as smali: X96Text478 and X96Merge478 compiled again (new text for the test; no change in their source), one note in the line of 305.
patch_lib(bytes): libx96cfa187.so of 478: the text of the merge shader, same length; its three switch lines stay"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_478')); sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch478 import LIB, PRE, SIZE, fitted, gcam_program, program
from patch467 import Text
OLD, SAME = ('X96Text478', 'X96Merge478'), ('X96Merge478$Frame', 'X96Timer475', 'X96Clean473', 'X96Keys473', 'X96Keys473$Place', 'X96Fast476', 'X96Tele477')


def shader(): return fitted('X96_479')


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_479' not in a.t; text = lambda k: (HERE / 'smali' / (k + '.smali')).read_text()
    for k in SAME: assert (d / (k + '.smali')).read_text() == text(k), k
    for k in OLD: assert (d / (k + '.smali')).read_text() != text(k); (d / (k + '.smali')).write_text(text(k))
    m = re.findall(r'"(X96_305 exact [^"\n]*)"', a.t); assert len(m) == 1 and m[0].count('X96_478 GR1: the phone tries') == 1
    a.t = a.t.replace(m[0], m[0].replace('X96_478 GR1: the phone tries', 'X96_478 / 479 GR1: the phone tries')); a.save()


def patch_lib(b):
    old, new = (fitted(k).encode('ascii') for k in ('X96_478', 'X96_479')); assert len(old) == len(new) == SIZE and b.count(old) == 1 and new[-2:] == b'\n\n' and b'\0' not in new
    i = b.index(old); assert b[i - 1] == b[i + SIZE] == 0; return b[:i] + new + b[i + SIZE:]

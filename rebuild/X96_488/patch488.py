"""X96_488. patch5(dir): classes5 of 487 as smali
  X96Wb487     new version: daylight rule instead of the light rule, 85 mm: 50 MP and DCG differ by 3 % / 2 %
  acquire      start line"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
TAG = 'X96_487 50 MP and DCG share the white balance'
NOTE = 'X96_488 also from a lamp to a dark corner, 85 mm evened out;'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert a.t.count(TAG) == 1; a.t = a.t.replace(TAG, NOTE + ' ' + TAG); a.save()
    old, new = ({f.name: f.read_text() for f in p.glob('X96Wb487*.smali')} for p in (d, HERE / 'smali')); assert old and set(old) == set(new) and old != new
    for n, t in new.items(): (d / n).write_text(t)

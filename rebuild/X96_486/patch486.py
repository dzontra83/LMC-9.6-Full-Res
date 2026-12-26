"""X96_486. patch5(dir): classes5 of 485 as smali
  dark frames  X96Dark483 (new version): GCam is told more noise for them, bursts of 8 to 11 frames get two
  acquire      start line"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
TAG = 'X96_485 dark frames for the lamps also where'
NOTE = 'X96_486 no dots in dark places beside lamps, dark frames also in bursts of 8 to 11;'


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); f = d / 'X96Dark483.smali'; new = (HERE / 'smali/X96Dark483.smali').read_text(); assert f.read_text() != new; f.write_text(new)
    assert a.t.count(TAG) == 1; a.t = a.t.replace(TAG, NOTE + ' ' + TAG); a.save()

"""X96_499, classes5 as smali: patch5(dir): start line. The fix itself is in native/str498.c."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'X96_467'))
from patch467 import Text
STR = 'lib/arm64-v8a/libx96str498.so'
TAG = 'X96_498 viewfinder of the rear lenses 1920x1440'
NOTE = 'X96_499 14 mm stripe fix no longer reads past the end of the frame (498 closed the app); '


def patch5(d): a = Text(Path(d) / 'acquire.smali'); assert 'X96_499' not in a.t; a.sub(TAG, NOTE + TAG); a.save()

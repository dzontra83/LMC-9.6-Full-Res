"""X96_497, classes5 as smali: patch5(dir)
  14 mm        acquire.rg asks X96Uw497.go first; the correction of X96_445 (libx96hl382) only when it says no
  warm light   acquire.rg calls X96Glow497.go right after the noise reduction (crg212); acquire.apply("acquire") tells X96Glow497 that the shutter was pressed
  start line"""
import shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X96_467'))
from patch467 import Text
FIN = 'lib/arm64-v8a/libx96fin497.so'
TAG = 'X96_496 highlights with a soft end'
NOTE = 'X96_497 14 mm: red and blue back where green is (as in 496: x96_uwca497_off.txt), warm light keeps its tone up to white, in the evening (as in 496: x96_glow497_off.txt); '
LDC = '''    const-string v1, "X96HL382"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-eqz v2, :cond_4
'''
ASK = '''    invoke-static/range {v3 .. v10}, LX96Uw497;->go(JIIIIII)I

    move-result v1

    if-gez v1, :cond_5

'''
NR = '''    invoke-static/range {v3 .. v10}, Lacquire;->crg212(JIIIIII)I

    move-result p0
'''
WARM = '''
    invoke-static/range {v3 .. v10}, LX96Glow497;->go(JIIIIII)V
'''
CLICK = '''    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v0

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    const-string v3, "X96_394 CLICK_ENTRY tNs="
'''
PRESS = '''    invoke-static {}, LX96Glow497;->press()V

'''


def patch5(d):
    d = Path(d); a = Text(d / 'acquire.smali'); assert 'X96_497' not in a.t
    a.sub(LDC, ASK + LDC, 'rg'); a.sub(NR, NR + WARM, 'rg'); a.sub(CLICK, PRESS + CLICK, 'apply'); a.sub(TAG, NOTE + TAG); a.save()
    s = {q.name: q for q in (HERE / 'smali').glob('*.smali')}; assert sorted(s) == ['X96Glow497.smali', 'X96Uw497.smali'] and not any((d / k).exists() for k in s)
    for k, q in s.items(): shutil.copy(q, d / k)

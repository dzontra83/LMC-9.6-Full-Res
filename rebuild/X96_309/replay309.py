"""Replay logged metering samples; state machine model, not Android runtime validation."""
import re,sys
from pathlib import Path
p=re.compile(r'^(\d+) X96 zsl exposure ns=(\d+) iso=(\d+).*aeState=(\d+)')
frames=[tuple(map(int,m.groups())) for l in Path(sys.argv[1]).read_text().splitlines() if (m:=p.match(l))]
for start,expected in [(1796935040302,False),(1796935068277,True)]:
    streak=0;prev=None
    for t,et,iso,state in frames:
        if not start-3000<=t<=start:continue
        tet=et*iso
        streak=(min(2,streak+1) if prev and t-prev[0]<=650 and 85*prev[1]<=100*tet<=115*prev[1] else 1) if state in (2,3) else 0
        prev=(t,tet)
    ready=bool(prev and 0<=start-prev[0]<=550 and streak>=2)
    assert ready==expected,(start,ready,expected)
    print(start,'immediate' if ready else 'defer', 'streak=',streak,'last sample age ms=',start-prev[0])

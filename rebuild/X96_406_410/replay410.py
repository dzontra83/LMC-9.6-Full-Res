#!/usr/bin/env python3
"""Model the guard's sample logic from x96.log; assumes a single unchanged session."""
import re,sys
from pathlib import Path
rows=[tuple(map(int,m)) for m in re.findall(r'^(\d+) X96 zsl exposure ns=(\d+) iso=(\d+).*?aeState=(\d+)',Path(sys.argv[1]).read_text(),re.M)]
click=int(sys.argv[2])
for name,states,low,high in [('409',(2,3),85,115),('410',(1,2,3),92,108)]:
 prev=None; count=0
 print(name)
 for t,et,iso,state in rows:
  if not click-3000<=t<=click+1700:continue
  p=et*iso
  if p<=0:continue
  c=int(state in states)
  if c and prev and t-prev[0]<=650 and low*prev[1]<=100*p<=high*prev[1]:
   c=min(count+1,2)
  prev=t,p;count=c
  if t>=click-800:print(t-click,iso,state,count)
  if t<=click: atclick=count==2 and click-t<=550
 print('model pass at click:',atclick)

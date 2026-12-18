import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from vm392 import *
dex=Dex(sys.argv[1])
class Device(VM):
 def call(self,mi,a):
    c,_,n=self.d.methods[mi]
    if c==V and n=='rr':return 1
    return super().call(mi,a)
def trial(enable=True,**params):
 p=Device(dex,files=['x96_far395_on.txt'] if enable else [])
 p.builder[AF]=I(4)
 p.v['ro'][0]=I(4)
 args=dict(mode=4,dist=.0006710193,et=82038,iso=50,regions=[0])
 p.steady(21,**args)
 args.update(dist=.293,lens=1,et=81074)
 args.update(params)
 p.frame(**args)
 return p
p=trial()
assert len(p.sent)==1 and p.sent[0][AF]==I(0)
assert p.sent[0][FD]==F(.0006710193)
assert p.v['af383Until']==p.now+220
assert p.builder[AF]==I(4)
assert not p.v.get('af383Shot')
p.frame(dist=.001,mode=0,delta=219,iso=50,et=81074)
assert len(p.sent)==1
p.frame(dist=.001,mode=0,delta=1,iso=50,et=81074)
assert len(p.sent)==2 and p.sent[-1][AF]==I(4) and not p.v['af383Held']
q=trial(False)
assert not q.sent and 'X96_395 FAR_JUMP' in q.log[-1]
assert 'req_regions395=[0]' in q.log[-2] and 'far395=0' in q.log[-2]
for case in [dict(trigger=1),dict(regions=[122]),dict(mode=0),dict(dist=1.2),dict(dist=.12),dict(et=5000000),dict(delta=301),dict(af=4),dict(intent=2)]:
 assert not trial(**case).sent,case
print('395 AF VM passed: bright jump, 220ms hold and release, marker absent, region logging and nine exclusion cases')

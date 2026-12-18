from vm392 import *
class Device(VM):
 def call(self,i,a):
  c,_,n=self.d.methods[i]
  if c==V and n=="rr":return 1
  if n=='on':return 1
  if c=='Lprw;':return {'a':32,'b':3064,'c':self.width,'d':self.ts,'g':[{}]}[n]
  if c=='Ljava/util/List;' and n=='get':return a[0][a[1]]
  if n=='getBuffer':return self
  if n=='getRowStride':return 8192
  if n=='remaining':return 8192*3064
  if n=='nativeOrder':return 'LE'
  if n in ('duplicate','order'):return self
  if n=='getInt':
   y,x=divmod(a[1],8192);x//=2
   assert 0<=y<3064 and 0<=x<4079 and y%2==0 and x%2==1
   self.reads+=1
   return 0xa0000000 | int(1200+300*math.sin((x+y)/self.scale))
  return super().call(i,a)
 def sample(self,dt=100,**kw):
  self.ts+=dt*1000000
  info=dict(X=F(.01),Y=F(.02),Z=F(.03),D=F(.002),Rot=1,Stamp=J(self.ts),Trigger=I(0),Mode=I(4),Af=I(2))
  info.update(kw)
  self.v.update({'sm400'+k:v for k,v in info.items()})
  self.reads=0;size=len(self.log)
  self.run(AC,'hp278',args=[{}],stop=650)
  if size==len(self.log):assert self.reads==0;return ''
  assert self.reads==1920
  return self.log[-1]
dex=Dex(sys.argv[1])
def start(enabled=1):
 p=Device(dex);p.ts=p.now*1000000;p.width=4080;p.scale=5;p.builder[AF]=I(4);p.v['ro'][0]=I(4);p.v['sm400Enabled']=enabled
 return p
def step(p,dt=100,**kw):
 held=bool(p.v.get('af383Held'))
 m,a=(0,0) if held else (4,2)
 s=p.sample(dt,Mode=I(m),Af=I(a),**kw)
 p.frame(mode=m,af=a,dist=.001,delta=dt,regions=[0])
 return s
def hold():
 p=start()
 for i in range(4):step(p)
 assert len(p.sent)==1 and p.sent[0][AF]==I(0) and p.sent[0][FD]==F(.001) and p.builder[AF]==I(4)
 return p
def released(p):
 assert len(p.sent)==2 and p.sent[-1][AF]==I(4) and not p.v['af383Held'],p.sent
p=hold();step(p);assert len(p.sent)==1
p.scale=30
print(step(p));assert len(p.sent)==1
print(step(p));released(p)
for kw in [dict(Rot=0),dict(X=F(.7)),dict(D=F(1)),dict(Trigger=I(1)),dict(Stamp=J(1))]:
 p=hold();step(p,**kw);released(p)
p=hold();p.frame(mode=0,af=0,dist=.001,delta=551);released(p)
p=hold()
for i in range(19):step(p)
assert len(p.sent)==1
step(p);released(p)
for i in range(4):step(p)
released(p)
step(p);assert len(p.sent)==3
p=start(0)
for i in range(7):step(p)
assert not p.sent
print('403 simulated hold, detail, motion, portrait, trigger, near, freshness, timeout, cooldown and off passed')
p=hold()
b=p.preview(trigger=1,mode=1)
assert b[TR]==I(1) and p.v['sm400Run']==0 and p.v['af383Until']==0
print('tap invalidation passed')
def cadence():
 p=start()
 for i in range(5):
  p.ts+=333750
  step(p,360)
  if i==2:assert not p.sent
  if i==3 and p.sent:
   p.frame(mode=0,af=0,dist=.001,delta=355,ts=p.ts+355000000)
   assert len(p.sent)==1
   p.now-=355 # step uses deltas from preceding sample
 return p
p=cadence()
assert len(p.sent)==1 and p.sent[0][AF]==I(0)
p.frame(mode=0,af=0,dist=.001,delta=550,ts=p.ts+550000000)
assert len(p.sent)==1
p.frame(mode=0,af=0,dist=.001,delta=1,ts=p.ts+551000000)
released(p)
p=start()
for i in range(4):step(p,551)
assert not p.sent and p.v['sm400Run']==1
print('403 passed 360.33375 ms cadence, 550 ms freshness and 551 ms reset')
if len(sys.argv)>2:
 dex=Dex(sys.argv[2])
 p=cadence()
 assert not p.sent and p.v['sm400Run']==1
 print('402 reproduced no engagement at identical cadence')

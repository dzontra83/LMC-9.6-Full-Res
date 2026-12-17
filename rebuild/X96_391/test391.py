import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vm391 as t
from vm391 import AC,VM,Dex,I,J,AF,TR,AB
new,old,order=map(Dex,sys.argv[1:4])
t.target=new
t.original=old
SW='x96_gfirst358_on.txt'
OFF='x96_gfirst390_off.txt'
PROBE='x96_rawprobe390_on.txt'
class Phone(VM):
    enhanced=False
    def call(self,mi,a):
        c,_,n=self.d.methods[mi]
        if c==AC and n=='flag154':
            return self.flag(a[0])
        if c==AC and n=='marker153': return int(a[0] in self.files)
        if c==AC and n=='he': return int(self.enhanced)
        if c==AC and n=='lvl225': raise LookupError('original probe gate')
        if c=='Ljava/lang/Boolean;':
            if n=='valueOf':return t.Box('Boolean',a[0])
            if n=='booleanValue':return a[0].value
        if n=='elapsedRealtimeNanos':return self.now*1000000
        return super().call(mi,a)
    def flag(self,s):
        if self.d is order:
            self.d=new
            try:return self.flag(s)
            finally:self.d=order
        return self.run(AC,'flag154',[s])
class Speed(unittest.TestCase):
    def test_cache_and_rollback(self):
        for files,expected in (([],1),([OFF],0),([SW,OFF],0),([SW],1)):
            p=Phone(new,files=files)
            for _ in range(2):self.assertEqual(p.flag(SW),expected)
    def test_camera_switch(self):
        for files in ([],[SW]):
            p=Phone(new,files=files)
            for camera in ('4','3','5','3','9',None):
                p.props['X96CAM']=camera
                self.assertEqual(p.flag(SW),int(camera=='3' or SW in files))
    def test_class6_guard(self):
        for enhanced,files,expected in [(True,[],False),(False,[OFF],False),(False,[],True)]:
            p=Phone(order,files=files)
            p.enhanced=enhanced
            ret=p.run('Lset_progress$Order;','take',args=[[]],stop=16)
            self.assertEqual(ret,None if expected else 0)
    def test_gpu_flags(self):
        for key in ('x96_gpulow235_off.txt','x96_gpusplit239_off.txt','x96_novf358_on.txt','x96_gfirst366_off.txt'):
            for files in ([],[key]):
                self.assertEqual(Phone(old,files=files).flag(key),Phone(new,files=files).flag(key))
    def test_probe(self):
        for flags in ([],['x96_diag_on.txt'],[SW],[OFF]):
            Phone(new,files=flags).run(AC,'probe213')
        with self.assertRaisesRegex(LookupError,'original probe gate'):
            Phone(new,files=[PROBE]).run(AC,'probe213')
    def test_picks(self):
        p=Phone(new)
        gen=object()
        p.props.update(X96GEN150=gen,X96BT223=J(3000000000))
        for start,stop,k in [(183,241,'FIRST'),(282,337,'LAST')]:
            p.log.clear()
            p.run(AC,'next150',start=start,stop=stop,init={0:p.props,2:gen,5:1})
            self.assertEqual(p.log,['X96_390 '+k+'_PICK_MS=7000'])
            p.run(AC,'next150',start=start,stop=stop,init={0:p.props,2:object(),5:1})
            self.assertEqual(len(p.log),1)
        p.log.clear()
        p.run(AC,'next150',start=183,stop=241,init={0:p.props,2:gen,5:2})
        self.assertFalse(p.log)
    def test_unchanged(self):
        for name in ('gpu235','retry272','accept150','apply','begin150','he','marker153'):
            self.assertEqual(old.dis(old.find(AC,name)[0]),new.dis(new.find(AC,name)[0]))
    def test_preview(self):
        p=Phone(new)
        for m in (3,4):
            b=p.preview(mode=m,ab=1)
            self.assertEqual((b[AF],b[AB]),(I(4),I(3)))
import json
rows=json.loads(Path(__file__).with_name('replay.json').read_text())
class Replay(Phone):
    def setup(self,raw,ultra,count=20,arm=True):
        self.gen=object()
        self.maps=[]
        self.q=list(raw)
        self.props.update(X96GEN150=self.gen,X96CB148=object(),X96Q=self.q,
            X96USET189=ultra,X96FIRETS189=J(ultra[0]),X96UREQ189=object(),X96M358=I(count))
        if arm and self.d is new:
            self.run(AC,'fire150',start=3243,stop=3328,init={9:self.props})
        return self
    def pick(self,ts):
        return self.run(AC,'takeInner150',args=[self.gen,ts])
    def call(self,mi,a):
        c,_,n=self.d.methods[mi]
        if n=='iterator':return list(a[0])
        if n=='hasNext':return int(bool(a[0]))
        if n=='next':return a[0].pop(0)
        if n=='containsKey':return int(a[1].value in a[0])
        if n=='remove':
            if isinstance(a[0],dict):return a[0].pop(a[1],None)
            a[0].remove(a[1]);return 1
        if n=='d':return a[0]
        if n=='map148':self.maps.append(tuple(a));return
        return super().call(mi,a)
class Burst(unittest.TestCase):
    def test_recorded(self):
        self.assertEqual(len(rows),4)
        for i,row in enumerate(rows,1):
            r,o,u=row['raw'],row['original'],row['ultra']
            baseline=Replay(old).setup(r[:20],u[:1])
            self.assertEqual([baseline.pick(x) for x in o],r[1:20]+[0])
            baseline.q.extend(r[20:])
            baseline.props['X96USET189']=u
            self.assertEqual(baseline.pick(o[-1]),r[21])
            self.assertEqual([m[1] for m in baseline.maps],row['old'])
            p=Replay(new).setup(r[:20],u[:1])
            self.assertEqual([p.pick(x) for x in o],r[1:19]+[r[0],r[19]])
            self.assertEqual(len(p.maps),20)
            self.assertFalse(p.q)
            print('Shot',i,'390 blocked at 19, 391 matched all 20 initial frames. Ultra at slot 19.')
    def test_paced(self):
        for count in [3,6,8,12,20,28]:
            p=Replay(new).setup([100],[100],count)
            for j in range(count-2):
                self.assertEqual(p.pick(20),0)
                p.q.append(101+j)
                self.assertEqual(p.pick(20),101+j)
            self.assertEqual(p.pick(50),100)
            self.assertEqual(p.pick(60),0)
            p.q.append(999)
            self.assertEqual(p.pick(60),999)
    def test_late_ultra(self):
        p=Replay(new).setup([101,102],[100],3)
        self.assertEqual(p.pick(15),101)
        self.assertEqual(p.pick(16),0)
        p.q.append(100)
        self.assertEqual(p.pick(16),100)
        self.assertEqual(p.pick(17),102)
    def test_fallback(self):
        p=Replay(new).setup([101,102],[100],3)
        self.assertEqual(p.pick(15),101)
        self.assertEqual(p.pick(16),0)
        p.now+=1550
        self.assertEqual(p.pick(16),102)
        self.assertEqual(p.pick(17),0)
    def test_legacy(self):
        for cam,arm in [('3',False),('5',True),('9',True)]:
            p=Replay(new,cam).setup([100,101,102],[100],3,arm)
            self.assertEqual([p.pick(x) for x in (1,2,110)],[101,102,100])
    def test_reset(self):
        p=Replay(new).setup([100,101,102],[100],3)
        self.assertIs(p.props['X96Order391Gen'],p.gen)
        p.run(AC,'clear150',start=4,stop=14,init={0:p.props})
        self.assertNotIn('X96Order391Gen',p.props)
        self.assertNotIn('X96Order391Left',p.props)
suite=unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(c) for c in (Burst,Speed,t.TestCamera))
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())

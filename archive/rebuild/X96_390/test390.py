import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vm390 as t
from vm390 import AC,VM,Dex,I,J,AF,TR,AB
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
        for name in ('gpu235','fire150','accept150','apply','begin150','he','marker153'):
            self.assertEqual(old.dis(old.find(AC,name)[0]),new.dis(new.find(AC,name)[0]))
    def test_preview(self):
        p=Phone(new)
        for m in (3,4):
            b=p.preview(mode=m,ab=1)
            self.assertEqual((b[AF],b[AB]),(I(4),I(3)))
suite=unittest.defaultTestLoader.loadTestsFromTestCase(Speed)
suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(t.TestCamera))
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())

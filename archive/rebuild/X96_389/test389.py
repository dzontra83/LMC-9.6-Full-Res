import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vm389 as t
from vm389 import AC,VM,Dex,I,AF,TR,AB
new,old=map(Dex,sys.argv[1:3])
t.target=new
t.original=old
PAIR='x96_pair389_on.txt'
OFF='x96_probe389_off.txt'
CONTROL='x96_keys389_on.txt'
BASE={'vivo.control.'+k:v for k,v in [('ai_highresolution',1),('ultra_highresolution',0),('is_ProRaw_on',2),('echo.mode',2)]}
CLEAN={'vivo.control.session.uiSwitch_state':0}
class Phone(VM):
    def call(self,mi,a):
        c,_,n=self.d.methods[mi]
        if c==t.C2+'CaptureRequest$Key;' and n=='<init>':
            a[0]['key']=a[1];return
        if c=='Lpic;' and n=='q':
            a[0][a[1]['key']]=getattr(a[2],"value",a[2]);return
        if c=='Lprw;' and n=='close':
            a[0].append('closed');return
        if n=='remove': return a[0].pop(a[1],None)
        if n=='size': return len(a[0])
        if c==AC and n=='on':raise AssertionError('reached legacy gate')
        return super().call(mi,a)
    def keys(self):
        b={}
        self.run(AC,'apply',start=4774 if self.d is new else 4717,stop=5168 if self.d is new else 5007,init={0:self.cam,14:b})
        return b
class Probe(unittest.TestCase):
    def test_default(self):
        self.assertEqual(Phone(new).keys(),CLEAN)
    def test_pair(self):
        for flags in ([PAIR],[PAIR,CONTROL],[PAIR,'x96_keys388_on.txt']):
            ph=Phone(new,files=flags)
            self.assertEqual(ph.keys(),CLEAN|{'vivo.control.echo.mode':2,'vivo.control.ultra_highresolution':0})
            self.assertIn('ID3 PAIR',ph.log[-1])
    def test_other_lens_pair(self):
        for cam in ('4','5','9'):
            self.assertEqual(Phone(new,cam,files=[PAIR]).keys(),Phone(old,cam).keys())
    def test_control(self):
        self.assertEqual(Phone(new,files=[CONTROL]).keys(),BASE|CLEAN)
        self.assertEqual(Phone(old).keys(),BASE|CLEAN)
    def test_rollback(self):
        for flags in ([],['x96_keys310_on.txt'],[CONTROL]):
            self.assertEqual(Phone(new,files=flags+[OFF]).keys(),Phone(old,files=flags).keys())
    def test_other_lenses(self):
        for cam in ('4','5'):
            self.assertEqual(Phone(new,cam).keys(),Phone(old,cam).keys())
    def test_no_scenery(self):
        for flags in ([],[PAIR],[CONTROL]):
            self.assertEqual(Phone(new,files=flags+['x96_keys310_on.txt']).keys(),Phone(new,files=flags).keys())
    def test_reader_and_burst(self):
        for flags in ([],[PAIR],[CONTROL],[OFF],['x96_probe387_off.txt','x96_keys387_on.txt']):
            p=Phone(new,files=flags)
            with self.assertRaisesRegex(AssertionError,'reached legacy gate'):
                p.run(AC,'apply',start=5217,init={0:'3',11:[],14:['preview','raw']})
        self.assertEqual(old.dis(old.find(AC,'fire150')[0]),new.dis(new.find(AC,'fire150')[0]))
    def test_miss(self):
        for flags in ([],[PAIR],[CONTROL],[OFF]):
            p=Phone(new,files=flags)
            frame=[]
            self.assertEqual(p.run(AC,'apply',start=2628,init={14:frame}),0)  # VM represents DEX null as 0
            self.assertEqual(frame,['closed'])
            self.assertIn('RAW50 MISS',p.log[-1])
    def test_other_miss(self):
        for cam in ('4','5'):
            frame=[]
            Phone(new,cam).run(AC,'apply',start=2628,stop=2656,init={14:frame})
            self.assertFalse(frame)
    def test_unchanged_capture_keys(self):
        def block(d):
            s=d.dis(d.find(AC,'fire150')[0])
            return [x.split(': ',1)[1] for x in s[s.index("vivo.control.ai_highresolution"):s.index("vivo.control.is_pro_mode")].splitlines()[1:]]
        self.assertEqual(block(old),block(new))
    def test_dark(self):
        for flags in ([],[PAIR],[CONTROL]):
            p=Phone(new,files=flags)
            p.live_sm=True
            p.steady(60,dist=.05681,mode=4,iso=4551,et=60000000,delta=60)
            self.assertFalse(p.sent)
            self.assertFalse(p.v.get('af383Shot'))
    def test_preview(self):
        for flags in ([],[PAIR],[CONTROL]):
            p=Phone(new,files=flags)
            for m in (3,4):
                b=p.preview(mode=m,ab=1)
                self.assertEqual((b[AF],b[AB]),(I(4),I(3)))
            for tr in (1,2):
                b=p.preview(mode=1,trigger=tr)
                self.assertEqual((b[AF],b[TR]),(I(1),I(tr)))
suite=unittest.defaultTestLoader.loadTestsFromTestCase(Probe)
suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(t.TestCamera))
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())

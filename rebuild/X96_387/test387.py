import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vm387 as t
from vm387 import AC,VM,Dex,I,AF,TR,AB
new,old=map(Dex,sys.argv[1:3])
t.target=new
t.original=old
OFF='x96_probe387_off.txt'
CONTROL='x96_keys387_on.txt'
BASE={'vivo.control.'+k:v for k,v in [('ai_highresolution',1),('ultra_highresolution',0),('is_ProRaw_on',2),('echo.mode',2)]}
CLEAN={'vivo.control.session.uiSwitch_state':0}
class Phone(VM):
    def call(self,mi,a):
        c,_,n=self.d.methods[mi]
        if c==t.C2+'CaptureRequest$Key;' and n=='<init>':
            a[0]['key']=a[1];return
        if c=='Lpic;' and n=='q':
            a[0][a[1]['key']]=a[2].value;return
        if n=='remove': return a[0].pop(a[1],None)
        if n=='size': return len(a[0])
        if c==AC and n=='on':raise AssertionError('reached legacy gate')
        return super().call(mi,a)
    def keys(self):
        b={}
        self.run(AC,'apply',start=4746 if self.d is new else 4717,stop=5108 if self.d is new else 5007,init={0:self.cam,14:b})
        return b
class Probe(unittest.TestCase):
    def test_default(self):
        self.assertEqual(Phone(new).keys(),CLEAN)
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
        for flags in ([],[CONTROL]):
            self.assertEqual(Phone(new,files=flags+['x96_keys310_on.txt']).keys(),Phone(new,files=flags).keys())
    def test_no_raw50(self):
        for flags in ([],[CONTROL]):
            p=Phone(new,files=flags)
            outs=['preview','raw']
            self.assertIs(p.run(AC,'apply',start=5157,init={0:'3',11:[],14:outs}),outs)
            self.assertEqual(outs,['preview','raw'])
            self.assertIn('no added RAW50',p.log[-1])
            p.run(AC,'fire150',start=175)
    def test_legacy_gate(self):
        for p in (Phone(new,files=[OFF]),Phone(new,'5')):
            with self.assertRaisesRegex(AssertionError,'legacy gate'):
                p.run(AC,'fire150',start=175)
            with self.assertRaisesRegex(AssertionError,'legacy gate'):
                p.run(AC,'apply',start=5157,init={0:p.cam,11:[],14:[]})
    def test_unchanged_capture_keys(self):
        def block(d):
            s=d.dis(d.find(AC,'fire150')[0])
            return [x.split(': ',1)[1] for x in s[s.index("vivo.control.ai_highresolution"):s.index("vivo.control.is_pro_mode")].splitlines()[1:]]
        self.assertEqual(block(old),block(new))
    def test_dark(self):
        for flags in ([],[CONTROL]):
            p=Phone(new,files=flags)
            p.live_sm=True
            p.steady(60,dist=.05681,mode=4,iso=4551,et=60000000,delta=60)
            self.assertFalse(p.sent)
            self.assertFalse(p.v.get('af383Shot'))
    def test_preview(self):
        for flags in ([],[CONTROL]):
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

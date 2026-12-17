import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'X96_384'))
import test384 as t
from test384 import VM,Dex,I,AF,TR,AB,FD,REG,V
new,old=map(Dex,sys.argv[1:3])
t.target=new
t.original=old
rollback=['x96_stockaf385_off.txt']
class Probe(unittest.TestCase):
    def test_preview(self):
        for mode in range(6):
            for ab in [1,3]:
                for intent in [1,5]:
                    v=VM(new)
                    b=v.preview(mode=mode,ab=ab,intent=intent)
                    self.assertEqual(b[AF],I(4 if mode==3 else mode))
                    self.assertEqual(b[AB],I(3 if mode in (3,4) else ab))
    def test_triggers(self):
        for tr in (1,2):
            b=VM(new).preview(trigger=tr,mode=1)
            self.assertEqual((b[AF],b[TR]),(I(1),I(tr)))
    def test_dark(self):
        v=VM(new)
        v.live_sm=True
        for distance in [3.4,0.000671,1.25,0.,3.4]:
            v.steady(45,et=60000000,iso=4551,delta=60,dist=distance,mode=4)
            self.assertEqual(v.v['m'],0)
            self.assertFalse(v.sent)
            self.assertFalse(v.v.get('af383Shot'))
            self.assertEqual(v.burst(),{AF:I(4),TR:I(0)})
        self.assertTrue(any(' res_regions=' in x and ' frame_ns=' in x for x in v.log))
    def test_shutter(self):
        for mode in (0,1,3,4):
            for tr in (0,1,2):
                v=VM(new,files=[t.LEGACY_MAIN,t.OFF])
                v.steady()
                self.assertEqual(v.burst(mode,tr),{AF:I(mode),TR:I(tr)})
    def test_equivalence(self):
        for camera in ('3','4','5','9'):
            a,b=VM(old,camera),VM(new,camera,rollback if camera=='3' else [])
            for v in (a,b):
                v.support([1,3])
                v.steady(6)
            self.assertEqual(a.preview(),b.preview())
            self.assertEqual(a.burst(),b.burst())
    def test_manual(self):
        v=VM(new)
        v.props['X96MANUALNS']=t.J(1000)
        b=v.preview(mode=0,ab=1)
        self.assertEqual((b[AF],b[AB]),(I(0),I(1)))
suite=unittest.defaultTestLoader.loadTestsFromTestCase(Probe)
for name in ('test_main_tap','test_untouched_regions','test_tap_failure_preserves_original'):
    suite.addTest(t.TestCamera(name))
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())

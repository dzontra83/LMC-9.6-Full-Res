"""Interpret probe fragments from compiled classes5.dex. Stub Camera2 and device services."""
import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'X96_384'))
import test384 as t
from test384 import VM,Dex,I,AF,TR,AB,FD,REG,V,AC
new,old,opens=map(Dex,sys.argv[1:4])
t.target=new
t.original=old
control='x96_id3_386.txt'
off='x96_probe386_off.txt'
class Phone(VM):
    sizes=[(4080,3064)]
    calls=0
    def call(self,mi,a):
        c,_,n=self.d.methods[mi]
        if c==AC and n=='sz':
            self.calls+=1
            assert a[1]=='2'
            return self.run(AC,'sz',start=99,stop=143,init={13:a[1],8:self.sizes})
        if n=='getWidth': return a[0][0]
        if n=='getHeight': return a[0][1]
        if n=='remove': return a[0].pop(a[1],None)
        if n=='size': return len(a[0])
        if c==AC and n=='on': raise AssertionError('Unexpected full-resolution branch')
        return super().call(mi,a)
    def route(self):
        return self.run(AC,'apply',start=978,init={14:self.cam})
    def configured(self,device):
        self.run(AC,'apply',start=4364,stop=4548,init={1:device,14:object()})
    def outputs(self,device):
        original=['preview','RAW']
        actual=self.run(AC,'apply',start=4730,init={0:device,11:[],14:original})
        assert actual is original
        assert actual==['preview','RAW']
        return self.log[-1]

class Probe(unittest.TestCase):
    def test_primary(self):
        p=Phone(new)
        p.sizes=[(4080,3064),(8192,6144)]
        self.assertEqual(p.route(),'2')
        self.assertEqual(p.calls,1)
        self.assertIn('request ID2',p.log[-1])
    def test_incompatible(self):
        for sizes in [None,[],[None],[(4080,3072),(4096,3064)],[(8192,6144)]]:
            p=Phone(new)
            p.props['X96_386_RAW2']='2'
            p.sizes=sizes
            self.assertEqual(p.route(),'3')
            self.assertIn('falling back',p.log[-1])
    def test_control_and_rollback(self):
        for flags,log in [([control],'matched control'),([off],'disabled'),([control,off],'disabled')]:
            p=Phone(new,files=flags)
            self.assertEqual(p.route(),'3')
            self.assertEqual(p.calls,0)
            self.assertIn(log,p.log[-1])
    def test_other_slots(self):
        for cam in ['0','1','2','4','5','9']:
            p=Phone(new,cam)
            self.assertEqual(p.route(),cam)
            self.assertEqual(p.calls,0)
    def test_output_list(self):
        for cam in ['2','3']:
            p=Phone(new)
            self.assertIn(cam+' outs=2 X96_386 preview test',p.outputs(cam))
    def test_report_device(self):
        for cam in ['2','3']:
            p=Phone(new)
            p.configured(cam)
            self.assertEqual(p.props['X96ID'],'3')
            self.assertIn('device='+cam,p.log[-1])
            p.frame(mode=4)
            self.assertIn('device386='+cam,p.log[-1])
    def test_phys_metadata(self):
        p=Phone(new)
        p.configured('2')
        result={'LOGICAL_MULTI_CAMERA_ACTIVE_PHYSICAL_ID':'3','LENS_FOCAL_LENGTH':11.56,
                'CONTROL_ZOOM_RATIO':1.5,'SCALER_CROP_REGION':'rect'}
        p.run(V,'trace152',[{},result])
        self.assertIn('device386=2 active386=3 focal386=11.56 zoom386=1.5 crop386=rect',p.log[-1])
    def test_probe_no_burst(self):
        for flags in ([],[control]):
            p=Phone(new,files=flags)
            p.run(AC,'fire150',start=175)
    def test_legacy_burst_reachable(self):
        for p in [Phone(new,files=[off]),Phone(new,'5')]:
            with self.assertRaisesRegex(AssertionError,'full-resolution branch'):
                p.run(AC,'fire150',start=175)
    def test_preview_settings(self):
        for flags in ([],[control]):
            p=Phone(new,files=flags)
            p.configured(p.route())
            for mode in (3,4):
                b=p.preview(mode=mode,ab=1)
                self.assertEqual((b[AF],b[AB]),(I(4),I(3)))
            p.live_sm=True
            p.steady(60,dist=.000671,mode=4,iso=4551,et=60000000,delta=60)
            self.assertFalse(p.sent)
            self.assertFalse(p.v.get('af383Shot'))
    def test_callback_ids(self):
        for mi,lines in [(26750,['62: move-result-object v10','65: check-cast v10, Ljava/lang/String;',
                               '69: move-object v12, v10','71: invoke-direct {v11, v14, v12}, Lpdn;',
                               '76: invoke-virtual {v6, v10, v11, v12}, Landroid/hardware/camera2/CameraManager;->openCamera']),
                        (33035,['206: move-result-object v12','207: check-cast v12, Ljava/lang/String;',
                               '232: move-object v15, v12','233: invoke-direct/range {v14 .. v23}, Lqy;',
                               '284: invoke-virtual {v2, v12, v0, v1}, Landroid/hardware/camera2/CameraManager;->openCamera'])]:
            dis=opens.dis(mi)
            for line in lines:self.assertIn(line,dis)
suite=unittest.defaultTestLoader.loadTestsFromTestCase(Probe)
for name in ('test_main_tap','test_untouched_regions','test_tap_failure_preserves_original'):
    suite.addTest(t.TestCamera(name))
sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())

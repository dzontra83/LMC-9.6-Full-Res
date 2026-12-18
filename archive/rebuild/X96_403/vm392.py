"""VM for DEX branch tests, adapted from test384."""
from dataclasses import dataclass
from itertools import permutations
import math
from pathlib import Path
import struct
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools/dex'))
from dex import Dex, FMT, LEN, s16, s32, uleb

AF = 'CONTROL_AF_MODE'
TR = 'CONTROL_AF_TRIGGER'
REG = 'CONTROL_AF_REGIONS'
FD = 'LENS_FOCUS_DISTANCE'
AB = 'CONTROL_AE_ANTIBANDING_MODE'
AE = 'CONTROL_AE_MODE'
INTENT = 'CONTROL_CAPTURE_INTENT'
CAP = 'CONTROL_AE_AVAILABLE_ANTIBANDING_MODES'
OFF = 'x96_afstable383_off.txt'
NO_HOLD = 'x96_afhold383_off.txt'
NO_AB = 'x96_antiflicker383_off.txt'
TELE_OFF = 'x96_tele_aflock208_off.txt'
LEGACY_MAIN = 'x96_main_aflock212_on.txt'
V = 'LX96V;'
AC = 'Lacquire;'
C2 = 'Landroid/hardware/camera2/'


@dataclass(frozen=True)
class Box:
    name: str
    value: object

    def __str__(self):
        return str(self.value)


def I(n): return Box('Integer', n) if n is not None else None
def J(n): return Box('Long', n) if n is not None else None
def F(n): return Box('Float', float(n)) if n is not None else None
def sx(n, b): return n - (1 << b) if n & (1 << (b-1)) else n
def f32(n): return struct.unpack('<f', struct.pack('<I', n & 0xffffffff))[0] if isinstance(n, int) else n
def iszero(v): return v is None or (isinstance(v, (int, float)) and v == 0)


RECT = 'Landroid/graphics/Rect;'
METER = C2 + 'params/MeteringRectangle;'
DARK_OFF = 'x96_darkfix384_off.txt'
TAP_OFF = 'x96_tap384_off.txt'
MEDIAN_OFF = 'x96_median384_off.txt'
AEREG = 'CONTROL_AE_REGIONS'


def region(x=3040,y=1239,w=374,h=374,weight=122):
    return {'rect':dict(left=x,top=y,right=x+w,bottom=y+h), 'weight':weight}


def check_type(v, desc):
    if desc == RECT: return isinstance(v,dict) and 'left' in v
    if desc == METER: return isinstance(v,dict) and 'weight' in v
    if iszero(v): return False
    if desc.startswith('Ljava/lang/') and desc.endswith(('Integer;', 'Long;', 'Float;')):
        return isinstance(v, Box) and 'Ljava/lang/' + v.name + ';' == desc
    if desc.startswith('['): return isinstance(v, list)
    if desc in ('Lpic;', 'Lprj;', C2+'CaptureRequest;', C2+'CaptureResult;', C2+'CaptureRequest$Builder;'):
        return isinstance(v, dict)
    return True


class VM:
    """Camera2 and clocks are stubs. Frame logic, builder changes and branching run from DEX."""
    def __init__(self, dex, camera='3', files=()):
        self.d = dex
        self.files = set(files)
        self.cam = camera
        self.now = 10000
        self.frames = 8
        self.props = {'X96CAM': camera, 'X96ID': camera, 'X96S': object()}
        self.builder = {AF:I(3), TR:I(0), REG:[], FD:F(0), INTENT:I(1), AB:I(3), AE:I(1)}
        self.v = {'exp152':1, 'dbg154':1, 'rl':{'a':self.builder}, 'ro':[I(3), None, [], None],
                  'rw':object(), 'rc':object(), 'pt':'vf'}
        self.sent = []
        self.log = []
        self.fail_build = False
        self.fail_rect = False
        self.live_sm = False

    def call(self, mi, args):
        d = self.d
        cls, _, name = d.methods[mi]
        a = args
        if cls == V:
            if name == 'g': return self.v
            if name == 'opt152': return 1
            if name == 'sm':
                return self.run(V, 'sm', a) if self.live_sm else None
            if name == 'rot152': return 'portrait'
            if name == 'ee': return self.run(V,'ee',a)
            return self.run(cls, name, args=a)
        if cls == AC and name == 'flag154': return int(a[0] in self.files)
        if cls == AC and name == 'lg': self.log.append(a[0]); return
        if cls == 'Lmod/add;' and name == 'setZSLFrames': return self.frames
        if name == 'getProperties': return self.props
        if name in ('elapsedRealtime', 'currentTimeMillis'): return self.now
        if name == 'equals':
            assert not iszero(a[0])
            return int(a[0] == a[1])
        if name == 'get': return a[0].get(a[1])
        if name in ('put', 'set'):
            old = a[0].get(a[1])
            a[0][a[1]] = a[2]
            return old
        if name == 'getId': return self.cam
        if name == 'getTag' or (cls == 'Lprj;' and name == 'b'): return 'vf'
        if name in ('intValue', 'longValue', 'floatValue'): return a[0].value
        if name == 'valueOf':
            return {'Ljava/lang/Integer;': I, 'Ljava/lang/Long;': J, 'Ljava/lang/Float;': F}[cls](a[0])
        if name == 'getMethod':
            assert a == [METER,'getRect',[]]
            if self.fail_rect: raise RuntimeError('injected getRect failure')
            return 'getRect'
        if name == 'invoke':
            assert a[0]=='getRect' and a[2]==[]
            return a[1]['rect'].copy()
        if cls == RECT:
            if name == '<init>':
                a[0].update(left=a[1],top=a[2],right=a[3],bottom=a[4])
                return
            if name == 'width': return a[0]['right']-a[0]['left']
            if name == 'height': return a[0]['bottom']-a[0]['top']
        if cls == METER:
            if name == '<init>':
                a[0].update(rect=a[1],weight=a[2]); return
            if name == 'getMeteringWeight': return a[0]['weight'] if isinstance(a[0],dict) else a[0]
        if cls == 'Ljava/lang/StringBuilder;':
            if name == '<init>': return
            if name == 'append':
                a[0].append(str(a[1]) if a[1] is not None else 'null')
                return a[0]
            if name == 'toString': return ''.join(a[0])
        if cls == 'Lpic;' and name == 'p':
            if self.fail_build: raise RuntimeError('injected request build failure')
            return dict(a[0]['a'])
        if cls == 'Lpmw;' and name == 'h':
            self.sent.append(a[1])
            self.v['qp'] = a[1]
            self.v['pl'] = self.v['rl']
            self.v['po'] = self.v['ro']
            self.v['qw'] = a[0]
            self.run(V, 'hc', [self.v, a[2], a[3]])
            return 1
        if name == 'deepToString': return str(a[0])
        raise AssertionError(d.mname(mi))

    def run(self, cls, name, args=(), start=0, stop=None, init=None):
        d = self.d
        mi, = d.find(cls, name)
        (regs, ins, _, tries), w = d.insns(mi)
        r = [None]*regs
        if args:
            assert ins == len(args)
            r[-ins:] = args
        for i, val in (init or {}).items(): r[i] = val
        pc, result, exc = start, None, None
        for _ in range(50000):
            if isinstance(stop,tuple) and pc in stop:return pc
            if pc == stop: return
            x = w[pc]
            op, a = x & 255, x >> 8
            u, v = a & 15, a >> 4
            b = w[pc+1] if pc+1 < len(w) else 0
            j, k = b & 255, b >> 8
            nxt = pc + LEN[FMT[op]]
            if op == 0: pass
            elif op in (1, 4, 7): r[u] = r[v]
            elif op in (0x02,0x05,0x08): r[a] = r[b]
            elif op in (10, 11, 12): r[a] = result
            elif op == 13: r[a] = exc
            elif op == 14: return
            elif op in (15, 17): return r[a]
            elif op == 0x12: r[u] = sx(v, 4)
            elif op in (0x13, 0x16): r[a] = s16(b)
            elif op in (0x14, 0x17): r[a] = s32(b | w[pc+2] << 16)
            elif op == 0x15: r[a] = b << 16
            elif op == 0x1a: r[a] = d.strings[b]
            elif op == 0x1c: r[a] = d.types[b]
            elif op == 0x1f:
                assert iszero(r[a]) or check_type(r[a], d.types[b]), (name, pc, r[a], d.types[b])
            elif op == 0x20: r[u] = int(check_type(r[v], d.types[b]))
            elif op == 0x21: r[u] = len(r[v])
            elif op == 0x22:
                assert d.types[b] in ('Ljava/util/ArrayList;','Ljava/util/concurrent/ConcurrentHashMap;','Ljava/lang/StringBuilder;',RECT,METER,C2+'CaptureRequest$Key;')
                r[a] = [] if d.types[b] in ('Ljava/lang/StringBuilder;','Ljava/util/ArrayList;') else {}
            elif op == 0x23: r[u] = [None]*r[v]
            elif op == 0x28: nxt = pc + sx(a, 8)
            elif op == 0x29: nxt = pc + s16(b)
            elif op in (0x2d, 0x2e, 0x31):
                l, h = r[j], r[k]
                if op != 0x31: l, h = f32(l), f32(h)
                if l != l or h != h: r[a] = 1 if op == 0x2e else -1
                else: r[a] = (l > h) - (l < h)
            elif 0x32 <= op <= 0x3d:
                if op < 0x38: l, h, idx = r[u], r[v], op-0x32
                else:
                    l, h, idx = r[a], 0, op-0x38
                    if not isinstance(l, (int, float)): l = int(l is not None)
                if idx in (0,1) and (isinstance(l, (dict,list)) or isinstance(h, (dict,list))):
                    ok = ((l is h) == (idx == 0))
                else:
                    ok = (l==h if idx==0 else l!=h if idx==1 else l<h if idx==2 else l>=h if idx==3 else l>h if idx==4 else l<=h)
                if ok: nxt = pc + s16(b)
            elif op in (0x44, 0x46): r[a] = r[j][r[k]]
            elif op == 0x4d: r[j][r[k]] = r[a]
            elif op in (0x52, 0x53, 0x54):
                r[u] = r[v].get(d.fields[b][2], None if op == 0x54 else 0)
            elif op in (0x59, 0x5a, 0x5b):
                r[v][d.fields[b][2]] = None if op == 0x5b and iszero(r[u]) else r[u]
            elif op == 0x62:
                r[a] = False if d.fields[b][2] == 'FALSE' else d.fields[b][2]
            elif op in (0x6e, 0x70, 0x71, 0x72):
                words = w[pc+2]
                regs_ = [(words >> (4*i)) & 15 for i in range(4)] + [u]
                try:
                    result = self.call(b, [r[i] for i in regs_[:v]])
                except RuntimeError as err:
                    assert ((self.fail_build and name=='ri') or (self.fail_rect and name=='req152')) and tries == 1
                    tp = d.code[mi] + 16 + 4*((len(w)+1)//2)
                    st, cnt, rel = struct.unpack_from('<IHH', d.b, tp)
                    assert st <= pc < st+cnt
                    n, pos = uleb(d.b, tp+8+rel)
                    if n: _, pos = uleb(d.b, pos)
                    nxt, _ = uleb(d.b, pos)
                    exc = err
            elif op == 0x76: result = self.call(b,r[w[pc+2]:w[pc+2]+a])
            elif op == 0x17: r[a]=s32(b | w[pc+2]<<16)
            elif op == 0x7b: r[u]=-r[v]
            elif op == 0x92: r[a]=r[j]*r[k]
            elif op == 0x93: r[a]=r[j]//r[k]
            elif op == 0x95: r[a]=r[j]&r[k]
            elif op == 0xa6: r[a]=f32(r[j])+f32(r[k])
            elif op == 0x7f: r[u] = -f32(r[v])
            elif op == 0x90: r[a] = r[j]+r[k]
            elif op == 0x91: r[a] = r[j]-r[k]
            elif op == 0x9e: r[a] = r[j]//r[k]
            elif op == 0xb0: r[u] += r[v]
            elif op == 0xb1: r[u] -= r[v]
            elif op == 0xda: r[a] = r[j]*sx(k,8)
            elif op == 0xdb: r[a] = r[j]//sx(k,8)
            elif op == 0x81: r[u] = r[v]
            elif op == 0x9b: r[a] = r[j]+r[k]
            elif op == 0x9c: r[a] = r[j]-r[k]
            elif op == 0x9d: r[a] = r[j]*r[k]
            elif op == 0xa7: r[a] = f32(r[j])-f32(r[k])
            elif op == 0xa8: r[a] = f32(r[j])*f32(r[k])
            elif op == 0xdf: r[a] = r[j]^sx(k,8)
            elif op == 0xd8: r[a] = r[j]+sx(k,8)
            else: raise AssertionError((name, pc, hex(op)))
            pc = nxt
        raise AssertionError('runaway ' + name)

    def frame(self, dist=1., lens=0, af=2, iso=300, et=10_000_000, delta=33, ts=None,
              mode=3, trigger=0, intent=1, regions=(), ae=2):
        self.now += delta
        req = {AF:I(mode), TR:I(trigger), REG:list(regions), INTENT:I(intent), AB:I(1)}
        res = {'LENS_STATE':I(lens), 'CONTROL_AF_STATE':I(af), 'SENSOR_EXPOSURE_TIME':J(et),
               'SENSOR_SENSITIVITY':I(iso), FD:F(dist), 'CONTROL_AE_STATE':I(ae), AF:I(mode), AB:I(1),
               'SENSOR_TIMESTAMP':J(self.now*1_000_000 if ts is None else ts)}
        self.props['X96FD'] = F(dist)
        self.run(V, 'vf', [self.v, req, res])

    def steady(self, n=3, **kwargs):
        for _ in range(n): self.frame(**kwargs)

    def burst(self, mode=4, trigger=0):
        builder = {AF:I(mode), TR:I(trigger)}
        mi, = self.d.find(AC, 'fire150')
        end = next(int(s.split(':')[0]) for s in self.d.dis(mi).splitlines()
                   if 'ImageReader;->getSurface()' in s and int(s.split(':')[0]) > 1800)
        self.run(AC, 'fire150', start=1669, stop=end, init={
            9:self.props, 10:self.props.get('X96S'), 12:builder, 14:self.cam})
        return builder

    def preview(self, trigger=0, intent=1, ae=1, ab=3, mode=4, precapture=0):
        builder = {TR:I(trigger), INTENT:I(intent), AE:I(ae), AB:I(ab), AF:I(mode), REG:[],
                   'CONTROL_AE_PRECAPTURE_TRIGGER':I(precapture)}
        self.run(V, 'pv', start=1367, init={6:builder,13:self.v,14:{'a':builder},15:'vf'})
        return builder

    def support(self, modes, camera='3', path='sz'):
        start = 44 if path == 'sz' else 58
        mi, = self.d.find(AC, path)
        stop = next(int(s.split(':')[0]) for s in self.d.dis(mi).splitlines()
                    if ('->SCALER_STREAM_CONFIGURATION_MAP:' if path == 'sz' else '->SENSOR_INFO_TIMESTAMP_SOURCE:') in s)
        c = {CAP:modes}
        self.run(AC, path, start=start, stop=stop, init={5:c,13:camera} if path == 'sz' else {1:c,10:camera})


class TestCamera(unittest.TestCase):
    def setUp(self):
        self.vm = VM(target)

    def unlocked(self, vm, **kw):
        shot = vm.burst(**kw)
        self.assertNotIn(FD, shot)
        return shot

    def locked(self, vm, distance):
        shot = vm.burst()
        self.assertEqual(shot[AF], I(0))
        self.assertEqual(shot[FD], F(distance))

    def hunting(self, vm):
        vm.steady(n=17, dist=.93)
        vm.frame(lens=1, dist=4.05)
        self.assertEqual(len(vm.sent), 1)
        self.assertEqual(vm.sent[0][AF], I(0))
        self.assertEqual(vm.sent[0][FD], F(.93))

    def tap_request(self,vm,rects=None,mode=1,tr=1,intent=1,ae_trigger=0):
        rects=[region()] if rects is None else rects
        b={AF:I(mode),TR:I(tr),INTENT:I(intent),REG:rects,AEREG:rects,
           'CONTROL_AE_PRECAPTURE_TRIGGER':I(ae_trigger)}
        vm.run(V,'req152',[b,'tap'])
        self.assertIs(b[AEREG],rects)
        self.assertEqual(b[TR],I(tr))
        return b

    def test_main_tap(self):
        vm=self.vm
        for tr in (0,1):
            for intent in (1,5):
                b=self.tap_request(vm,tr=tr,intent=intent)
                self.assertEqual(b[REG],[region(3133,1332,188,188,1000)])
                self.assertEqual(b[AEREG],[region()])
                vm.run(V,'req152',[b,'tap'])
                self.assertEqual(b[REG],[region(3133,1332,188,188,1000)])
                self.assertEqual(b[AF],I(1))
        odd=self.tap_request(vm,[region(100,200,137,185)])
        self.assertEqual(odd[REG],[region(134,246,69,93,1000)])

    def test_untouched_regions(self):
        for vm,kw in [(VM(target,c),{}) for c in ('4','5','9','1')]+[
            (VM(target,'3',[TAP_OFF]),{}),(self.vm,dict(tr=2)),
            (self.vm,dict(mode=3)),(self.vm,dict(mode=4)),(self.vm,dict(mode=0)),
            (self.vm,dict(intent=2)),(self.vm,dict(ae_trigger=1)),
            (self.vm,dict(rects=[region(weight=0)])),
            (self.vm,dict(rects=[region(w=95)])),(self.vm,dict(rects=[region(h=95)])),
            (self.vm,dict(rects=[region(),region()])),(self.vm,dict(rects=[]))]:
            b=self.tap_request(vm,**kw)
            self.assertIs(b[REG],b[AEREG])
        self.vm.props['X96MANUALNS']=J(1000)
        b=self.tap_request(self.vm)
        self.assertIs(b[REG],b[AEREG])

    def test_tap_failure_preserves_original(self):
        vm=self.vm
        vm.fail_rect=True
        b=self.tap_request(vm)
        self.assertEqual(b[REG],[region()])
        self.assertFalse(any('X96_384 TAP' in l for l in vm.log))


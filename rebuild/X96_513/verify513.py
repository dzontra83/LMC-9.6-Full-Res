"""Host check for X96_513, made from that of X96_512 (all of it with x96_200raw513_off.txt, so 512's way is still what it was), and raw frames: the phone model of ../X96_505/verify505.py, with a camera that also has vivo's 200 MP mode, as RawR's notes and the project's own app P29 describe it: the keys on every request, the decision frame into the
small YUV stream (ISO 500 at most: full size; the choice stays), first picture 1.25 s after the burst, 0.6 s for each further one, small pictures in the corner of the large buffer when it did not choose the full mode.
From 512: other memory limits. From 511: up to 6 frames in dim light by the free memory, a longer shutter when nothing moves, the time the app stood frozen does not count, the detail step on the finished picture, the tile 200MP, and the test of the camera (only with its file). From 510: the frames get more light when the viewfinder shows room for it, and GCam is told the planned one (the steps on the pixels themselves are tested in a JVM: java/test). From 509: which merge a photo gets, GCam's settings of a photo as the bytes in its memory (with the library he uses, whose bento_enabled_set always writes 1, and with the one of the app), the noise GCam is told, the name of the file.
python3 verify513.py SMALI5_507 SMALI5_513 GCAM_SMALI...        (java Asm d classes5.dex DIR; GCAM_SMALI: classes2, classes, classes3, classes4 as smali)"""
import math, random, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_505'))
from verify505 import *
import verify500 as V5, smalivm
B = 'LX96Big508;->'; OBJ = 'Ljava/lang/Object;'; AP = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'; W, H = 16320, {'3': 12256, '5': 12288}
OFF, ZERO, LIGHT = 'x96_200mp508_off.txt', 'x96_200merge0_on.txt', 'x96_200light510_off.txt'; THREE, MANY, SHUTTER, TEST = 'x96_200frames511_off.txt', 'x96_200more_on.txt', 'x96_200shutter511_off.txt', 'x96_200probe_on.txt'; RD, YU, SURF = 'Landroid/media/ImageReader;', 'Lyuv;', 'Lsurf;'; DEV = 'Landroid/hardware/camera2/CameraDevice;'; ABI = 'Ljava/nio/ByteBuffer;'; IMG = 'Lcom/google/googlex/gcam/InterleavedImageU8;'
VIEW = {'vivo.control.ultra_highresolution': 1, 'vivo.control.is_ProRaw_on': 2, 'vivo.control.echo.mode': 2, 'vivo.control.scenery.subfunction': 5, 'vivo.control.session.uiSwitch_state': 2}
PRO = {'vivo.control.is_pro_mode': 1, 'vivo.control.camera_scenery_pro': 1, 'com.vivo.current_ui_module': 74}
STILL = dict(VIEW, **PRO, **{'vivo.control.onlyDng': 1, 'vivo.control.isCapture': 0, 'vivo.control.sensorMode': 0, 'vivo.control.isUpscale': 1, 'vivo.control.isPAPNeeded': 1}); IDS = ['vivo.control.requestId', 'vivo.control.frameFlag', 'vivo.control.globalCaptureId']
num = lambda x: getattr(x, 'v', x); RES = 'Landroid/hardware/camera2/CaptureResult;'
BARE = {'COLOR_CORRECTION_GAINS': lambda s: 'zeros', 'COLOR_CORRECTION_TRANSFORM': lambda s: 'zeros', 'STATISTICS_LENS_SHADING_CORRECTION_MAP': lambda s: None, 'SENSOR_DYNAMIC_BLACK_LEVEL': lambda s: s.arr('F', [0] * 4),
        'CONTROL_POST_RAW_SENSITIVITY_BOOST': lambda s: Box('Integer', 0), 'SENSOR_NOISE_PROFILE': lambda s: s.arr('L', [Obj('Landroid/util/Pair;', first=Box('Double', 0.), second=Box('Double', 0.))] * 4)}


RAWOFF, FORCE = 'x96_200raw513_off.txt', 'vivo.control.forceSensorMode'
def big(d, gcam):
    K = day(d, gcam)

    class Z(K):
        def __init__(s, lens='3', keep=None, reason=0, free=3000, files=(), mode='0', he=0, raw=False, nolib=False, **k):
            s.store, s.reason, s.free_, s.faults2, s.toast_, s.prefs = keep if keep is not None else {}, reason, free, [], [], []; s.big_ = False; s.full = False; s.first, s.each, s.choice = 1250, 600, 600; s.deaf_ = s.nodec = s.small_ = 0; s.lost_ = set(); s.never = False; s.done_ = []; s.lift, s.byte, s.always, s.restarts = [], {}, True, 0; s.star_, s.rim_, s.ronly, s.leveled, s.filled, s.looks, s.honest = 1.45, 0, 0, [], 0, 0, True; s.fine, s.testing, s.table, s.pieces, s.entries, s.tabled = [], False, None, [], [], []; s.cells_ = lambda keys, own, params: False; s.owns, s.refuse = [], (); s.need_both = False; s.reject_both = False; s.lag = 0; s.losing = {}; s.sentbig = []; s.discard = 0
            s.raw_, s.nolib, s.sorted_, s.unsortable, s.since, s.fell, s.seen_ = raw, nolib, [], (), 0, 0, 1; super().__init__(lens=lens, files=tuple(files) + (() if raw else (RAWOFF,)), **k); s.pref.update(quick_save=mode) if mode != '' else s.pref.pop('quick_save'); s.big_ = True; s.p['X96_388_device'] = lens; s.p['X96CAM'] = lens; s.p['X96ID'] = '5' if lens == '9' else lens
            for c in [c for c in s.m if c.startswith(('LX96Big508', 'LX96Cell513')) and '<clinit>' in c]: s.call(c)
            s.toasts.clear(); s.static[B + 'mode:I'] = 0
        def b(s, name, *a): k = [k for k in s.m if k.startswith(B + name + '(')]; assert len(k) == 1, (name, k); return s.call(k[0], *a)
        def on(s): return bool(s.b('mode'))
        def reader200(s, h): return Obj(RD, w=W, h=h, f=32, n=4)
        def opened(s):
            """GCam opens the camera: its own readers, our streams, the first request, the session"""
            s.p['X96_388_device'] = s.lens; h = 3064 if s.lens == '3' else 3072; s.small = Obj(RD, w=4080, h=h, f=32, n=20)
            if B + 'seen(Ljava/lang/Object;)V' in s.m: s.b('seen', Obj(RD, w=1440, h=1080, f=34, n=4)); s.b('seen', s.small)
            o = s.call(AP, s.new('Lacquire;'), Obj(DEV, id=s.lens), s.lst([Obj('Lout;', r='preview'), Obj('Lout;', r='small')])); s.streams = o; s.reader.clear()
            q = Obj('Lpic;', a=Obj('Landroid/hardware/camera2/CaptureRequest$Builder;', keys={'CONTROL_CAPTURE_INTENT': Box('Integer', 1)}, tg=[]), keys={}); s.p['X96T'] = Box('Long', 1); s.call(AP, s.new('Lacquire;'), Obj(DEV, id=s.lens), q); s.p.pop('X96T'); s.first_ = q
            r = s.p.get('X96R'); s.newsession(); s.p['X96R'] = r; s.b('ready', s.ses) if B + 'ready(Ljava/lang/Object;)V' in s.m else 0; s.p['X96_388_device'] = s.lens; s.viewfinder(); s.advance(900); return s
        # ---- Android
        def isa(s, x, t, cast):
            c = getattr(x, 'cls', '')
            if c == YU and t == RD or c == 'Lprwx;' and t == 'Lprw;' or c == 'Lprvx;' and t == 'Lprv;' or t == 'Ljava/util/Queue;' and 'Queue' in c: return True
            if t == 'Landroid/hardware/camera2/CaptureRequest;' and c == t: return True
            return super().isa(x, t, cast)
        def sget(s, ref):
            if ref.startswith('Landroid/hardware/camera2/CameraCharacteristics;'): return ref.split('->')[1].split(':')[0]
            return super().sget(ref)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            c = getattr(v[0], 'cls', '') if v else ''
            if cls == 'LX96Key;' or name == 'gate' and cls == 'Lacquire;': return 'ok'
            if cls == 'Lmod/add;' and name == 'onRestart': s.restarts += 1; return 0
            if cls == 'Lmod/lens/LensValue;' and name == 'CurrentLensID': return s.lens
            if cls == 'LX96Lift154;' and name == 'apply': s.lift.append(tuple(v)); return 1
            if cls == 'LX96Cell513;' and name == 'lib': return int(not s.nolib)
            if cls == 'LX96Cell513;' and name == 'sort': s.sorted_.append((v[0].f['img'].f['ts'], v[2], v[3])); s.t += 500; return None if len(s.sorted_) in s.unsortable else 'raw cells of 4 x 4, put in order in 500 ms'
            if cls == 'LX96Big511;' and name == 'go': s.fine.append(tuple(v)); return 'detail'
            if c == 'Lzip;': s.entries.append(v[1].f.get('n') if name == 'putNextEntry' else name); return
            if cls == 'Ljava/util/zip/ZipEntry;' and name == '<init>': v[0].f['n'] = v[1]; return
            if cls == 'LX96Big508;' and name == 'light': return 'darkest and noise'          # 400000 pixels: checked in a JVM
            if cls == 'LX96Big508;' and name == 'brightest': s.looks += 1; s.look_ = (v[1], v[2], v[3], round(smalivm.b2d(v[4]), 3), round(smalivm.b2d(v[5]), 3)); return smalivm.d2b(s.star_)
            if cls == 'LX96Big508;' and name == 'rim': return s.rim_
            if cls == 'LX96Big508;' and name == 'full': return 1023
            if cls == 'LX96Big508;' and name == 'fill': s.filled += 1; return
            if cls == 'LX96Big508;' and name == 'level': assert not s.ronly, 'written to a read-only frame'; s.leveled.append((round(smalivm.b2d(v[3]), 3), v[4], v[1], v[2])); assert (round(smalivm.b2d(v[5]), 3), round(smalivm.b2d(v[6]), 3), v[7]) == (2.376, 1.555, 1023), v; return s.arr('J', [12, 874])
            if c == 'Lprwx;' and name in 'abcdg': return {'a': v[0].f['a'], 'b': v[0].f['b'], 'c': v[0].f['w'], 'd': 5, 'g': 0}[name] or s.lst([Obj('Lprvx;', img=Obj('Lvf;'))])
            if c == 'Landroid/hardware/camera2/params/RggbChannelVector;' or cls == 'Landroid/hardware/camera2/params/RggbChannelVector;': return smalivm.f2b({'getRed': 2.376, 'getBlue': 1.555, 'getGreenEven': 1.}[name])
            if cls.endswith('GcamModuleJNI;') and name.startswith('ShotParams_'):                              # as the library does it: 0x32af5ec, 0x32af894, 0x32af89c, 0x32af8b8, 0x32af8d4
                if name == 'ShotParams_cyclops_use_psl_for_base_frame_get': return s.byte.get(v[0] + 0x1e1, 0)
                s.byte[v[0] + {'merge_method_override': 0x140, 'bento_enabled': 0x1e2, 'bento_use_separable_merge': 0x1e3, 'bento_force_apply': 0x1e4}[name[11:-4]]] = 1 if s.always and 'enabled' in name else v[2]; return
            if cls.endswith('GcamModuleJNI;') and name.startswith('InterleavedReadViewU8_'): return dict(zip(('data', 'width', 'height', 'x_stride', 'y_stride', 'c_stride', 'channels'), s.pic_))[name.split('U8_')[1]]
            if cls.endswith('GcamModuleJNI;') and name.startswith('Interleaved'): return 5
            if cls == IMG: return 5
            if c == 'Lpic;' and name == 'q': v[0].f['keys'][jstr(v[1])] = v[2]; return
            if cls == 'Lpic;' and name == '<init>': v[0].f['a'] = v[1]; return
            if cls == 'Lpng;' and name == 'g': return s.lst([Obj('Lprvx;', img=v[0].f['g'])])
            if c == 'Lprvx;': return Obj(ABI, img=v[0].f['img']) if name == 'getBuffer' else 2 * W if v[0].f['img'].f.get('big') else 16384
            if c == ABI:
                i = v[0].f.get('img')
                if name in ('duplicate', 'order', 'clear', 'limit', 'slice', 'asShortBuffer'): return v[0]
                if name == 'isReadOnly': return s.ronly
                if name == 'capacity': return 2 * W * H[s.lens]
                if name == 'getShort': y, x = divmod(v[1], 2 * W); x //= 2; assert 0 <= y < H[s.lens] and x < W; return s.pixel(i.f['big'], x, y)
            if cls == 'Ljava/lang/Math;' and name == 'abs' and params == ['D']: return smalivm.d2b(abs(smalivm.b2d(v[0])))
            if cls == 'Ljava/lang/Math;' and name == 'round' and params == ['D']: return math.floor(smalivm.b2d(v[0]) + .5)
            if cls == 'Ljava/lang/Class;' and name == 'forName' and v[0] == 'x96zoom': raise JThrow('Ljava/lang/ClassNotFoundException;', v[0])
            if c == 'Ljava/util/HashSet;' and name == 'add': d = v[0].f['d']; new = v[1] not in d; new and d.append(v[1]); return int(new)
            if cls == 'Ljava/util/HashSet;' and name == '<init>': v[0].f['d'] = []; return
            return super().invoke(kind, cls, sig, name, params, ret, v)
        @staticmethod
        def pixel(kind, x, y):
            v = 64 + (((240, 420), (420, 180))[y & 1][x & 1]) + (x * 31 + y * 17) % 9
            return v if kind == 'full' or kind == 'corner' and x < 4080 and y < 3064 else 0
        def android(s, c, name, params, ret, v, sig):
            k = c.split('/')[-1] + '.' + name; o = v[0] if v else None; oc = getattr(o, 'cls', '')
            if k == 'Handler.<init>': o.f['looper'] = v[1].f.get('n', 'main') if len(v) > 1 and v[1] else 'main'; return
            if k in ('Handler.post', 'Handler.postDelayed') and getattr(v[1], 'cls', '').startswith(('LX96Big508', 'LX96Cell513')): s.later(o, v[1], v[2] if len(v) > 2 else 0); return 1
            if c == 'java/io/File' and name in ('getName', 'getPath', 'length'): return 80 << 20 if name == 'length' else o.f['n']
            if k == 'Byte.valueOf': return Box('Byte', v[0])
            if k == 'Field.get' and not v[1]: return next(y for x, y in s.static.items() if x.startswith('%s->%s:' % (o.f['c'], o.f['n'])))
            if k == 'Field.setLong': v[1].f[o.f['n']] = v[2]; return
            if k == 'HandlerThread.<init>': o.f['n'] = v[1]; return
            if k == 'HandlerThread.getLooper': return s.looper_obj(o.f['n'])
            if k == 'HandlerThread.start' or k == 'Thread.start' and 'n' in o.f: return
            if oc == 'Landroid/app/Application;' and name == 'getSharedPreferences': return Obj('Lkeep;')
            if oc == 'Landroid/app/Application;' and name == 'getSystemService': return Obj('L%ssrv;' % v[1])
            if oc == 'Landroid/app/Application;' and name == 'getPackageName': return 'x'
            if oc == 'Lkeep;':
                if name in ('getInt', 'getString', 'getBoolean'): return s.store.get(v[1], v[2])
                if name == 'edit': return Obj('Lkeeped;', d_={})
            if oc == 'Lkeeped;':
                if name.startswith('put'): o.f['d_'][v[1]] = v[2]; return o
                if name in ('commit', 'apply'): s.store.update(o.f['d_']); return 1
            if oc == 'Lactivitysrv;': return s.lst([Obj('Lexit;')] if s.reason else [])
            if oc == 'Lexit;': return s.reason
            if oc == 'Lcamerasrv;': return Obj('Lchars;')
            if oc == 'Lchars;' and isinstance(v[1], Obj): s.tabled.append(v[1].f['msg']); return s.table and s.arr('I', s.table)
            if oc == 'Lchars;': return Obj('Landroid/util/Range;', r=(50, 12800)) if v[1] == 'SENSOR_INFO_SENSITIVITY_RANGE' else s.arr('L', [Obj('Landroid/util/Range;', r=x) for x in ((15, 15), (5, 30), (7, 30), (30, 30))])
            if c == 'android/util/Range': return Box('Integer', o.f['r'][name == 'getUpper'])
            if k in ('CaptureResult$Key.<init>', 'CameraCharacteristics$Key.<init>'): o.f['msg'] = v[1]; return
            if k == 'Field.getLong': return next(y for x, y in s.static.items() if x.startswith('%s->%s:' % (o.f['c'], o.f['n'])))
            if k == 'SessionConfiguration.<init>': o.f.update(l=v[2], cb=v[4], p={}); return
            if k == 'OutputConfiguration.<init>': o.f['s'] = v[1]; return
            if k == 'SessionConfiguration.setSessionParameters': o.f['p'] = {a: getattr(num(x), 'a', num(x)) for a, x in v[1].f['keys'].items()}; return
            if k == 'CameraDevice.createCaptureSession':
                s.owns.append(dict(params=v[1].f['p'], streams=[x.f['s'].cls for x in v[1].f['l'].f['d']], at=round(s.t))); n = len(s.owns); s.r_ = next(x.f['s'].f['of'] for x in v[1].f['l'].f['d'] if x.f['s'].cls == SURF); cb = v[1].f['cb']; s.rep = None; s.calls.append((round(s.t), 'own session', n))
                bad = n - 1 in s.refuse; s.at(300, lambda: n == len(s.owns) and s.call(cb.cls + ('->onConfigureFailed(%s)V' if bad else '->onConfigured(%s)V') % SES, cb, Obj(SES, closed=0, end=0, own=n))); return
            if k == 'ImageReader.newInstance': r = Obj(RD, w=v[0], h=v[1], f=v[2], n=v[3]); return r
            if oc in (RD, YU) and c == 'android/media/ImageReader':
                if name in ('getWidth', 'getHeight', 'getImageFormat'): return o.f.get({'getWidth': 'w', 'getHeight': 'h', 'getImageFormat': 'f'}[name], 0)
                if name == 'getSurface': return o.f.setdefault('surf', Obj('Lysurf;' if oc == YU or o.f.get('w') == 320 else SURF, of=o))
                if name == 'setOnImageAvailableListener': o.f['listen'] = v[1]; return
                if name == 'acquireLatestImage': return None
                if name == 'discardFreeBuffers': s.discard += 1; return
            if c == 'android/hardware/camera2/CaptureRequest$Builder' and name == 'set' and v[2] == 0 and isinstance(v[2], int): o.f['keys'].pop(jstr(v[1]), None); return          # null: the key goes
            if c == 'android/hardware/camera2/CaptureRequest$Builder':
                if name == 'removeTarget': o.f['tg'] = [x for x in o.f['tg'] if x is not v[1]]; return
                if name == 'addTarget': o.f['tg'] += [] if any(x is v[1] for x in o.f['tg']) else [v[1]]; return
                if name == 'build': q = super().android(c, name, params, ret, v, sig); q.f['tg'] = list(o.f['tg']); return q
            if c == 'android/media/Image' and 'big' in o.f:
                if name == 'getWidth': return W
                if name == 'getHeight': return H[s.lens]
                if name == 'getPlanes': return s.arr('L', [Obj('Lprvx;', img=o)])
                if name == 'close': assert o.f['open'], 'closed twice'
            if c == 'android/media/Image$Plane' and oc == 'Lprvx;': return Obj(ABI, img=o.f['img']) if name == 'getBuffer' else 2 * W
            if s.testing and k in ('CaptureResult.get', 'TotalCaptureResult.get') and v[1].f['msg'] == 'LENS_FOCUS_DISTANCE': return Box('Float', smalivm.f2b(1.5))
            if k in ('CaptureResult.get', 'TotalCaptureResult.get') and v[1].f['msg'] == 'vcf.parameter.seamlessMode': return Box('Integer', o.f.get('seam', 0))
            if k in ('CaptureResult.get', 'TotalCaptureResult.get') and o.f.get('seam') and v[1].f['msg'] in BARE: return BARE[v[1].f['msg']](s)                  # a 200 MP frame has no white balance and no black level
            if k == 'BufferedReader.<init>' and 'meminfo' in str(getattr(v[1], 'f', {}).get('n')): o.f['l'] = ['MemTotal: 1 kB', 'MemAvailable:   %d kB' % (s.free_ * 1024), 'SwapFree:   %d kB' % (4000 * 1024)]; return
            if k == 'Toast.makeText': s.toast_.append((round(s.t), v[1]))
            if k == 'BitmapFactory.decodeFile': v[1].f['outWidth'], v[1].f['outHeight'] = s.jpg_; return
            if k == 'CameraDevice.getId': return o.f.get('id', s.lens)
            if k == 'Queue.poll': return o.f['d'].pop(0) if o.f['d'] else None
            return super().android(c, name, params, ret, v, sig)
        # ---- the camera in its 200 MP session
        def session(s, name, o, v):
            if name == 'getDevice': return Obj(DEV, id=s.lens)
            if 'own' in o.f:
                if o.f['own'] != len(s.owns): raise JThrow('Ljava/lang/IllegalStateException;', 'session closed')
                assert name == 'captureBurst', name; l, cb = v[1].f['d'], v[2]; keys = lambda q: {a: num(x) for a, x in q.f['keys'].items()}; s.owns[-1]['stills'] = [keys(q) for q in l]; k = o.f['own']; t0 = s.t
                assert all(len(q.f['tg']) == 1 and q.f['tg'][0] is s.r_.f['surf'] for q in l)
                for i, q in enumerate(l):
                    def out(q=q, i=i):
                        if k != len(s.owns) or s.never: return
                        ts = int((t0 + 300 + 143 * i) * 1e6); f = keys(q); r = s.tcr(ts, i, f['SENSOR_EXPOSURE_TIME'], f['SENSOR_SENSITIVITY'], 'S'); r.f['seam'] = 1; s.call(cb.cls + '->onCaptureCompleted(%s%s%s)V' % (SES, REQ, TCR), cb, o, q, r)
                        m = Obj('Landroid/media/Image;', ts=ts, open=1, big='full'); m.f['cells'] = 4 if s.cells_(f, True, s.owns[-1]['params']) else 1; s.simg.append(m); s.reader.append(m); c = s.r_.f['listen']; s.call(c.cls + '->onImageAvailable(Landroid/media/ImageReader;)V', c, s.r_)
                    s.at(500 + 150 * i, out)
                return 1
            if name == 'captureBurst' and s.reject_both and len({id(x) for q in v[1].f['d'] for x in q.f.get('tg', [])}) > 1: raise JThrow('Ljava/lang/IllegalArgumentException;', 'surface not in session')
            return super().session(name, o, v)
        def submit(s, reqs, cb, h, rep=False):
            k = s.kind(reqs[0]) if reqs else ''
            if not (s.big_ and k in 'SD' and s.on() and s.lens in '35'): return super().submit(reqs, cb, h, rep)
            t0, ses = s.t, s.ses; keys = lambda q: {a: num(x) for a, x in q.f['keys'].items()}
            if s.static.get(B + 'raw:Z', 0): return s.rawburst(reqs, cb, h, k, keys)
            if k == 'D':
                q = reqs[0]; f = keys(q); s.rep = (q, cb, h); s.calls.append((round(s.t), 'decision', rep)); want = dict(VIEW, **PRO); miss = {a: b for a, b in want.items() if f.get(a) != b}
                if miss or f.get('CONTROL_AE_MODE') != 0 or [x.cls for x in q.f['tg']] != ['Lysurf;'] or 'vivo.control.ai_highresolution' in f: s.faults2.append('decision frame: %s' % (miss or f))
                if s.nodec: return
                def look(first=True):
                    if s.gone(ses) or not s.rep or s.rep[0] is not q: return
                    s.full = not s.small_ and f['SENSOR_SENSITIVITY'] <= 500; r = s.tcr(int(s.t * 1e6), 7, f['SENSOR_EXPOSURE_TIME'], f['SENSOR_SENSITIVITY'], 'D'); r.f['seam'] = 768; s.onh(h, lambda: s.call(cb.cls + '->onCaptureCompleted(%s%s%s)V' % (SES, REQ, TCR), cb, ses, q, r)); s.at(33, lambda: look(False))
                s.at(s.choice, look); return
            both = [sum(x is s.small.f.get('surf') for x in q.f['tg']) for q in reqs]; s.sentbig.append((round(s.t), len(reqs), both[0], [keys(q) for q in reqs])); s.calls.append((round(s.t), '200 MP', len(reqs)))
            if s.rep: s.faults2.append('something repeats during the burst')
            ids = []
            for q in reqs:
                f = keys(q); miss = {a: b for a, b in STILL.items() if f.get(a) != b}; bad = [a for a in ('vivo.control.ai_highresolution', 'vivo.control.forceSensorMode') if a in f]; ids += [f.get(a) for a in IDS]
                if s.testing: miss = bad = 0
                if s.testing: continue
                if miss or bad or f.get(IDS[0]) != f.get(IDS[1]) or f.get(IDS[2]) != f.get(IDS[0], 0) + 5: s.faults2.append('still: %s %s' % (miss, bad))
                if not any(x is s.p['X96R'].f.get('surf') for x in q.f['tg']): s.faults2.append('still without our stream')
            if not s.testing and len(set(ids)) != 2 * len(reqs): s.faults2.append('numbers of the stills are not their own')
            if s.never or s.need_both and not both[0]: return
            full = (s.full or s.testing and 'vivo.control.forceSensorMode' in keys(reqs[0])) and not s.small_
            for i, q in enumerate(reqs):
                s.nS += 1; begun = s.t + 700 + 133 * i
                if cb.cls + '->onCaptureStarted(%s%sJJ)V' % (SES, REQ) in s.m: s.at(begun - s.t + 5, lambda q=q, b=begun, n=200 + i: s.gone(ses) or (s.exposed.append(b + num(q.f['keys']['SENSOR_EXPOSURE_TIME']) / 1e6), s.call(cb.cls + '->onCaptureStarted(%s%sJJ)V' % (SES, REQ), cb, ses, q, int(b * 1e6), n)))
                if s.nS in s.losing: s.at(s.first + s.each * i, lambda q=q, n=200 + i, u=s.small.f.get('surf') if s.losing[s.nS] == 'small' else s.p['X96R'].f['surf']: s.call(cb.cls + '->onCaptureBufferLost(%s%sLandroid/view/Surface;J)V' % (SES, REQ), cb, ses, q, u, n))
                if s.nS in s.lost_ or s.losing.get(s.nS) == 'ours': continue
                def out(q=q, ts=int(begun * 1e6), n=200 + i):
                    if s.gone(ses): return
                    f = keys(q); r = s.tcr(ts, n, f['SENSOR_EXPOSURE_TIME'] if s.honest else s.own_et, f['SENSOR_SENSITIVITY'], 'S'); r.f['seam'] = 768 if full else 259
                    def result(): s.live.append((ts, q)); s.call(cb.cls + '->onCaptureCompleted(%s%s%s)V' % (SES, REQ, TCR), cb, ses, q, r)
                    if not s.lag: result()
                    m = Obj('Landroid/media/Image;', ts=ts, open=1, big='full' if full else 'corner'); m.f['cells'] = 4 if s.cells_(keys(q), False, {}) else 1; s.simg.append(m); s.reader.append(m); s.arrived.append(s.t); s.call('Lacquire;->onImageAvailable(Landroid/media/ImageReader;)V', s.listener, s.p['X96R'])
                    if s.lag: s.at(s.lag, lambda: s.gone(ses) or result())
                s.at(s.first + s.each * i, out)
        def rawburst(s, reqs, cb, h, k, keys):
            """what the test app showed on 29 Dec: 3 cells within a second when no vivo key is anywhere but the sensor mode on the still; more than 3, or a second burst before the viewfinder ran again: the camera service falls over"""
            t0, ses, both = s.t, s.ses, [sum(x is s.small.f.get('surf') for x in q.f['tg']) for q in reqs]; s.sentbig.append((round(s.t), len(reqs), both[0], [keys(q) for q in reqs])); s.calls.append((round(s.t), '200 MP raw', len(reqs)))
            if k == 'D': s.faults2.append('decision frame'); return
            for q in reqs:
                f = keys(q); v = {a: getattr(x, 'a', x) for a, x in f.items() if 'vivo' in a and x is not None}
                if v != {FORCE: [0]}: s.faults2.append('keys of a raw still: %s' % v)
                if [x is s.p['X96R'].f.get('surf') for x in q.f['tg']] != [True]: s.faults2.append('a raw still goes to our stream only')
                if f.get('CONTROL_AE_MODE') != 0: s.faults2.append('a raw still with the camera\'s own exposure')
            if s.rep: s.faults2.append('something repeats during the burst')
            if len(reqs) > 3 or s.since == s.seen_: s.fell += 1; s.faults2.append('the camera service falls over'); return
            s.since = s.seen_
            if s.never: return
            for i, q in enumerate(reqs):
                s.nS += 1; begun = t0 + 400 + 133 * i
                if cb.cls + '->onCaptureStarted(%s%sJJ)V' % (SES, REQ) in s.m: s.at(begun - s.t + 5, lambda q=q, b=begun, n=200 + i: s.gone(ses) or (s.exposed.append(b), s.call(cb.cls + '->onCaptureStarted(%s%sJJ)V' % (SES, REQ), cb, ses, q, int(b * 1e6), n)))
                if s.nS in s.lost_: continue
                def out(q=q, ts=int(begun * 1e6), n=200 + i):
                    if s.gone(ses): return
                    f = keys(q); r = s.tcr(ts, n, f['SENSOR_EXPOSURE_TIME'], f['SENSOR_SENSITIVITY'], 'S'); r.f['seam'] = 1; s.live.append((ts, q)); s.call(cb.cls + '->onCaptureCompleted(%s%s%s)V' % (SES, REQ, TCR), cb, ses, q, r)
                    m = Obj('Landroid/media/Image;', ts=ts, open=1, big='full'); m.f['cells'] = 4; s.simg.append(m); s.reader.append(m); s.arrived.append(s.t); s.call('Lacquire;->onImageAvailable(Landroid/media/ImageReader;)V', s.listener, s.p['X96R'])
                s.at(600 + 143 * i, out)
        def photo200(s, he=0, vf=(29999993, 640), plan=None, wait=9000, **k):
            """a photo as GCam takes it, with the real way of the frames into the library: held until GCam has merged, then the picture, then the JPEG"""
            s.he_ = he; s.t0_ = s.t; s.p['X96VET'], s.p['X96VISO'] = Box('Long', vf[0]), Box('Integer', vf[1]); assert not s.b('busy'); s.byte = {7 + 0x1e2: 1, 7 + 0x1e3: 1, 7 + 0x1e4: 1}; s.b('merge', Obj(SHOT, a=7)); n = len(s.lines); m = len(s.toast_); c = len(s.calls); s.p['X96VET'], s.p['X96VISO'] = Box('Long', vf[0]), Box('Integer', vf[1]); s.sentbig = []; s.exposed = []; s.lift, s.discard = [], 0; r = s.photo(he=he, plan=plan or ([(29999993, 640)] * (3 if he else 2)), vf=vf, zsl=s.b('few', 15), limit=wait, hang=wait, **k)
            r['big'] = s.sentbig; r['log'] = s.lines[n:]; r['say'] = [(t - s.t0_, x) for t, x in s.toast_[m:]]; r['did'] = [(t - round(s.t0_), a, b) for t, a, b in s.calls[c:]]; return r
        def gcam_(s, r, ok=True, size=None, wait=9000):
            """GCam's side after the frames: wrapped, merged and let go, the picture, the JPEG"""
            fr = [s.call('Lacquire;->mg160(Ljava/lang/Object;)Ljava/lang/Object;', s.last_[i]) for i in range(len(s.last_))]; s.wrapped = fr; s.advance(1500)
            for f in fr: s.call(f.cls + '->close()V', f)
            s.advance(wait - 1500)
            if ok: w, h = size or (W, H[s.lens]); s.pic_ = (0x7000000000, w, h, 3, 3 * w, 1, 3); s.call('Lacquire;->rg(%s)V' % IMG, Obj(IMG)); s.advance(900); s.b('jpeg'); s.advance(300)
        def call(s, k, *a):
            if getattr(s, 'quiet', 0) and k.startswith(('Lacquire;->hp278(', 'LX96Move490;->look(')): s.quiet += 1; return       # smart AF, pink suns, movement: they look at the same frame, there is no picture in it here
            if getattr(s, 'quiet', 0) and k.startswith('Lacquire;->lvl225('): return 0
            x = super().call(k, *a)
            if k.startswith('Lacquire;->next150(') and x: s.last_.append(x)
            if k.startswith('Lacquire;->boundary150('): s.last_ = []
            return x
    return Z


if __name__ == '__main__':
    gcam = [x for x in sys.argv[3:] if x != '-q']; A, Z = (big(d, gcam) for d in sys.argv[1:3]); ok = V5.ok; own = lambda p, n=0: [l[8:] for l in p.lines[n:] if l.startswith('X96_513') and 'exact 308' not in l]
    allin = lambda p: int([x for x in own(p) if 'are in after' in x][-1].split('after ')[1].split()[0])
    def good(p, r, n=3, lens='3'):
        """what must hold for every 200 MP photo"""
        t = list(p.faults) + p.faults2 + ['crash %s' % (c,) for c in p.crash] + ['log: ' + l[:140] for l in r['log'] if ' EX ' in l or 'xception' in l and "not with GCam's small stream" not in l]
        if r['frames'] != n or p.b_open(): t.append('%d frames, %d pictures still open' % (r['frames'], p.b_open()))
        if any(x.f.get('big') != 'full' for x in [i.f['g'] for i in p.last_]): t.append('GCam got a small picture')
        return t
    Z.b_open = lambda s: sum(x.f['open'] for x in s.simg if 'big' in x.f)
    # ---- when
    p = Z(); ok('ER chosen in the menu: 200 MP', p.on() and p.store.get('starts') == 1 and p.store.get('open') == '')
    ok('   size for GCam', [(p.b('wide', i, 8160), p.b('high', i, 6144)) for i in ('3', '4', '5', '9', '1', None)] == [(W, 12256), (8160, 6144), (W, 12288), (8160, 6144), (8160, 6144), (8160, 6144)])
    ok('   viewfinder frames in a photo: 6 at most, on the 14 and 200 mm as set', [(setattr(p, 'lens', l), p.b('few', 15))[1] for l in '3594'] == [6, 6, 15, 15])
    for what, k in (('GR1', dict(mode='3')), ('GR3', dict(mode='2')), ('SR', dict(mode='1')), ('never chosen', dict(mode='')), ('off file', dict(files=(OFF,)))): p = Z(**k); ok('%s: not' % what, not p.on() and not p.store and not own(p))
    p = Z(res=12); ok('12 MP: not', not p.on() and not p.store); p = Z(files=(ZERO,)); ok('merge 0 with its file, 3 without', p.on() and p.static[B + 'recipe:I'] == 2 and p.b('name', 'x').startswith("'_9.6-200MP-M0-") and (lambda q: q.on() and q.static[B + 'recipe:I'] == 1)(Z()))
    # ---- the photo
    for lens in '35':
        for he in 0, 1:
            p = Z(lens=lens).opened(); d = {k: num(v) for k, v in p.first_.f['keys'].items()}; ok('%s, session: 200 MP keys on it, nothing else' % NAME[lens], d == VIEW and (p.p['X96R'].f['w'], p.p['X96R'].f['h'], p.p['X96R'].f['n']) == (W, H[lens], 8) and len(p.streams.f['d']) == 4 and 'X96WARM253' not in p.p, d)
            r = p.photo200(he=he, plan=[(29999993, 640)] + [(59999986, 640)] * 2 if he else None); t = good(p, r, 3, lens); ok('%s%s: 3 frames of 200 MP' % (NAME[lens], ', HDR+E' if he else ''), not t and [x[1:3] for x in r['big']] == [(3, 1)] and 250 < r['say'][0][0] - p.exposed[-1] + p.t0_ < 400, '; '.join(t) or 'you can move after %d ms, last picture there after %d ms' % (r['say'][0][0], allin(p)))
            back = [t for t, a, b in r['did'] if a == 'repeat' and b == 'P']; in_ = allin(p); ok('   viewfinder stands still until the last frame, then runs', back and back[0] >= in_ - 60 and back[0] < in_ + 300 and p.store['open'].startswith('GCam'), (back[:1], p.store.get('open')))
            n = len(p.lines); p.gcam_(r); l = own(p, n); w = p.wrapped; ok('   GCam gets them as they are: size, row, RAW16', all((f.f['geomW306'], f.f['geomH306'], f.f['geomStride306']) == (W, H[lens], 2 * W) for f in w) and len(w) == 3)
            ok('   memory of the frames given back once, shadow curve in four pieces, state cleared, name', p.discard == 1 and p.lift == ([] if he else [(0x7000000000 + i * 3 * (W // 2) * (H[lens] // 2), W // 2, H[lens] // 2, 3, 3 * W // 2, 1, 3) for i in range(4)]) and p.store['open'] == '' and p.b('name', 'x') == "'_9.6-200MP-M3-3F'" and p.toast_[-1][1].startswith('Photo ready: 16320 x %d, 20' % H[lens]), (p.discard, p.toast_[-1][1])); ok('   the detail step gets the whole picture, once, HDR+E or not', p.fine == [(0x7000000000, W, H[lens], 3, 3 * W, 1, 3)], p.fine); p.fine = []
            r = p.photo200(he=he); t = good(p, r, 3, lens); p.gcam_(r); ok('   a second one right after it', not t and p.discard == 1 and p.store['open'] == '', '; '.join(t))
    p = Z().opened(); r = p.photo200(); mem = lambda p: {k - 7: v for k, v in p.byte.items()}; ok("GCam is told merge 3, its dark frame is off in his library too, nothing beside it is touched", mem(p) == {0x140: 3, 0x1e2: 0, 0x1e3: 1, 0x1e4: 0} and 'off, against the library' in ' '.join(own(p)), mem(p))
    q = Z(); q.always = False; q.opened(); q.photo200(); ok("   with the app's own library", mem(q) == {0x140: 3, 0x1e2: 0, 0x1e3: 1, 0x1e4: 0} and 'dark frame (Bento) off' in ' '.join(own(q)))
    q = Z(files=(ZERO,)).opened(); q.photo200(); ok('   merge 0 with its file', mem(q) == {0x140: 0, 0x1e2: 0, 0x1e3: 1, 0x1e4: 0}); q = Z(mode='3').opened(); q.byte = {}; q.b('merge', Obj(SHOT, a=7)); ok('   other modes: nothing', q.byte == {})
    q = Z().opened(); ok("LMC's fix for frames of 16 bits stays on (acquire.equals says no, as in 507)", q.call('Lacquire;->equals(Ljava/lang/Object;)Z', q.new('Lacquire;'), q.new('Lacquire;')) == 0)
    ok('a press while it is made: not now', p.b('busy') == 1 and 'still being made' in (p.advance(5), p.toast_[-1][1])[1]); p.gcam_(r); ok('   and after it: go', p.b('busy') == 0)
    # ---- the camera is difficult
    p = Z().opened(); p.nodec = 1; p.full = True; r = p.photo200(); t = good(p, r); ok('no answer to the decision frame: the stills go after 2 s', not t and r['big'][0][0] - round(p.t0_) in range(2000, 2100), '; '.join(t))
    p = Z().opened(); p.small_ = 1; r = p.photo200(); back = [t for t, a, b in r['did'] if a == 'repeat' and b == 'P']; ok('only small pictures: tried both ways, then given up, all closed, viewfinder back', r['frames'] == 0 and [x[2] for x in r['big']] == [1, 0] and not p.b_open() and 'small pictures' in r['say'][-1][1] and back[0] < r['say'][-1][0] + 400 and p.b('busy') == 0 and p.store['open'] == '', (r['say'], back[:1]))
    p.small_ = 0; r = p.photo200(); t = good(p, r); ok('   the next photo works', not t, '; '.join(t) or r['big'][0][2])
    p = Z().opened(); p.need_both = True; p.store['keys'] = 1; r = p.photo200(); t = good(p, r); ok('camera answers only when both RAW streams are asked for: second try', not t and [x[2] for x in r['big']] == [0, 1] and p.store['keys'] == 0, '; '.join(t) or r['say'][0]); r = p.photo200() if p.gcam_(r) is None else 0; ok('   remembered', [x[2] for x in r['big']] == [1])
    p = Z().opened(); p.reject_both = True; r = p.photo200(); t = good(p, r); ok("GCam's small stream is not in the session: at once without it", not t and [x[2] for x in r['big']] == [0], '; '.join(t))
    p = Z().opened(); p.never = True; r = p.photo200(wait=30000); ok('no picture at all: twice, then given up', r['frames'] == 0 and len(r['big']) == 2 and 'no picture from the camera' in r['say'][-1][1] and 24000 < r['say'][-1][0] < 27000 and p.b('busy') == 0, r['say'])
    for k in 1, 2, 3: p = Z().opened(); p.lost_ = {k}; r = p.photo200(); t = good(p, r, 2); p.gcam_(r); ok('frame %d lost: GCam goes on with 2' % k, not t and p.store['open'] == '' and p.toast_[-1][1].startswith('Photo ready'), '; '.join(t) or r['say'][0])
    p = Z().opened(); p.first, p.each = 2300, 2500; r = p.photo200(); t = good(p, r); ok('a slow camera (2.3 s, 2.5 s for each further one)', not t, '; '.join(t) or r['say'][0])
    p = Z().opened(); p.first, p.each = 4500, 4300; r = p.photo200(wait=20000); t = good(p, r); a = p.exposed[-1] - p.t0_; ok('the 35 mm as RawR saw it: 4.5 s for a frame. "You can move" comes when the last one is exposed', not t and a + 250 < r['say'][0][0] < a + 400 and len(r['say']) == 1, '; '.join(t) or (r['say'][0], 'all in after', [x for x in own(p) if 'are in after' in x][-1]))
    for lag in 40, 900, 3500: p = Z().opened(); p.lag = lag; r = p.photo200(wait=20000); t = good(p, r); ok('the results %d ms after the pictures' % lag, not t, '; '.join(t))
    p = Z().opened(); p.losing = {2: 'small'}; r = p.photo200(); t = good(p, r); ok("a picture lost for GCam's small stream: nothing happens", not t and len(r['big']) == 1 and any('never mind' in x for x in own(p)), '; '.join(t))
    p = Z().opened(); p.losing = {2: 'ours'}; r = p.photo200(); t = good(p, r); ok('a 200 MP picture lost: asked for again', not t and len(r['big']) == 2, '; '.join(t) or r['big'][1][:3])
    for lens, free, n, m in [('3', *x) for x in ((6000, 5, 3), (5000, 5, 3), (4990, 4, 3), (4200, 4, 3), (4190, 3, 3), (2700, 3, 3), (2690, 2, 3), (2200, 2, 3), (2190, 2, 0), (1900, 1, 0), (700, 1, 0))] + [('5', *x) for x in ((6000, 6, 3), (4800, 6, 3), (4790, 5, 3), (4400, 5, 3), (4390, 4, 3), (4000, 4, 3), (3452, 3, 3), (2190, 2, 0))]: p = Z(lens=lens, free=free).opened(); r = p.photo200(); t = good(p, r, n, lens); ok('%s, dim light, %d MB free: %d frame(s), merge %d, in the name too' % (NAME[lens], free, n, m), not t and r['big'][0][1] == n and p.byte[7 + 0x140] == m and p.b('name', 'x') == "'_9.6-200MP-M%d-%dF'" % (m, n), '; '.join(t))
    p = Z(free=1900).opened(); r = p.photo200(); p.gcam_(r); p.free_ = 3000; r = p.photo200(); ok('   the next one, with memory again: merge 3', p.byte[7 + 0x140] == 3 and r['big'][0][1] == 3 and 'merge 0' in p.toast_[-2][1], [x[1] for x in p.toast_[-3:]])
    p = Z(files=(ZERO,), free=2300).opened(); r = p.photo200(); ok('   merge 0 needs less: 2300 MB, 2 frames', r['big'][0][1] == 2 and p.byte[7 + 0x140] == 0)
    # ---- GCam is difficult
    p = Z().opened(); r = p.photo200(); p.gcam_(r, ok=False, wait=95000); ok('GCam gives the frames back and makes no photo: after 25 s that is over, the next one goes with merge 0', p.store['bad'] == 2 and p.static[B + 'recipe:I'] == 2 and 'merge 0, 3 frame' in p.toast_[-1][1] and p.store['open'] == '' and 25000 < p.toast_[-1][0] - p.t0_ - int([x for x in own(p) if 'gave back' in x][-1].split('after ')[1].split()[0]) < 25500, p.toast_[-1])
    r = p.photo200(); ok('   merge 0', p.byte[7 + 0x140] == 0 and p.b('name', 'x') == "'_9.6-200MP-M0-3F'" and r['big'][0][1] == 3); p.gcam_(r, ok=False, wait=95000); r = p.photo200(); ok('   then with 1 frame', p.store['bad'] == 6 and r['big'][0][1] == 1); p.gcam_(r, ok=False, wait=95000); ok('   then the app starts anew with the old ER', p.restarts == 1 and p.store['why'] == 'every way to merge was tried' and not p.on())
    p = Z(keep=p.store); ok('   there: off, with a message; ER in the menu starts over', not p.on() and 'normal 50 MP ER' in (p.advance(5), p.toast_[-1][1])[1]); p.b('chosen', 0); p = Z(keep=p.store); ok('   over', p.on() and p.store['bad'] == 0)
    p = Z().opened(); r = p.photo200(); p.gcam_(r, size=(4080, 3064)); ok('GCam makes a small picture of it: our steps run, state cleared', [x[1:3] for x in p.lift] == [(4080, 3064)] and p.store['open'] == '' and '4080 x 3064, 13 MP' in p.toast_[-1][1], p.toast_[-1][1])
    # ---- the app ends
    for why, reason, bad in ('killed for memory', 3, 1), ('killed by a signal', 2, 1), ('native crash', 5, 1), ('crash', 4, 1), ('closed by hand', 10, 0), ('stopped', 11, 0), ('nothing known', 0, 1):
        p = Z().opened(); p.photo200(); q = Z(keep=dict(p.store), reason=reason); ok('%s while GCam works: %s' % (why, {0: 'the same again', 1: 'merge 0 next'}[bad]), q.on() and q.store['bad'] == 2 * bad and q.static[B + 'recipe:I'] == 1 + bad and q.store['open'] == '', own(q)[0][:90])
    p = Z(files=(ZERO,)).opened(); p.photo200(); q = Z(keep=dict(p.store), reason=3, files=(ZERO,)); ok('killed for memory with merge 0 and 3 frames: 1 frame next, not merge 3', q.on() and q.store['bad'] == 7 and q.static[B + 'recipe:I'] == 3)
    k = {}; l = [Z(keep=k).on() for _ in range(5)]; ok('ends 3 times right after its start: off at the 4th', l == [True, True, True, False, False] and '3 times' in k['why'], l); p = Z().opened(); p.advance(1000); ok('a session that stands: counter back to 0', p.store['starts'] == 0)
    p = Z().opened(); p.advance(7000); ok('viewfinder runs: stays on', p.on() and not p.restarts and any('viewfinder runs' in x for x in own(p)))
    p = Z(); p.stalled = 1; p.p.pop('X96HB366', None); p.opened(); p.advance(7000); ok('no viewfinder for 6 s: the app starts anew with the old ER', p.restarts == 1 and 'viewfinder' in p.store['why'] and not p.on())
    p = Z().opened(); p.b('failed', p.ses); p.advance(400); ok('the camera refuses the session: the same', p.restarts == 1 and 'did not take' in p.store['why'])
    p = Z().opened(); [(p.b('error', Obj(DEV, id='3'), 4), p.advance(400)) for _ in range(3)]; ok('3 camera errors: the same', p.restarts == 1 and 'camera error 4' in p.store['why']); p = Z().opened(); p.b('error', Obj(DEV, id='4'), 4); ok('   one on the 14 mm does not count', 'errors' not in p.store)
    p = Z().opened(); p.never = True; p.at(3000, lambda: p.b('error', Obj(DEV, id='3'), 4)); r = p.photo200(); ok('camera error during the photo: given up, the next one asks the other way', r['frames'] == 0 and 'camera error 4' in r['say'][-1][1] and p.store['keys'] == 1 and p.b('busy') == 0, r['say'])
    def other(s): s.call('Lacquire;->reset150()V')
    p = Z().opened(); p.at(1500, lambda: other(p)); r = p.photo200(); ok('other lens while the frames come: over, nothing stays open', p.b('busy') == 0 and not p.b_open() and p.store['open'] == '' and not p.crash, own(p)[-1])
    p = Z().opened(); r = p.photo200(); other(p); p.gcam_(r); ok('other lens while GCam works: the photo still gets done', p.toast_[-1][1].startswith('Photo ready') and p.store['open'] == '')
    # ---- black level
    p = Z().opened(); lv = lambda q, a, b: [round(smalivm.b2f(x), 2) for x in q.call(AP, q.new('Lacquire;'), *(q.arr('F', [smalivm.f2b(x) for x in y]) for y in (a, b))).a]
    ok('black level: 0 of the camera becomes 64, 64 stays what it is', (lv(p, [0.] * 4, [0.] * 4), lv(p, [0.] * 4, [64.] * 4), lv(p, [64.] * 4, [63.86, 63.93, 63.93, 64.14])) == ([64.] * 4, [64.] * 4, [63.86, 63.93, 63.93, 64.14]))
    p = Z(mode='3'); ok('   not in the other modes', lv(p, [0.] * 4, [0.] * 4) == [0.] * 4)
    # ---- noise
    def told(p, part=None, first=(.003, 1e-5)):
        a = p.arr('L', [Obj('Landroid/util/Pair;', first=Box('Double', first[0] * k), second=Box('Double', first[1] * k)) for k in (1, 2, 3, 4)]); o = p.call(AP, p.new('Lacquire;'), 'noise', a); return [(round(num(x.f['first']) / first[0] / k, 3), round(num(x.f['second']) / first[1] / k, 3)) for x, k in zip(o.a, (1, 2, 3, 4))]
    for he in 0, 1:
        p = Z().opened(); p.he_ = he; v = told(p); ok('noise%s: 0.85 of what the camera says while nothing is measured' % (', HDR+E' if he else ''), v == [(.85, .85)] * 4, v); p.photo200(he=he); p.static[B + 'shot:LX96Big508$Shot;'].f['loud'] = smalivm.f2b(1.25); v = told(p); ok('   measured: 1.25 of it', v == [(1.25, 1.25)] * 4, v)
    l = []
    for K in A, Z: p = K(mode='3'); p.big_ = False; p.p['X96S'] = p.ses; l.append([(setattr(p, 'he_', he), told(p))[1] for he in (0, 1)])
    ok('   other modes: as in 507', l[0] == l[1] and l[0][0] == [(1., 1.)] * 4 != l[0][1], l)
    # ---- a frame's figures: what GCam reads of it in Java (a), and the whole result, out of which its library takes the lens shading (j)
    def figures(p):
        a, b = p.tcr(1, 1, 33333333, 640, 'P'), p.tcr(2, 2, 29999993, 400, 'S'); b.f['seam'] = 768 if p.big_ else 0; o = p.new('LX96Pro471;'); i = next(k for k in p.m if k.startswith('LX96Pro471;-><init>')); v = p.mk('pnq'); p.call('Lpnq;-><init>(Landroid/hardware/camera2/TotalCaptureResult;)V', v, a); p.call(i, o, v, b, Obj(REQ, keys={}), None, 5)
        w = p.new('LX96Meta153;'); p.call(next(k for k in p.m if k.startswith('LX96Meta153;-><init>')), w, o, b); f = lambda x, k: p.call(x.cls + '->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;', x, p.sget(RES + '->' + k + ':Landroid/hardware/camera2/CaptureResult$Key;'))
        return [[str(num(f(x, k))) for k in ('COLOR_CORRECTION_GAINS', 'STATISTICS_LENS_SHADING_CORRECTION_MAP', 'SENSOR_NOISE_PROFILE', 'SENSOR_SENSITIVITY', 'SENSOR_EXPOSURE_TIME')] + [p.call(x.cls + '->j()Lpic;', x).f['a'] is a] for x in (o, w)]
    l = figures(Z().opened()); ok('colours, lens shading, noise from the viewfinder, ISO and time from the frame', all(x == ['COLOR_CORRECTION_GAINS of P', 'STATISTICS_LENS_SHADING_CORRECTION_MAP of P', 'SENSOR_NOISE_PROFILE of P', '400', '29999993', True] for x in l), l)
    l = []
    for K in A, Z: p = K(mode='3'); p.big_ = False; l.append(figures(p))
    ok('   in the other modes everything from the frame, as in 507', l[0] == l[1] and l[1][0][0] == 'COLOR_CORRECTION_GAINS of S' and not l[1][0][-1], l[1])
    # ---- more light
    PRW = lambda p, w=4080, a=32: Obj('Lprwx;', w=w, a=a, b=3064)
    def looked(p, star=1.45, vf=(8352025, 50)): p.star_ = star; p.p['X96VET'], p.p['X96VISO'] = Box('Long', vf[0]), Box('Integer', vf[1]); p.p['X96WB382'] = Obj('Landroid/hardware/camera2/params/RggbChannelVector;'); p.b('look', PRW(p)); return p
    def told_et(p):
        """the shutter GCam reads of its frames, both ways it asks"""
        o = []
        for q in {id(q): q for _, q in p.live[-3:]}.values():
            e = num(q.f['keys']['SENSOR_EXPOSURE_TIME']); b = p.tcr(2, 2, e if p.honest else p.own_et, 50, 'S'); b.f['seam'] = 768; v = p.mk('pnq'); p.call('Lpnq;-><init>(Landroid/hardware/camera2/TotalCaptureResult;)V', v, p.tcr(1, 1, 8352025, 50, 'P')); a = p.new('LX96Pro471;'); p.call(next(k for k in p.m if k.startswith('LX96Pro471;-><init>')), a, v, b, Obj(REQ, keys={}), None, 5)
            w = p.new('LX96Meta153;'); p.call(next(k for k in p.m if k.startswith('LX96Meta153;-><init>')), w, a, b); o += [num(p.call(x.cls + '->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;', x, p.sget(RES + '->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;'))) for x in (a, w)]
        return o
    PLAN = [(2399778, 50)] * 3
    for lens, he in ('3', 1), ('3', 0), ('5', 1):
        p = looked(Z(lens=lens).opened()); ok('%s: the viewfinder frame is read as it lies in memory, with its white balance' % NAME[lens], p.looks == 1 and p.look_ == (8192, 4080, 3064, 2.376, 1.555), getattr(p, 'look_', None)); p.own_et = 2399778; r = p.photo200(he=he, plan=PLAN, vf=(8352025, 50)); t = good(p, r, 3, lens)
        e = [k['SENSOR_EXPOSURE_TIME'] for k in r['big'][0][3]]; k = 2; g = {round(x / 2399778, 2) for x in e}; ok('   room: 3 frames of %.2f ms ISO 50 for the planned 2.40' % (e[0] / 1e6), not t and len(e) == 3 and len(g) == 1 and abs(g.pop() - k) < .02 and {x['SENSOR_SENSITIVITY'] for x in r['big'][0][3]} == {50}, (t, e))
        ok('   every one brought back before GCam gets it, by the same factor', len(p.leveled) == 3 and len(set(p.leveled)) == 1 and abs(p.leveled[0][0] - e[0] / 2399778) < .001 and p.leveled[0][1:] == (0, 2 * W, H[lens]) and not p.filled, p.leveled)
        v = told_et(p); ok('   GCam is told the planned shutter', v and all(abs(x - 2399778) < 3 for x in v), v); w = p.p['X96CB148'].f['meta'] if 'X96CB148' in p.p else None
        p.gcam_(r); n = len(p.leveled); r = p.photo200(he=he, plan=PLAN, vf=(8352025, 50)); t = good(p, r, 3, lens); ok('   the next photo without a new look at the viewfinder: as planned', not t and [k['SENSOR_EXPOSURE_TIME'] for k in r['big'][0][3]] == [2399778] * 3 and len(p.leveled) == n and set(told_et(p)) == {2399778}, (t, own(p)[-3:]))
    def one(name, f, change=None, want=2399778, files=(), star=1.45, vf=(8352025, 50), plan=PLAN, level=0, told=None, **k):
        p = looked(Z(files=files, **k).opened(), star, vf); p.own_et = plan[0][0]; change and change(p); r = p.photo200(plan=plan, vf=vf); t = good(p, r); e = [k['SENSOR_EXPOSURE_TIME'] for k in r['big'][-1][3]]; v = set(told_et(p)); ok(name, not t and all(abs(x - want) < 60000 for x in e) and len(p.leveled) == level and all(abs(x - (told or plan[0][0])) < 60000 for x in v) and (not f or f(p)), (t, e, v, p.leveled, [x for x in own(p) if 'light' in x][:2])); return p
    one('switched off by its file: as planned', None, files=(LIGHT,)); one('no room, the sun: as planned', None, star=9.); one('a little room only (1.2 x): as planned', None, star=1.95, vf=(5000000, 50)); one('viewfinder not read: as planned', None, star=0.)
    one('set by hand: as set', None, change=lambda p: p.p.update(X96MANUALNS=Box('Long', 2399778)), want=2399778)
    one('dim light (30 ms, ISO 640; 48 ms by the rules for 50 MP): not touched', None, vf=(29999993, 640), plan=[(29999993, 640)] * 3, star=.4, want=47999988, told=47999988); one('much room, 0.30 ms planned: four times', None, star=.2, vf=(1200000, 50), plan=[(300000, 50)] * 3, want=1200000, told=300000, level=3); one('much room, 1.2 ms planned: 3 ms', None, star=.2, vf=(4800000, 50), plan=[(1200000, 50)] * 3, want=3000000, told=1200000, level=3); one('much room: twice at most', None, star=.2, vf=(8352025, 50), want=4799556, level=3); one('some room (1.78 x)', None, star=2.2, want=4271600, level=3); one('4 ms planned: to 6.5 ms at most', None, star=.3, plan=[(3999630, 50)] * 3, want=6500000, level=3)
    p = one('the camera wants another try without the small stream: the same light, not more and more', lambda p: len(p.sentbig) == 1 and p.sentbig[0][2] == 0, change=lambda p: setattr(p, 'reject_both', True), want=4799556, level=3)
    p = one('no pictures at the first try: the same light at the second', lambda p: len(p.sentbig) == 2 and p.sentbig[0][3][0]['SENSOR_EXPOSURE_TIME'] == p.sentbig[1][3][0]['SENSOR_EXPOSURE_TIME'], change=lambda p: (setattr(p, 'need_both', True), p.store.update(keys=1)), want=4799556, level=3)
    def deaf(p): p.honest = False
    one('the camera took the planned light all the same: nothing to bring back, GCam is told what the camera says', None, change=deaf, want=4799556)
    one('a frame that cannot be written to: left alone, GCam is told its real light', lambda p: any('cannot be written' in x for x in own(p)), change=lambda p: setattr(p, 'ronly', 1), want=4799556, told=4799556)
    p = one('black columns, no more light: they are filled in every frame', lambda p: p.filled == 3, change=lambda p: setattr(p, 'rim_', 4), star=9.); p = one('   with more light: in the same step', lambda p: not p.filled and {x[1] for x in p.leveled} == {4}, change=lambda p: setattr(p, 'rim_', 4), want=4799556, level=3)
    p = looked(Z().opened()); ok('first write into a frame of this phone: noted before, forgotten after it', p.photo200(plan=PLAN, vf=(8352025, 50)) and p.store['written'] == 1 and p.store['open'].startswith('GCam')); k = dict(p.store, open=next(x for x in p.static_text if 'brought back to the planned' in x)) if hasattr(p, 'static_text') else dict(p.store, open='a 200 MP frame was brought back to the planned light')
    q = Z(keep=dict(k), reason=5); ok('the app died in it: merge 3 stays, no more light from then on', q.on() and q.store['bad'] == 0 and q.static[B + 'recipe:I'] == 1 and q.store['dim'] == 1); looked(q.opened()); q.own_et = 2399778; r = q.photo200(plan=PLAN, vf=(8352025, 50)); ok('   the next photo as planned', not good(q, r) and not q.leveled); q.gcam_(r); q.b('chosen', 0); looked(q); r = q.photo200(plan=PLAN, vf=(8352025, 50)); ok('   ER chosen again: tried again', len(q.leveled) == 3)
    q = Z(keep=dict(k), reason=10); ok('   closed by hand in it: nothing changes', q.on() and q.store['bad'] == 0 and 'dim' not in q.store)
    p = Z(mode='3').opened(); p.b('look', PRW(p)); ok('other modes: the viewfinder is not looked at', not p.looks); p = Z().opened(); [p.b('look', PRW(p, *x)) for x in ((4080, 34), (320, 32), (8160, 32))]; ok('   nor pictures of another kind', not p.looks)
    p = Z().opened(); p.quiet = 1; p.p['X96VET'], p.p['X96VISO'] = Box('Long', 8352025), Box('Integer', 50); f = PRW(p); x = p.call(AP, p.new('Lacquire;'), 'raw', f); ok('acquire hands it every frame GCam measures', p.looks == 1 and p.quiet == 3 and p.static[B + 'starLight:J'] == 8352025 * 50, (p.looks, x))
    # ---- more frames, X96_511
    DAY = dict(plan=[(2399778, 50)] * 3, vf=(8352025, 50))
    for lens in '35':
        n = 5 if lens == '3' else 6; p = looked(Z(lens=lens, free=6000).opened(), star=9.); r = p.photo200(**DAY); t = good(p, r, 3, lens); ok('%s by day, 6000 MB free: 3 frames all the same' % NAME[lens], not t and r['big'][0][1] == 3, '; '.join(t))
        p = looked(Z(lens=lens, free=6000, files=(MANY,)).opened(), star=9.); r = p.photo200(**DAY); t = good(p, r, n, lens); ok('   with %s: %d' % (MANY, n), not t and r['big'][0][1] == n, '; '.join(t))
        p = Z(lens=lens, free=6000, files=(THREE,)).opened(); r = p.photo200(); t = good(p, r, 3, lens); ok('   dim light with %s: 3' % THREE, not t and r['big'][0][1] == 3, '; '.join(t))
        for he in 0, 1:
            p = Z(lens=lens, free=6000).opened(); p.first, p.each = (4500, 3700) if lens == '3' else (1300, 1900); r = p.photo200(he=he, wait=40000, plan=[(29999993, 640)] + [(59999986, 640)] * (n - 1) if he else None); t = good(p, r, n, lens); say = r['say'][0]
            ok('%s%s: %d frames, as slowly as his phone hands them out' % (NAME[lens], ', HDR+E' if he else '', n), not t and [x[1:3] for x in r['big']] == [(n, 1)] and '(%d frames)' % n in say[1] and len(r['say']) == 1, '; '.join(t) or say)
            back = [t for t, a, b in r['did'] if a == 'repeat' and b == 'P']; p.gcam_(r); ok('   viewfinder stands still until the last one, all given back, name', back and allin(p) - 60 <= back[0] < allin(p) + 300 and p.discard == 1 and len(p.wrapped) == n and p.b('name', 'x') == "'_9.6-200MP-M3-%dF'" % n and p.store['open'] == '', (back[:1], allin(p)))
    class Late(Z):
        """the first after 4.5 s, all others together after 4 x 3.7 s more, as his phone does it on the 35 mm"""
        late = ()
        def at(s, dt, f): return super().at(4500 + 3700 * len(s.late) if dt in s.late else dt, f)
    p = Late(free=6000).opened(); p.first, p.each = 4500.25, 1000.125; p.late = [p.first + p.each * i for i in (1, 2, 3, 4)]; r = p.photo200(wait=60000); t = good(p, r, 5); ok('the first after 4.5 s, the other four together after 19 s: waited for', not t and allin(p) > 19000, '; '.join(t) or allin(p))
    p = Z(free=6000).opened(); r = p.photo200(); p.gcam_(r, ok=False, wait=95000); ok('GCam makes nothing of 5 frames: from then on 3 at most, merge 3 stays', p.store['bad'] == 1 and p.static[B + 'recipe:I'] == 1 and 'merge 3, 3 frame' in p.toast_[-1][1], p.toast_[-1]); r = p.photo200(); t = good(p, r, 3); ok('   the next one', not t and r['big'][0][1] == 3 and p.byte[7 + 0x140] == 3, '; '.join(t))
    p = Z(free=6000).opened(); p.photo200(); q = Z(keep=dict(p.store), reason=3, free=6000); ok('killed for memory with 5 frames: 3 at most next, merge 3', q.on() and q.store['bad'] == 1 and q.static[B + 'recipe:I'] == 1); r = q.opened().photo200(); ok('   so it is', r['big'][0][1] == 3 and q.byte[7 + 0x140] == 3)
    for k in 1, 3, 5: p = Z(free=6000).opened(); p.lost_ = {k}; r = p.photo200(wait=30000); t = good(p, r, 4); p.gcam_(r); ok('5 frames, number %d lost: goes on with 4' % k, not t and p.store['open'] == '' and p.toast_[-1][1].startswith('Photo ready'), '; '.join(t) or r['say'][0])
    # the app is left: vivo freezes it, everything comes later
    class Cold(Z):
        """vivo freezes an app that was left: its clock goes on, nothing in it runs"""
        frost = 0
        def advance(s, dt):
            import heapq
            end = s.t + dt
            while s.ev and s.ev[0][0] <= end:
                t, _, f = heapq.heappop(s.ev); s.t = max(s.t, t); l, s.looper = s.looper, 'x96r'; f(); s.looper = l
                if s.frost: s.ev = [(max(a, s.t + s.frost) if a < s.t + s.frost else a, b, c) for a, b, c in s.ev]; heapq.heapify(s.ev); s.t += s.frost; end += s.frost; s.frost = 0
            s.t = max(s.t, end)
    for at, ms in (1500, 17000), (6000, 30000), (6000, 50000): p = Cold().opened(); p.first, p.each = 4500, 3700; p.at(at, lambda: setattr(p, 'frost', ms)); r = p.photo200(wait=200000); t = good(p, r); p.gcam_(r); ok('the app stands frozen for %d s, %.1f s after the press: the photo goes on' % (ms // 1000, at / 1000), not t and len(r['big']) == 1 and any('stood still' in x for x in own(p)) and p.toast_[-1][1].startswith('Photo ready') and p.store['open'] == '', '; '.join(t) or [x for x in own(p) if 'stood' in x])
    # ---- the shutter when nothing moves
    def still(p, how=0, looks=7):
        """what X96_490 has seen: looks at the viewfinder 200 ms apart, 0 nothing changed, 1 moved"""
        t0 = next(v for k, v in p.static.items() if k.startswith('LX96Move490;->T0:')); p.static['LX96Move490;->seen:[[F'] = p.arr('L', [p.arr('F', [smalivm.f2b(x) for x in (p.t - t0 - 100 - 200 * i, how, .3 * how, .1 * how, how)]) for i in range(looks)]); return p
    def dim(name, want, lens='3', how=0, plan=(12649956, 238), vf=(9999998, 640), files=(), looks=7, by=None):
        p = Z(lens=lens, files=files).opened(); p.star_ = 0.; by and p.p.update(by); f = p.photo
        def photo(**a): still(p, how, looks); return f(**a)
        p.photo = photo; r = p.photo200(he=1, plan=[plan] * 3, vf=vf); t = good(p, r, 3, lens); e = {(x['SENSOR_EXPOSURE_TIME'], x['SENSOR_SENSITIVITY']) for x in r['big'][0][3]}; g = e.pop(); ok(name, not t and not e and abs(g[0] - want[0]) < 2e4 and abs(g[1] - want[1]) <= 1, '; '.join(t) or '%.2f ms ISO %d; %s' % (g[0] / 1e6, g[1], [x for x in own(p) if 'shutter:' in x])); return p, g
    a = dim('dim light, nothing moves (his room): 30 ms ISO 100 in place of 12.6 ms ISO 238', (3e7, 100)); ok('   as bright', abs(a[1][0] * a[1][1] / (12649956 * 238) - 1) < .01)
    dim('   85 mm: 20 ms', (2e7, 151), '5'); dim('   something moves: what X96_490 made of it (10 ms) stays', (1e7, 301), how=1); dim('   not known: as planned', (12649956, 238), looks=2); dim('   off file: as planned', (12649956, 238), files=(SHUTTER,)); dim('   set by hand: as set', (12649956, 640), by={'X96MANUALNS': Box('Long', 12649956)})
    dim('   lamps of 60 Hz: 25 ms, whole flickers', (2.5e7, 120), vf=(16666666, 640)); dim('   ISO 60 already: as planned', (30000000, 60), plan=(30000000, 60), vf=(29999993, 100)); dim('   a longer one made by X96_490 already (40 ms): stays', (4e7, 480), plan=(29999993, 640), vf=(29999993, 640))
    dim('   not under ISO 50: 20 ms ISO 55 for 11 ms ISO 100', (2e7, 55), plan=(11000000, 100), vf=(29999993, 100)); p = looked(Z().opened(), star=9.); still(p); r = p.photo200(**DAY); ok('   by day: nothing of it', {x['SENSOR_EXPOSURE_TIME'] for x in r['big'][0][3]} == {2399778} and not any('shutter:' in x for x in own(p)))
    # ---- the tile, the list of modes
    tile = lambda q: q.call('Lacquire;->toString()Ljava/lang/String;', q.new('Lacquire;')); p = Z(); ok('the tile is called 200MP', tile(p) == '200MP'); ok('   the others as ever', [tile(Z(mode=m)) for m in '123'] == ['SR', 'GR3', 'GR1'])
    q = Z(files=(OFF,)); p.store['why'] = 'every way to merge was tried'; ok('   ER when 200 MP is switched off or given up', [tile(q), tile(p)] == ['ER', 'ER'])
    # ---- raw frames
    vivo = lambda f: {a for a, x in f.items() if 'vivo' in a and x is not None}; from collections import Counter
    for lens in '35':
        p = Z(lens=lens, raw=True).opened(); d = {k: num(v) for k, v in p.first_.f['keys'].items()}; ok('%s, raw: no vivo key on session and viewfinder, our stream as before' % NAME[lens], not vivo(d) and (p.p['X96R'].f['w'], p.p['X96R'].f['h']) == (W, H[lens]) and len(p.streams.f['d']) == 4 and p.b('mode') and any('raw frames, put in order here' in x for x in own(p)), d)
        for he in 0, 1:
            p = Z(lens=lens, raw=True).opened()
            for n in range(3):
                z = len(p.sorted_); r = p.photo200(he=he); t = good(p, r, 3, lens); q = p.sorted_[z:]; t += ['%d frames put in order' % len(q)] if len(q) != 3 or len({x[0] for x in q}) != 3 or {x[1:3] for x in q} != {(W, H[lens])} else []; t += ['%d requests' % len(r['big'])] if len(r['big']) != 1 else []
                if n == 0 or t: ok('%s, %s: 3 raw frames at once, each put in order once, before GCam gets it; all in after %d ms' % (NAME[lens], 'HDR+ Enhanced' if he else 'HDR+', max(p.arrived[-3:]) - p.t0_ if p.arrived else -1), not t, '; '.join(t) or q)
                p.gcam_(r); t2 = [] if p.toast_[-1][1].startswith('Photo ready') and not p.crash and p.store.get('raw', 0) == 0 and p.store.get('open') == '' else [p.toast_[-1], p.store]; p.advance(2500); p.seen_ += 1
                if t2: ok('   photo %d ready' % (n + 1), 0, t2)
            ok('   three photos one after the other, name, state', p.b('name', 'x') == "'_9.6-200MP-M3-3F'" and not p.fell and not p.restarts, (p.fell, p.b('name', 'x')))
    p = Z(raw=True, free=9000).opened(); r = p.photo200(he=1); ok('9 GB free and dim: still 3 at most', r['big'][0][1] == 3, r['big'][0][1])
    p = Z(raw=True).opened(); p.never = True; r = p.photo200(wait=30000); p.advance(3000); ok('no raw frame comes: said after 5 s, camera anew, counted', 'no picture' in r['say'][-1][1] and p.restarts == 1 and p.store['raw'] == 1 and p.b('busy') == 0 and not p.b_open() and p.static[B + 'raw:Z'] == 1 and p.store.get('keys', 0) == 0 and p.store.get('bad', 0) == 0, (r['say'], p.restarts, p.store))
    p.seen_ += 1; r = p.photo200(wait=30000); p.advance(3000); ok('   a second time: from now on vivo puts them in order', 'vivo puts the frames in order again' in r['say'][-1][1] and p.store['raw'] == 2 and p.static[B + 'raw:Z'] == 0 and p.restarts == 2, (r['say'], p.store))
    q = Z(raw=True, keep=dict(p.store)).opened(); d = {k: num(v) for k, v in q.first_.f['keys'].items()}; r = q.photo200(); t = good(q, r, 3); ok('   and at the next start: the session, decision frame and stills of 512', d == VIEW and not t and not q.sorted_, '; '.join(t) or d); q.b('chosen', 0); ok('   until 200MP is chosen again', q.store['raw'] == 0)
    p = Z(raw=True).opened(); p.lost_ = {p.nS + 2}; r = p.photo200(wait=20000); ok('one of three gets lost: goes on with two', r['frames'] == 2 and p.store.get('raw', 0) == 0, (r['frames'], p.store))
    p = Z(raw=True).opened(); p.unsortable = (2,); r = p.photo200(wait=20000); ok('one cannot be put in order: left out, goes on with two', r['frames'] == 2 and not p.b_open(), (r['frames'], p.b_open()))
    p = Z(raw=True, nolib=True).opened(); d = {k: num(v) for k, v in p.first_.f['keys'].items()}; ok('no library: as in 512', d == VIEW)
    p = Z(raw=True).opened(); p.at(300, lambda: p.b('error', Obj(DEV, id='3'), 4)); r = p.photo200(wait=20000); p.advance(3000); ok('camera error in the burst: over, camera anew, counted once', 'camera error 4' in r['say'][-1][1] and p.restarts == 1 and p.store['raw'] == 1 and not p.b_open(), (r['say'], p.restarts, p.store))
    p = Z(raw=True).opened(); p.b('failed', p.ses); p.advance(400); ok('the camera refuses the session: vivo\'s way, 200 MP stays on', p.restarts == 1 and p.store['raw'] == 2 and p.on() and p.static[B + 'raw:Z'] == 0, (p.restarts, p.store))
    p = Z(raw=True); p.stalled = 1; p.p.pop('X96HB366', None); p.opened(); p.advance(7000); ok('no viewfinder: the same', p.restarts == 1 and p.store['raw'] == 2 and p.on(), (p.restarts, p.store))
    p = Z(raw=True).opened(); p.static[B + 'scale:I'] = 16383; p.advance(1500); p.b('unraw', 'the viewfinder comes with 16383 steps') if p.static[B + 'raw:Z'] else None; p.advance(400); ok('a viewfinder of 14 bits: vivo\'s way', p.store['raw'] == 2 and p.restarts == 1, p.store)
    for why, reason, n in ('native crash', 5, 1), ('killed for memory', 3, 0), ('closed by hand', 10, 0): k = dict(open='the camera took raw 200 MP frames', recipe=1); p = Z(raw=True, keep=k, reason=reason).opened(); ok('the app ended while the raw frames were taken, %s: %s' % (why, 'counted against raw frames' if n else 'not their fault'), p.store.get('raw', 0) == n and (p.store['bad'] != 0) == (reason == 3), p.store)
    # the real way through all parts, threads and all
    p = Z(raw=True); N = []; real = p.invoke
    class Y(Z):
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'Ljava/util/concurrent/atomic/AtomicInteger;':
                if name == '<init>': v[0].f['n'] = 0; return
                assert name == 'getAndIncrement'; v[0].f['n'] += 1; return v[0].f['n'] - 1
            if cls == 'Ljava/lang/Thread;':
                if name == '<init>': v[0].f['r'] = v[1]
                elif name == 'start': s.call(v[0].f['r'].cls + '->run()V', v[0].f['r'])
                return
            if cls == 'LX96Cell513;' and name == 'start': N.append(('start', v[1:])); return s.rc
            if cls == 'LX96Cell513;' and name == 'step': N.append(('step',) + tuple(v)); return s.oc if v[0] == 0 else 0
            if cls == 'LX96Cell513;' and name == 'end': N.append(('end',)); return
            if cls == 'LX96Cell513;' and name == 'sort': return smalivm.VM.invoke(s, kind, cls, sig, name, params, ret, v)
            return super().invoke(kind, cls, sig, name, params, ret, v)
    for rc, oc, what, good_ in (0, 4, 'raw cells', 1), (0, 1, 'in order already', 1), (0, 0, 'too dark', 1), (4, 4, None, 0):
        N.clear(); p = Y(raw=True); p.rc, p.oc = rc, oc; b = Obj('Ljava/nio/ByteBuffer;', ro=0); o = p.call('LX96Cell513;->sort(Ljava/nio/ByteBuffer;IIIDD)Ljava/lang/String;', b, 2 * W, W, 12256, smalivm.d2b(2.), 0, smalivm.d2b(1.6), 0); w = [x[1:] for x in N if x[0] == 'step']; parts = [x[:2] for x in w if x[0] in (1, 3)]
        ok('all parts of a frame (%s): %s' % ('order %d' % oc if not rc else 'refused', o), (what in o if good_ else o in (None, 0)) and N[-1] == ('end',) and (sorted(parts) == [(1, i) for i in range(24)] + [(3, i) for i in range(96)] and [x[0] for x in w].index(2) == 25 and all(x[2] < 6 for x in w) if oc != 1 and not rc else not parts), (o, len(parts)))
    # ---- the saved file, names
    p = Z().opened(); p.jpg_ = (W, 12256); a = p.b('large', 'a.jpg'); p.jpg_ = (8160, 6128); ok('no LUT, no watermark on 200 MP; on 50 MP as ever', (a, p.b('large', 'a.jpg')) == (1, 0)); ok('menu', p.b('menu', 'ER') == '200MP (35 and 85 mm), 50 MP on the others' and Z(files=(OFF,)).b('menu', 'ER') == 'ER')
    # ---- pictures: what the check sees
    p = Z().opened(); p.photo200(); ok('what the log says about a frame', 'middle R 307 G 488 G 487 B 248, beside 1: 180 2: 1 4: 3' in ' '.join(own(p)), [x for x in own(p) if 'beside' in x][:1])
    if '-q' in sys.argv: print('ALL OK so far' if not V5.bad else 'WRONG: %d' % V5.bad); sys.exit(V5.bad != 0)
    # ---- all the rest: as in 507, frame for frame (not with -q)
    def pair(what, lens, he, mode, files=(), **k):
        o = []
        for K in A, Z: p = K(lens=lens, mode=mode, files=files, **k); p.big_ = False; r = p.photo(he=he); o.append((r, [round(p.keyms(q), 3) for _, q in p.live], p.faults + p.crash))
        (x, a, e), (y, b, f) = o; return same(x, y) and a == b and e == f and x['frames'] == y['frames'] > 0
    for m, name in ('0', 'ER'), ('1', 'SR'), ('2', 'GR3'), ('3', 'GR1'):
        for lens in '3459':
            if m == '0' and lens in '35': g = [pair('', lens, he, m, (OFF,)) for he in (0, 1)]; ok('ER %s with the off file: as in 507' % NAME[lens], all(g))
            else: g = [pair('', lens, he, m) for he in (0, 1)]; ok('%s %s: as in 507' % (name, NAME[lens]), all(g))
    print('ALL OK' if not V5.bad else 'WRONG: %d' % V5.bad); sys.exit(V5.bad != 0)

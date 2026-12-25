"""Host check for X96_467: runs the built smali of classes5 (smalivm.py) on a small model of the phone: camera queue, clock, key 40, settings, files.
Usage: python3 verify467.py smali_dir [parent]      (smali_dir = java Asm d classes5.dex smali_dir; parent = expect X96_466)"""
import heapq, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
from smalivm import VM, Obj, Box, Arr, JThrow, Raise, JClass, jstr, split_proto
DIR = sys.argv[1]; OLD = len(sys.argv) > 2
LMC = {}


class Phone(VM):
    """lens / mode / pref settings, files in Download, a HAL that works off its queue, and GCam's own two frames behind (or between) ours"""
    def __init__(s, lens='3', res=50, he=0, files=(), zsl=15, log='1', E=33, mem=9000, key=0, manual=None, key40=True):
        super().__init__(DIR)
        # settings behind on() / he()
        s.over = {'Lacquire;->on()Z': lambda: int(res == 50), 'Lacquire;->he()Z': lambda: s.he_}
        s.t, s.ev, s.seq = 1e6, [], 0; s.sleeps = []; s.lens, s.files = lens, set(files); s.mem = mem; s.E = E; s.key, s.keylog, s.has40 = key, [], key40
        s.pref = {'x96_log_level': log, 'x96res': res, 'quick_save': 3}; s.he_, s.zsl = he, zsl; s.app = Obj('Landroid/app/Application;'); s.lines = []; s.toasts = []; s.dumps = 0; s.mainq = []
        s.props = Obj('Ljava/util/Properties;', d={}); s.p = s.props.f['d']; s.handler = Obj('Landroid/os/Handler;', looper='x96r'); s.looper = 'gcam'
        s.hal_free, s.mode, s.order, s.drop, s.nshot, s.ses = s.t, 12, [], set(), 0, Obj('Landroid/hardware/camera2/CameraCaptureSession;'); s.stopinfo = ''; s.unknown = set(); s.nreq = 0
        s.p.update({'X96S': s.ses, 'X96H': s.handler, 'X96R': Obj('Landroid/media/ImageReader;'), 'X96CAM': lens, 'X96ID': lens, 'X96Y413': Obj('Lyuv;')}); s.arrived = []; s.exited = 0; s.commits = []
        s.reader = []; s.listener = s.new('Lacquire;'); s.call('Lacquire;->reset150()V')
        if manual: s.p['X96MANUALNS'] = Box('Long', int(manual * 1e6))
    def invoke(s, kind, cls, sig, name, params, ret, v):
        f = s.over.get(cls + '->' + sig)
        return f() if f else super().invoke(kind, cls, sig, name, params, ret, v)
    # ---- time
    def at(s, dt, f): s.seq += 1; heapq.heappush(s.ev, (s.t + dt, s.seq, f))
    def advance(s, dt):
        end = s.t + dt
        while s.ev and s.ev[0][0] <= end: t, _, f = heapq.heappop(s.ev); s.t = max(s.t, t); l, s.looper = s.looper, 'x96r'; f(); s.looper = l
        s.t = end
    # ---- camera queue: one sensor, mode change 50 <-> 12 MP costs 150 ms, a frame is with us 120 ms after its exposure
    def queue(s, kind, cb, req):
        n = s.nreq; s.nreq += 1; mode = 50 if kind == 'F' else 12; start = max(s.hal_free, s.t + 60) + (150 if mode != s.mode else 0); s.mode = mode
        s.hal_free = start + max(s.E, 33); s.order.append(kind); done = start + s.E + 120
        if kind == 'F':
            k = sum(x == 'F' for x in s.order); lost = k in s.drop
            def arrive():
                ts = int(start * 1e6)
                if lost: s.call('LX96C;->onCaptureBufferLost(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/view/Surface;J)V', cb, s.ses, req, None, k); return
                s.arrived.append(s.t); img = Obj('Landroid/media/Image;', ts=ts, open=1)
                res = Obj('Landroid/hardware/camera2/TotalCaptureResult;', ts=ts)
                s.call('LX96C;->result150(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V', cb, s.ses, req, res)
                s.reader.append(img); s.call('Lacquire;->onImageAvailable(Landroid/media/ImageReader;)V', s.listener, s.p['X96R'])
            s.at(done - s.t, arrive)
        return done
    def reopen(s, lens):
        s.ses = Obj('Landroid/hardware/camera2/CameraCaptureSession;'); s.lens = lens; s.call('Lacquire;->reset150()V'); s.p.update({'X96S': s.ses, 'X96CAM': lens, 'X96ID': lens}); s.mode = 12
    # ---- one shot as GCam does it: our hook, its two stills, 15 ZSL frames, then await(limit) for each still
    def shot(s, limit=2000, he=0):
        s.order, s.arrived = [], []; s.nshot += 1; t0 = s.t; nt, nl = len(s.toasts), len(s.lines); s.looper = 'gcam'
        s.call('Lacquire;->begin150()V')
        fire = [k for k in s.m if k.startswith('Lacquire;->fire150(')][0]
        s.call(fire, s.ses, Obj('Lreq;', b=Obj('Landroid/hardware/camera2/CaptureRequest$Builder;', keys={'CONTROL_CAPTURE_INTENT': Box('Integer', 2), 'CONTROL_AE_MODE': Box('Integer', 1)}, tg=[]))); s.fired = s.t - t0
        stills = [s.queue('G', None, None) for _ in range(2)]; got = []; late = []
        for i in range(s.zsl): got.append(s.call('Lacquire;->next150(Lprw;)Lpng;', Obj('Lprw;', ts=int((t0 - 33 * (s.zsl - i)) * 1e6))))
        wait = []
        for d in stills:
            w = s.t; 
            while s.t < d and s.t - w < limit: s.advance(5)
            wait.append(s.t - w); ok = s.t >= d
            if ok: got.append(s.call('Lacquire;->next150(Lprw;)Lpng;', Obj('Lprw;', ts=int(d * 1e6))))
            else: late.append(d)
        s.advance(3000); order = ''.join(s.order).replace('G', 'g')
        return dict(order=order, frames=sum(x is not None for x in got), wait=round(max(wait)), late=len(late), last=round(s.arrived[-1] - t0) if s.arrived else None, toast=[(round(t - t0), x) for t, x in s.toasts[nt:]], log=s.lines[nl:], t0=t0)
    # ---- Android
    def sget(s, ref): return super().sget(ref)
    def android(s, c, name, params, ret, v, sig):
        k = c.split('/')[-1] + '.' + name; o = v[0] if v else None
        if k == 'System.getProperties': return s.props
        if k in ('SystemClock.elapsedRealtime', 'System.currentTimeMillis'): return int(s.t)
        if k == 'SystemClock.elapsedRealtimeNanos': return int(s.t * 1e6)
        if k in ('Thread.sleep', 'SystemClock.sleep'): s.sleeps.append((s.looper, v[0])); s.advance(v[0]); return
        # files, log, settings
        if c == 'java/io/File': return {'<init>': lambda: o.f.update(n=v[-1]), 'exists': lambda: int(o.f['n'] in s.files), 'delete': lambda: 1}[name]()
        if k == 'Environment.getExternalStoragePublicDirectory': return Obj('Ljava/io/File;', n='Download')
        if k == 'FileWriter.<init>': o.f['d2'] = v[1].f['n']; return
        if k == 'Writer.write' or k == 'FileWriter.write': s.lines.append(v[1].rstrip('\n').split(' ', 1)[1]); return
        if k in ('Writer.close', 'FileWriter.close', 'BufferedReader.close', 'Log.i'): return 0
        if k == 'FileReader.<init>': o.f['n'] = v[1]; return
        if k in ('BufferedReader.<init>',): o.f['l'] = ['MemTotal: 1 kB', 'MemAvailable:   %d kB' % (s.mem * 1024)] if 'n' in v[1].f and 'meminfo' in v[1].f['n'] else list(v[1].f.get('l', [])); return
        if k == 'BufferedReader.readLine': return o.f['l'].pop(0) if o.f['l'] else None
        if k == 'InputStreamReader.<init>': o.f['l'] = ['logcat line']; return
        if k == 'Runtime.getRuntime': return Obj('Lrt;')
        if k == 'Runtime.exec': s.dumps += 1; s.advance(100); return Obj('Lproc;')
        if k in ('Process.getInputStream', 'Process.destroy'): return Obj('Lstream;')
        if k == 'Pref.MenuValue': x = str(s.pref.get(v[0], -1)); return int(x) if x.lstrip('-').isdigit() else -1
        if k == 'Pref.MenuValueString': return str(s.pref.get(v[0], ''))
        if k == 'Pref.setKeyStringSync': s.pref[v[0]] = v[1]; return
        if k == 'add.setZSLFrames': return s.zsl
        if k == 'LensValue.GetCurrentLens': return s.lens
        if k == 'ActivityThread.currentApplication': return s.app
        if k == 'PreferenceManager.getDefaultSharedPreferences': return Obj('Lsp;')
        if k == 'SharedPreferences.getString': return str(s.pref.get(v[1], v[2]))
        if k == 'SharedPreferences.edit': return Obj('Led;')
        if c.endswith('SharedPreferences$Editor'):
            if name == 'commit': s.commits.append(s.t); return 1
            s.pref[v[1]] = v[2]; return o
        # reflection
        if k == 'Class.forName': return s.cls(v[0])
        if k in ('Class.getMethod', 'Class.getDeclaredMethod'):
            if o.name == 'Landroid/hardware/vivocamera/VivoCameraManager;' and not s.has40: raise JThrow('Ljava/lang/NoSuchMethodException;', v[1])
            return Obj('Lmeth;', c=o.name, n=v[1])
        if k in ('Class.getDeclaredField', 'Class.getField'): return Obj('Lfield;', c=o.name, n=v[1])
        if k.endswith('.setAccessible'): return
        if k == 'Method.invoke': return s.reflect(o.f['c'], o.f['n'], v[1], v[2].a if v[2] else [])
        if k == 'Class.getDeclaredFields': return s.arr('Lfield;', [Obj('Lfield;', n=x) for x in 'b'])
        if k == 'Field.get': return v[1].f.get(o.f['n']) if isinstance(v[1], Obj) else None
        if k.startswith('Field.get'): return 0
        if c == 'TemporalBinning$N': return 1024 if ret == 'I' else None          # native: register black level
        # threads / UI
        if k in ('Looper.getMainLooper',): return Obj('Llooper;', n='main')
        if k == 'Looper.myLooper': return s.looper_obj(s.looper)
        if k == 'Handler.getLooper': return s.looper_obj(o.f['looper'])
        if k == 'Handler.<init>': o.f['looper'] = 'main'; return
        if k == 'Handler.post': s.mainq.append(v[1]); s.show(v[1]); return 1
        if k == 'Thread.<init>': o.f['r'] = v[1]; return
        if k == 'Thread.start': r = o.f['r']; s.at(1, lambda: s.invoke('interface', 'Ljava/lang/Runnable;', 'run()V', 'run', [], 'V', [r])); return
        if k == 'Toast.makeText': s.toasts.append((s.t, v[1])); return Obj('Lt;')
        if k == 'Toast.show': return
        if k in ('Dialog.getContext',): return Obj('Lctx;')
        if k in ('Process.myPid',): return 1
        if k in ('Process.killProcess', 'System.exit'): s.exited = s.t; return
        # camera
        if c == 'android/media/Image':
            return {'getWidth': lambda: 8192, 'getHeight': lambda: 6144, 'getTimestamp': lambda: o.f['ts'], 'getPlanes': lambda: s.arr('Lplane;', [Obj('Lplane;')]), 'close': lambda: o.f.update(open=0)}[name]()
        if c == 'android/media/Image$Plane': return Obj('Lbb;') if name == 'getBuffer' else 16384
        if k == 'png.<init>': o.f['img'] = v[1]; return
        if k == 'png.d': return o.f['img'].f['ts']
        if k == 'png.close': o.f['img'].f['open'] = 0; return
        if k == 'prw.d': return o.f['ts']
        if k == 'CameraCaptureSession.captureBurst':
            for r in v[1].f['d']: s.queue('F', v[2], r)
            return 1
        if k == 'CameraCaptureSession.capture': s.queue('D' if v[1].f.get('dec') else 'F', v[2], v[1]); return 1
        if k == 'CameraCaptureSession.getDevice': return Obj('Landroid/hardware/camera2/CameraDevice;')
        if k == 'CameraDevice.getId': return s.lens
        if k == 'CameraDevice.createCaptureRequest': return Obj('Landroid/hardware/camera2/CaptureRequest$Builder;', keys={}, tg=[])
        if c == 'android/hardware/camera2/CaptureRequest$Builder':
            if name == 'build': return Obj('Landroid/hardware/camera2/CaptureRequest;', keys=dict(o.f['keys']), dec=int(any(x is s.p.get('X96Y413') or getattr(x, 'cls', '') == 'Lysurf;' for x in o.f['tg'])))
            if name == 'set': o.f['keys'][jstr(v[1])] = v[2]; return
            if name == 'get': return o.f['keys'].get(jstr(v[1]))
            if name == 'addTarget': o.f['tg'].append(v[1]); return
            return
        if k == 'ImageReader.acquireNextImage': return s.reader.pop(0) if s.reader else None
        if k == 'ImageReader.getSurface': return Obj('Lysurf;' if o is s.p.get('X96Y413') else 'Lsurf;')
        if k == 'CaptureRequest$Key.<init>': o.f['msg'] = v[1]; return
        if k == 'CaptureRequest.get': return o.f['keys'].get(jstr(v[1]))
        if k in ('CaptureResult.get', 'TotalCaptureResult.get'):
            n = v[1].f['msg']; return Box('Long', o.f['ts']) if 'TIMESTAMP' in n else Box('Long', int(s.E * 1e6)) if 'EXPOSURE_TIME' in n else Box('Integer', 100) if 'SENSITIVITY' in n else None
        if k == 'Pair.<init>': o.f.update(first=v[1], second=v[2]); return
        s.unknown.add(k + '(' + ''.join(params) + ')' + ret)
        if name == '<init>' or ret == 'V': return
        return 0 if ret in 'IJZBSCFD' else ('' if ret == 'Ljava/lang/String;' else Obj(ret))
    _loop = {}
    def looper_obj(s, n): return s._loop.setdefault(n, Obj('Llooper;', n=n))
    def show(s, r):      # main thread: acquire.run() with X96TOAST365 set shows the toast
        x = s.p.pop('X96TOAST365', None)
        if x: s.toasts.append((s.t, x))
    def reflect(s, c, n, o, a):
        if c.endswith('VivoCameraManager;'):
            if n == 'getInstance': return Obj('Lvivo;')
            s.t += 0.4
            if n == 'getInfo': return Box('Integer', s.key)
            if n == 'setValue': assert a[0].v == 40; s.key = a[1].v; s.keylog.append((s.t, s.looper, s.key)); return
        if c.endswith('x96zoom;') and n == 'stopinfo': return s.stopinfo
        if n == 'currentApplication': return s.app
        if n in ('postDelayed',): s.at(a[1].v, lambda: s.show(a[0])); return Box('Boolean', 1)
        s.unknown.add('reflect %s.%s' % (c, n)); return None


bad = 0
def check(name, got, want):
    global bad; ok = got == want; bad += not ok; print('%-78s %s%s' % (name, 'ok   ' if ok else 'WRONG', got if ok else '%s\n%84sexpected %s' % (got, '', want)))


# ---------------------------------------------------------------- shots
R17, OLD17 = 'F' * 17 + 'gg', 'F' * 9 + 'gg' + 'F' * 8
def line(r, text): return [x for x in r['log'] if text in x]
def shots(p, n=2, **k): return [p.shot(**k) for _ in range(n)]
def s_order(r): return r['order']
def seen(r): return (r['order'], r['frames'], r['late'])
print('--- shots (F = our 50 MP frame, g = one of the two frames of GCam, D = 418)')
for lens in '3', '5', '4', '9':
    p = Phone(lens); a, b, c = shots(p, 3); d = 'D' if lens in '35' else ''; new = OLD17 if OLD else R17; cold = d + (new if lens in '35' else OLD17)
    check('cam %s first / second / third shot' % lens, [seen(x) for x in (a, b, c)], [(cold, 17, 0), (new, 17, 0), (new, 17, 0)])
    if not OLD: check('   message: once per shot, when the last frame arrives', [[t for t, _ in x['toast']] == [x['last']] for x in (a, b, c)], [True] * 3)
    p.reopen(lens); a, b = shots(p); check('   opened again (lens switch), two shots', [a['order'], b['order']], [cold, new])
for E in 33, 67, 125, 250:
    p = Phone('5', E=E); p.shot(); r = p.shot(); t = r['toast'][0][0]; q = Phone('5', E=E); q.shot(limit=500); w = q.shot(limit=500)
    print('    exposure %3d ms: last frame %4d ms, message %4d ms after the press; GCam waits %4d ms for its own frame; with the old 500 ms limit %d of its frames would be dropped' % (E, r['last'], t, r['wait'], w['late']))
    check('   exposure %d ms: all 17 frames, nothing late' % E, seen(r)[1:], (17, 0))
p = Phone('3', he=1); p.p['X96PSZ'] = Box('Long', 15); r = p.shot(); print('    HDR+E first:', seen(r))
if not OLD:
    p = Phone('3', files=['x96_burst467_off.txt']); a, b = shots(p); check('x96_burst467_off.txt = as 466', [a['order'], b['order'], b['frames']], ['D' + OLD17, OLD17, 17])
    check('   message then at the last frame GCam takes, once', len(b['toast']), 1)
    p = Phone('3'); p.shot(); p.drop = {5}; b = p.shot(); p.drop = set(); c, d = shots(p)
    check('second shot loses frame 5: asked for again, photo complete', (b['order'], b['frames'], b['late'], len(b['toast'])), (R17 + 'F', 17, 0, 1))
    check('   message only when the replacement is in', b['toast'][0][0], b['last'])
    check('   after that 9 at once for this app run (418 again on the next shot, as before)', [c['order'], d['order'], c['frames'], d['frames']], ['D' + OLD17, OLD17, 17, 17]); check('   and the log says so', len(line(c, 'a frame was lost on this lens in this app run')), 1)
    p.reopen('5'); a = p.shot(); p.reopen('3'); b, c = shots(p); check('   other lens not affected, back on the first one: still 9', [a['order'], b['order'], c['order']], ['D' + R17, 'D' + OLD17, OLD17])
    p = Phone('3'); p.drop = set(range(1, 12)); a = p.shot(); p.drop = set(); check('first shot loses 11 of 17: all asked for again (limit 12)', (a['order'].count('F'), a['frames']), (28, 17))
    p = Phone('4'); p.drop = {2}; a = p.shot(); p.drop = set(); b, c = shots(p); check('14 mm, first shot loses a frame: photo complete, later shots 9 at once', [a['frames'], b['order'], c['order']], [17, OLD17, OLD17])
    for mem, n in (9000, 17), (1932, 17), (1500, 12), (900, 6):
        p = Phone('3', mem=mem); p.shot(); r = p.shot(); m = line(r, 'X96_347') ; check('free memory %d MB: %d at once, rest one by one, 17 in total' % (mem, n), (r['order'].index('g'), r['order'].count('F'), r['frames'], bool(m)), (n, 17, 17, n < 17))
    p = Phone('3', zsl=13); p.shot(); r = p.shot(); check('13 ZSL frames in the XML', (r['order'], r['frames']), ('F' * 15 + 'gg', 15))
    p = Phone('5', manual=125, E=125); p.shot(); r = p.shot(); check('manual shutter 1/8 s', (r['order'], r['frames'], r['late']), (R17, 17, 0))
    p = Phone('5', manual=250, E=250); p.shot(); r = p.shot(); check('manual shutter 1/4 s', (r['order'], r['frames'], r['late']), (R17, 17, 0))
p = Phone('5', manual=1000, E=1000); p.shot(); r = p.shot(); print('    manual shutter 1 s:', seen(r), 'toast', r['toast'], 'wait', r['wait']); L1 = r

# ---------------------------------------------------------------- key 40
print('--- key 40: waiting time (ms) by thread, value at the end')
OPEN = 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'
class App(Phone):
    """GCam's life cycle around our hooks"""
    def apply(s, a, b): return s.call(OPEN, s.new('Lacquire;'), a, b)
    def on_thread(s, name, f):
        l, s.looper = s.looper, name; n = len(s.sleeps); r = f(); s.looper = l; return sum(x[1] for x in s.sleeps[n:]), r
    def first(s): return s.on_thread('cam', lambda: s.call('Lacquire;->run()V', s.new('Lacquire;')))[0]           # Lpee;->b: run(), then open
    def open(s, lens): s.p['GetCurrentLens'] = lens; s.lens = lens; return s.on_thread('cam', lambda: s.apply('open', '0'))[0]
    def session(s):                                                                                              # the gate() in front of the 50 MP session
        return s.on_thread('cam', lambda: s.call('Lacquire;->gate()Ljava/lang/Object;'))[0] if s.over['Lacquire;->on()Z']() else 0
    def stop(s, switch): s.stopinfo = 'X96_451 stop: finishing=false changingConfig=%s configMask=0x0' % ('true' if switch else 'false'); return s.on_thread('main', lambda: s.apply('exit', 'x'))[0]
    def start(s): return s.on_thread('main', lambda: s.apply('resume', 'x'))[0]
def at_open(a, gap=120):
    """value and its age when openCamera / the session comes"""
    return a.key, round(a.t - (a.keylog[-1][0] if a.keylog else -1e9)) >= 199
for res, want in (50, 1), (12, 0):
    m = '50 MP' if res == 50 else 'DCG'
    for key0 in 0, 1:
        a = App('3', res=res, key=key0); w = [a.first(), a.open('3')]; k = at_open(a); w.append(a.session()); print('    %-5s app start, key was %d: %s' % (m, key0, w)); check('   right value, at least 200 ms old at the open', k, (want, True))
        if not OLD: check('   waits only if the value was wrong', sum(w), 200 if key0 != want else 0)
    a = App('3', res=res); a.first(); a.open('3'); a.session(); a.advance(5000)
    for to in '5', '4', '9', '3':
        gap = {'5': 160, '4': 300, '9': 130, '3': 60}[to]; ts = a.t; n = len(a.keylog); w = [a.stop(True)]; a.advance(gap); w += [a.start(), a.open(to)]; k = at_open(a); g = a.t - ts; w.append(a.session())
        check('%s lens switch to cam %s, open asked %d ms after the stop: waits %s, opened after %d' % (m, to, gap, w, g), (k, sum(w) <= max(0, 150 - gap) if not OLD else 1, g >= 149, len(a.keylog) - n if not OLD else 0), ((want, True), 1, True, 0)); a.advance(3000)
    n = a.stop(False); a.advance(4000); check('%s leave the app: main thread waits %d ms, key back to 0' % (m, n), (a.key, n if not OLD else 0), (0, 0))
    w = [a.start()]; a.advance(90); w.append(a.open('3')); k = at_open(a); w.append(a.session()); check('%s back in the app: waits %s' % (m, w), k, (want, True))
    if not OLD: check('   main thread does not wait; camera thread only the rest', (w[0], w[1] <= 111, w[2]), (0, True, 0))
a = App('3', res=50); a.first(); a.open('3'); a.session(); a.advance(4000); a.stop(True); a.advance(130); a.start(); w = a.open('1'); check('50 MP, switch to the front camera: key 0, waits %d' % w, (at_open(a), w >= 200 - 1), ((0, True), True)); a.advance(3000)
a.stop(True); a.advance(130); a.start(); w = a.open('3'); check('   and back to 35 mm: key 1, waits %d' % w, (at_open(a), w >= 200 - 1), ((1, True), True))
a = App('3', res=50, key40=False); a.first(); a.open('3'); check('phone without key 40: no crash, nothing written', a.keylog, [])
if not OLD:
    a = App('3', res=50, files=['x96_wait467_off.txt']); w = [a.first(), a.open('3'), a.session()]; a.advance(4000); w2 = [a.stop(True)]; a.advance(130); w2 += [a.start(), a.open('5'), a.session()]
    check('x96_wait467_off.txt: waits as 466', [w, w2], [[200, 200, 200], [200, 200, 200, 200]])
    # stale read-back (X96_001): the value just written is not visible for 150 ms; stop and start right after each other
    class Stale(App):
        def reflect(s, c, n, o, x):
            if n == 'getInfo':
                v = 0
                for tt, _, kk in s.keylog:
                    if tt <= s.t - 150: v = kk
                return Box('Integer', v)
            return super().reflect(c, n, o, x)
    a = Stale('3', res=50); a.first(); a.open('3'); a.session(); a.advance(5000); a.stop(False); a.advance(20); a.start(); a.advance(30); a.open('3'); check('stop + start within 20 ms with a slow read-back: 1 is written again, 200 ms old', at_open(a), (1, True))
    # two threads at once: start() on the main thread, open() on the camera thread, all orders of their steps
    worst = 999
    for seed in range(1500):
        a = App('3', res=50); a.p['X96K40'] = Box('Integer', 1); a.p['x96g'] = 'x96g'; rnd = random.Random(seed); a.key = 0
        import threading
        class Two:
            def __init__(z): z.lock = threading.Condition(); z.turn = 0; z.alive = {1, 2}
            def step(z, me):
                with z.lock:
                    z.turn = rnd.choice(sorted(z.alive)); z.lock.notify_all()
                    while z.turn != me: z.lock.wait()
            def done(z, me):
                with z.lock: z.alive.discard(me); z.turn = min(z.alive) if z.alive else 0; z.lock.notify_all()
        z = Two(); who = threading.local(); base = a.reflect; asleep = {}
        def refl(c, n, o, x):
            z.step(who.i); return base(c, n, o, x)
        a.reflect = refl; oa = a.android
        def andr(c, name, params, ret, v, sig):
            if name in ('sleep',) and c.endswith(('Thread', 'SystemClock')):      # time passes for both
                end = a.t + v[0]
                while a.t < end: a.t += 1; z.step(who.i) if len(z.alive) > 1 else None
                return
            return oa(c, name, params, ret, v, sig)
        a.android = andr; out = {}
        def run(i, f):
            who.i = i
            with z.lock:
                while z.turn != i: z.lock.wait()
            f(); out[i] = a.t; z.done(i)
        t1 = threading.Thread(target=run, args=(1, lambda: a.call('LX96Key;->set(IZ)Ljava/lang/Object;', 1, 0))); t2 = threading.Thread(target=run, args=(2, lambda: a.call('LX96Key;->set(IZ)Ljava/lang/Object;', 1, 1)))
        t1.start(); t2.start()
        with z.lock: z.turn = rnd.choice((1, 2)); z.lock.notify_all()
        t1.join(); t2.join(); change = [t for t, _, k in a.keylog if k == 1][0]; worst = min(worst, out[2] - change); assert a.key == 1
        if seed > 400 and worst < 190: break
    check('two threads at once, 1500 orders: camera thread leaves with the value at least 199 ms old', worst >= 199, True)

# ---------------------------------------------------------------- log
print('--- log')
def life(a):
    a.first(); a.open('3'); a.session(); a.shot(); a.advance(500); a.stop(True); a.advance(130); a.start(); a.open('5'); a.session(); a.shot(); a.stop(False); a.advance(3000)
a = App('3', log='1'); life(a); n1 = len(a.lines); d1 = a.dumps; print('    log on : %d lines, %d logcat dumps' % (n1, d1))
b = App('3', log='0'); life(b); print('    log off: %d lines, %d logcat dumps' % (len(b.lines), b.dumps))
if not OLD:
    check('log on writes, log off writes nothing and starts no logcat', (n1 > 150, d1, len(b.lines), b.dumps), (True, 1, 0, 0))
    same = lambda x: (x.order, round(x.t), x.key, sorted(k for k in x.p if k not in ('X96LC258', 'x96p', 'X96EXIT259', 'x96_logcat258_off.txt')))
    check('   everything else the same with and without the log', [same(b)[0], same(b)[2], set(same(a)[3]) ^ set(same(b)[3])], [same(a)[0], same(a)[2], set()])
    c = App('3', log='1'); life(c); c.p['x96g'] = 'x96g'; dlg = Obj('Landroid/app/Dialog;'); c.impl = 1
    c.call('Lacquire;->log225(Landroid/content/DialogInterface;)V', dlg); n = len(c.lines); s1 = (c.pref['x96_log_level'], c.call('Lacquire;->lvl225()I'), c.toasts[-1][1], c.lines[-1]); c.shot(); m = len(c.lines) - n
    c.call('Lacquire;->log225(Landroid/content/DialogInterface;)V', dlg); s2 = (c.pref['x96_log_level'], c.call('Lacquire;->lvl225()I'), c.toasts[-1][1], c.lines[-1]); c.shot()
    check('Log button: off', (s1, m), (('0', 0, 'X96 log: Off', 'X96 log: Off'), 0)); check('Log button: on again', (s2, len(c.lines) - n - m > 60, 'x96g' in c.p), (('1', 1, 'X96 log: On (Download/x96.txt)', 'X96 log: On (Download/x96.txt)'), True, False))
    for v, want in ('0', 0), ('1', 1), ('2', 0), ('-1', 0), ('', 0): c = App('3', log=v); check('setting x96_log_level = %r' % v, c.call('Lacquire;->lvl225()I'), want)
    c = App('3', log='0'); del c.p['X96LOG224']; c.app = None; x = c.call('Lacquire;->lvl225()I'); c.app = Obj('Landroid/app/Application;'); c.pref['x96_log_level'] = '1'; check('asked before the settings are there: not remembered as off', (x, c.call('Lacquire;->lvl225()I')), (0, 1))

# ---------------------------------------------------------------- menu, switches, restart
print('--- menu, switches, restart')
txt = ''.join(m[2] for m in Phone().m.values()); own = {k.split(';')[0] for k in Phone().m}
if not OLD:
    check('Experimental: no button, no class, no menu settings', ['"Experimental"' in txt, 'LX96E' in own or 'LX96E;' in txt, 'x96_exp' in txt], [False, False, False])
    a = App('3'); a.call('Lacquire;->mode217(Landroid/app/Activity;)V', Obj('Landroid/app/Activity;')); print('    menu calls:', sorted(x for x in a.unknown if 'Builder' in x))
a = App('3', files=['x96_tele379_off.txt', 'x96_session396_off.txt']); a.pref.update({'x96_burst467_off': 1, 'x96_wait467_off.txt': 1, 'x96_burst467_off.txt': 1})
check('switches: file in Download works', [a.call('Lacquire;->flag154(Ljava/lang/String;)Z', x) for x in ('x96_tele379_off.txt', 'x96_session396_off.txt', 'x96_retry185_off.txt')], [1, 1, 0])
if not OLD: check('   settings of the same name are ignored', [a.call('Lacquire;->flag154(Ljava/lang/String;)Z', x) for x in ('x96_burst467_off.txt', 'x96_wait467_off.txt')], [0, 0])
a = App('3'); a.p['X96RES'] = '1'; t0 = a.t; a.call('Lacquire;->rst()V'); check('50 MP <-> DCG restart: settings saved, then closed after %d ms' % (a.exited - t0), (len(a.commits), bool(a.commits) and a.commits[0] <= a.exited, a.exited - t0), (1, True, 300 if OLD else 0))
print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))

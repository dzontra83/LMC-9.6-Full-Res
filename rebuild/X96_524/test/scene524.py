"""X96_524: finished photos -> examples for GCam's list of scenes (native/own524.inc), and the test with every photo left out. Needs numpy, opencv, PIL. The photos are the owner's and are not in here.
python3 scene524.py make APK PHOTOS OUT.inc      PHOTOS: a folder with the photos as they came out of the camera, G_*.jpg good, B_*.jpg not so good
python3 scene524.py test APK PHOTOS              how near GCam comes to the wanted brightness when the photo itself (and what was taken within 90 s) is not among the examples
python3 scene524.py log X96.TXT                  what 524 and later write to the log: "X96_524 scene, room: .. numbers <88 bytes>", the exact scene, no photo needed

From a photo back to the light: the tone curve of the settings undone (top523.py), GCam's local lift undone with the photo's own HDR gain map, the colour matrix of its report undone; scaled so that its mean is what the report says.
Then cut into the 28 numbers as GCam does it (0x5a83184, 0x5a83b70). Against the reports of 84 photos: brightness off by 3.4 of 255, in little light 3.9.
What a photo is to get: the brightness it got, on GCam's scale (T of the highlights and of the room at their exposures, a line over the logarithm of the exposure), without the -0.3 EV of the settings."""
import io, re, sys
from pathlib import Path
from zipfile import ZipFile
import cv2, numpy as np
from PIL import Image
ME = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path[:0] = [str(ME.parents[1] / 'X96_523/test'), str(ME.parents[2] / 'tools/gcam_shotlog')]
from top523 import NIGHT, OWNER, top
Image.MAX_IMAGE_PIXELS = None
REC = np.dtype([('T', '<f4'), ('sb', '<f4'), ('b', '<f4'), ('clip', '<f4'), ('tag', '<i4'), ('P', '<f4'), ('c6', '<f4'), ('c7', '<f4'), ('h', '<i2', 28)])
EV = 2 ** -.3; FLOOR = 98.; NEW = '20261230_2200'                                      # the owner's EV; no goal under this; from here on his phone had the tone curve of 523
# not so good ones of 30 Dec 2026, 23:23, that were only too bright: they get what the good ones of the same place got. (Of the others the light or the sun was the trouble, that is 521 to 523.)
ROOM, KITCHEN = ('1230_220853', '1230_220911', '1230_220918', '1230_220935'), ('1228_173136', '1229_223806', '1229_223851'); LIKE = {'1226_073734': ROOM, '1226_073747': ROOM, '1226_163927': ROOM, '1227_195919': KITCHEN}


# ---- GCam's list and its rule, as in native/learn524.h
def load(apk):
    with ZipFile(apk) as z: b = z.read('lib/arm64-v8a/libgcastartup.so')
    at = 0x1968fd0; assert b[at + 8:at + 12] == (150829195).to_bytes(4, 'little'), 'another list'; return np.frombuffer(b, REC, 23839, at + 24 + 5008 * 88 + 8)
h_ = (ME.parent / 'native/learn524.h').read_text(); COUNT = np.array([int(x) for x in re.search(r'COUNT\[2\]\[28\] = \{\s*\{(.*?)\},\s*\{(.*?)\}', h_, re.S).group(2).split(',')], np.int64); ASK, GET, BEND = (float(re.search(r'#define %s ([\d.]+)f' % k, h_)[1]) for k in ('ASK', 'GET', 'BEND'))
ramp = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1)
def taught(E, m=(ASK, GET), b=BEND): T = E['T'].astype(float); w = ramp(E['h'][:, 11] / 1024., 1.9, 2.4) * (1 - ramp(E['sb'], 1.8, 3.)) * np.where(E['tag'] == 1, 2 / 3., 1.); return np.where(T > 0, T + w * np.minimum(m[1] + b * (T - m[0]) - T, 0), T)
def like(a, D):
    d = np.abs(D['sb'] - a['sb']); c = np.clip(np.maximum(a['clip'], D['clip']), 0, 1); q = np.maximum(np.floor((1 - c) * 11 + .5).astype(int), 1); H = np.abs(a['h'].astype(np.int32)[None] - D['h'].astype(np.int32)); use = np.zeros((len(D), 28), bool)
    for o, n in ((0, 12), (12, 8), (20, 8)):
        for j in range(n): use[:, o + j] = (q >= 11) | (j <= (q * n) // 12)
    W = COUNT[None] * use; s = 1 / ((H * W).sum(1) / W.sum(1) / 1024. + .025); return np.where(d > 2, 0, s * np.clip((2 - d) * 2.5, 0, 1) * (D['tag'] == a['tag']))
def near(L, a): return slice(*np.searchsorted(L['sb'], [a['sb'] - 2, a['sb'] + 2]))
def mix(sg, T, so, To):
    top_ = max(sg.max(initial=0), so.max(initial=0)); w = lambda s: np.where(s >= .56 * top_, ((s / top_ - .56) / .44) ** 2, 0); g, o = w(sg), w(so); t = g.sum() + o.sum(); return ((g * T).sum() + (o * To).sum()) / t, o.sum() / t


# ---- a photo and its report
def report(t):
    g = lambda rx, s: (lambda m: float(m[1].rstrip('.')) if m else float('nan'))(re.search(rx, s)); i, j = t.find('AE results used by BuildPayloadBurstSpec'), t.find('AE results (from base frame)'); o = dict(faces=g(r'face count: +(\d+)', t), tet0=g(r'current TET: +([\d.]+)ms', t), sens=g(r'Estimated sensitivity: ([\d.]+)', t))
    for k, a in (('m', t[i:i + 1700] if i >= 0 else ''), ('b', t[j:j + 1700] if j >= 0 else '')):
        o[k] = dict(sb=g(r'log_scene_brightness: +(-?[\d.]+)', a))
        for x in ('short', 'long'): m = re.search(r'\b%s AE: +conf +(-?[\d.]+)/40 +top_match fingerprint 0x(\w+) +T-value: +(-?[\d.]+) +ideal_tet +([\d.]+)ms +final_tet +([\d.]+)ms' % x, a); o[k][x] = (float(m[1]), m[2], float(m[3]), float(m[4]), float(m[5])) if m else None
    o['bias'] = [float(a) for a in re.findall(r'adjusted long AE target brightness from ([\d.]+) to \d', t)]; N = r'(-?[\d.e+-]+)'; o['matrix'] = np.array([float(x) for x in re.findall(r'rgb2rgb\s+' + r'\s+'.join([N] * 9), t)[-1]]).reshape(3, 3); o['top'] = float((re.findall(r'New value: max_gain: ([\d.]+)', t) or ['1'])[-1].rstrip('.')); return o
def curve(p, n=4097):
    """the spline through GCam's 17 points"""
    c = 1.25 * np.array(list(p)[:16] + [1.]) - .25 * np.array(NIGHT); x = np.arange(17) / 16; h = 1 / 16; A = np.zeros((17, 17)); b = np.zeros(17); A[0, 0] = A[16, 16] = 1
    for i in range(1, 16): A[i, i - 1] = A[i, i + 1] = h / 6; A[i, i] = 2 * h / 3; b[i] = (c[i + 1] - 2 * c[i] + c[i - 1]) / h
    M = np.linalg.solve(A, b); t = np.linspace(0, 1, n); i = np.minimum((t * 16).astype(int), 15); u = (t - x[i]) / h; return np.maximum.accumulate((1 - u) * c[i] + u * c[i + 1] + h * h / 6 * (((1 - u) ** 3 - (1 - u)) * M[i] + (u ** 3 - u) * M[i + 1]))
lin = lambda s: np.where(s <= .04045, s / 12.92, ((s + .055) / 1.055) ** 2.4)
def photo(f):
    from gcam_shotlog import makernote, walk
    b = f.read_bytes(); o = report('\n'.join(x[2] for x in walk(makernote(str(f))) if x[1] == 's' and len(x[2]) > 500)); k = re.search(r'\d{8}_\d{9}', f.name)[0]; o.update(id=k, tag=f.name[0]); im = Image.open(io.BytesIO(b)); n = im.size; g = None
    for m in list(re.finditer(b'\xff\xd8\xff', b))[1:]:                                 # the gain map is the small picture of the same shape behind the photo
        try: j = Image.open(io.BytesIO(b[m.start():])); g = np.array(j.convert('L')) if 500 <= j.size[0] < n[0] and abs(j.size[0] / j.size[1] - n[0] / n[1]) < .02 else g
        except Exception: pass
    q = re.search(rb'hdrgm:GainMapMax="([\d.]+)"', b); hdr = max(2 ** float(q[1]) if q else o['top'], 1.0001); im.draft('RGB', (n[0] // 4, n[1] // 4)); s = np.array(im.convert('RGB')).astype(np.float32); w, h = 640, int(round(640 * s.shape[0] / s.shape[1]))
    s = np.clip(cv2.resize(s, (w, h), interpolation=cv2.INTER_AREA) / 255, 0, 1).astype(np.float16).astype(np.float32); t = curve(top(OWNER) if k > NEW else OWNER); mx = s.max(2); u = lin(s) * (lin(np.interp(mx, t + np.arange(len(t)) * 1e-9, np.linspace(0, 1, len(t)))) / np.maximum(lin(mx), 1e-6))[..., None]
    lift = 1. if g is None else (hdr ** cv2.resize(g.astype(np.float32) / 255, (w, h), interpolation=cv2.INTER_AREA).astype(np.float16).astype(np.float32) / hdr)[..., None]; u = np.maximum(((u * lift).reshape(-1, 3) @ np.linalg.inv(o['matrix']).T).reshape(s.shape), 0)
    o['light'] = cv2.resize(u, (320, int(round(320 * h / w))), interpolation=cv2.INTER_AREA).astype(np.float32); return o
def goal(o):
    q = o['b']; s, l = q['short'], q['long']
    if l[3] <= s[3] * 1.02: got, k = (o['bias'][-1] if o['bias'] else l[2]), 0
    else: k = (l[2] - s[2]) / np.log2(l[3] / s[3]); got = l[2] + k * np.log2(l[4] / l[3])
    return got - k * np.log2(EV)


# ---- light -> the 28 numbers
def slices(v, w, n):
    o = np.argsort(v); v, w = v[o], w[o]; c = np.concatenate([[0], np.cumsum(w)]); s = np.concatenate([[0], np.cumsum(w * v)]); k = n // 6; e = np.concatenate([[0], np.cumsum([.1 / k] * k + [.86 / (n - 2 * k)] * (n - 2 * k) + [.04 / k] * k)]) * c[-1]; S = np.interp(e, c, s); return np.diff(S) / np.diff(e)
def scene(o, light=None, run='m', veil=.03, sig=.35):
    l = o['light'] if light is None else light; h, w = l.shape[:2]; y, x = np.mgrid[0:h, 0:w]; u, v = ((x + .5) / w - .5) * 2, ((y + .5) / h - .5) * 2; W = np.exp(-(u * u + v * v) / (8 * sig * sig)).astype(np.float32); l = l + veil * np.median(l.max(2)); sb = o[run]['sb']; want = (np.exp(sb) - 1e-4) * o['tet0'] / 14.6 * o['sens'] * 1e-3; off = 10 / 32767.; m = l.max(2); a, b = -12., 12.
    for _ in range(18): s = np.exp((a + b) / 2); e = np.exp((np.log(m * s + off) * W).sum() / W.sum()) - off; a, b = ((a + b) / 2, b) if e < want else (a, (a + b) / 2)
    l = l * s; a = np.log(l.max(2) + off).ravel(); y = np.log(l @ np.array([77, 150, 29]) / 256 + off).ravel(); w_ = W.ravel(); mean = (a * w_).sum() / w_.sum(); c = cv2.resize(l, (w // 8, h // 8), interpolation=cv2.INTER_AREA); wc = cv2.resize(W, (w // 8, h // 8), interpolation=cv2.INTER_AREA); c = np.log(c.max(2) + off).ravel()
    r = np.zeros(1, REC)[0]; r['h'] = np.trunc(np.concatenate([slices(a, w_, 12) - mean, slices(y, w_, 8) - mean, slices(c, wc.ravel(), 8) - mean]) * 1024).astype(np.int32); r['sb'] = sb; r['tag'] = o['faces'] > 0; return r


# ---- the photos -> examples
def goals(P):
    W = {k: goal(o) for k, o in P.items() if o['tag'] == 'G' and o['b']['sb'] > -3.5}; W.update({k: float(np.mean([W[x] for x in v])) for k, v in LIKE.items() if k in P}); return {k: max(v, FLOOR) for k, v in W.items()}         # very dark ones out: there the longest exposure decides, not the list
def examples(P, W, V=12):
    """V views of each photo (a part of it, other blacks, other weight of the middle) that still have the lamp in them; scenes without faces learn from all, scenes with faces from photos with people only"""
    rng = np.random.default_rng(1); out, src = [], []
    for k, want in W.items():
        n = t = 0
        while n < V and t < V * 8:
            t += 1; o = P[k]; l = o['light']; p = {}
            if n: h, w = l.shape[:2]; f = rng.uniform(.72, 1); a, b = int(h * f), int(w * f * rng.uniform(.9, 1)); y, x = rng.integers(0, h - a + 1), rng.integers(0, w - b + 1); l = l[y:y + a, x:x + b]; p = dict(veil=float(rng.choice([0, .03, .06, .1])), sig=float(rng.choice([.3, .35, .45])))
            r = scene(o, l, 'b' if n % 2 else 'm', **p)
            if n and r['h'][11] / 1024. < 2.1: continue
            r['T'] = want; out.append(r); src.append(k); n += 1
    X, src = np.array(out), np.array(src); a = X.copy(); a['tag'] = 0; f = X['tag'] == 1; X, src = np.concatenate([a, X[f]]), np.concatenate([src, src[f]]); i = np.argsort(X['sb'], kind='stable'); return X[i], src[i]
def write(f, X):
    n = lambda v: (lambda s: s if '.' in s else s + '.')(('%.4f' % v).rstrip('0').rstrip('.'))
    f.write_text("/* the owner's photos as examples for the room's brightness: wanted brightness, light of the scene, burnt share, faces, the 28 numbers. Out of 20 of his photos (25 to 30 Dec 2026), 12 cut-outs of each; test/scene524.py makes them */\n" + ''.join('{%sf, %sf, 0, %d, {%s}},\n' % (n(r['T']), n(r['sb']), r['tag'], ', '.join(map(str, r['h']))) for r in X))
def apart(k, j): t = lambda x: int(x[5:7]) * 3600 + int(x[7:9]) * 60 + int(x[9:11]); return k != j and not (k[:4] == j[:4] and abs(t(k) - t(j)) < 90)
def lines(f):
    for l in open(f, errors='replace'):
        m = re.search(r'^(\d+) .*?X96_5\d\d scene, (room|highlights): ([\d.]+) ms.*?numbers ([0-9a-f]{176})', l)
        if m: yield int(m[1]), m[2], float(m[3]), np.frombuffer(bytes.fromhex(m[4]), REC)[0]


if __name__ == '__main__':
    if sys.argv[1] == 'log':
        for t, k, ms, r in lines(sys.argv[2]): print(t, '%-10s %8.2f ms  light %5.2f  burnt %.3f  faces %d  numbers' % (k, ms, r['sb'], r['clip'], r['tag']), *r['h'])
        sys.exit()
    L = load(sys.argv[2]); P = {o['id'][4:15]: o for o in map(photo, sorted(Path(sys.argv[3]).glob('[GB]_*.jpg')))}; W = goals(P); X, src = examples(P, W); print(len(P), 'photos,', len(W), 'with a goal,', len(X), 'examples, goals %.0f to %.0f' % (min(W.values()), max(W.values())))
    if sys.argv[1] == 'make': write(Path(sys.argv[4]), X); sys.exit()
    e, e0, s_ = [], [], []
    for k, want in W.items(): a = scene(P[k]); i = near(L, a); E = L[i]; sg = np.where(E['T'] > 0, like(a, E), 0); own = X[[apart(k, j) for j in src]]; t, s = mix(sg, taught(E), like(a, own), own['T'].astype(float)); e.append(t - want); s_.append(s); e0.append(mix(sg, E['T'], np.zeros(0), np.zeros(0))[0] - want); print('%s  wanted %5.1f  GCam %5.1f  taught %5.1f  (the owner\'s photos count %2.0f %%)' % (k, want, e0[-1] + want, t, 100 * s))
    e, e0 = np.array(e), np.array(e0); say = lambda x: '%.1f typical, %.1f at worst, mean %+.1f' % (np.median(abs(x)), abs(x).max(), x.mean()); print('left out, off by: GCam alone', say(e0), '| taught', say(e))

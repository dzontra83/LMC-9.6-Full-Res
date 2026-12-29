"""The two shaders of X9U_023 on Mesa (the camera's texture as a normal one): against the same sums in numpy, and on pictures.   python3 -I shader023.py [picture.png ...]   Needs gcc, libEGL, libGLESv2, numpy, OpenCV"""
import os, re, subprocess, sys, tempfile, cv2, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; SRC = HERE.parent / 'src'; T = Path(tempfile.mkdtemp())
subprocess.run(['gcc', '-O2', '-w', '-o', T / 'x', HERE / 'shader023.c', '-lEGL', '-lGLESv2'], check=True)
A, B = (SRC / 'X96Lut492.java').read_text(), (SRC / 'X96View023.java').read_text()
def text(s, n):
    e = re.search(r' %s = (.*?);\n' % n, s, re.S).group(1); return ''.join(m.group(1) if m.group(1) is not None else text(B, m.group(2)) for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|(?:X96View023\.)?([A-Z]+)\b', e)).replace('\\n', '\n')
flat = lambda s: s.replace('#extension GL_OES_EGL_image_external_essl3 : require\n', '').replace('samplerExternalOES', 'sampler2D')
(T / 'vs').write_text(text(A, 'VS')); (T / 'main').write_text(flat(text(A, 'FS'))); (T / 'look').write_text(flat(text(B, 'FS')))
W = np.array([.2126, .7152, .0722]); de = lambda v: np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4); en = lambda v: np.where(v <= .0031308, v * 12.92, 1.055 * np.maximum(v, 1e-9) ** (1 / 2.4) - .055)
N = {'4d': [1.0351, .0688, -.1039, -.0422, 1.0544, -.0122, -.0141, -.0929, 1.1070], '4n': [1.0247, .0295, -.0542, -.0128, 1.0646, -.0518, -.0247, -.0295, 1.0542], '5d': [1.4198, -.3637, -.0561, -.2849, 1.3084, -.0235, -.1503, -.0248, 1.1751], '5n': [1.2266, -.2058, -.0208, -.1857, 1.1462, .0395, -.0545, .0096, 1.0449]}
def gl(prog, rgb, w=None, h=None, haze=0, gain=0, m=N['4n']):
    H, Wd = rgb.shape[:2]; w, h = w or Wd, h or H; np.dstack([rgb, np.full((H, Wd), 255, np.uint8)]).tofile(T / 'i'); subprocess.run([T / 'x', T / 'vs', T / prog, str(Wd), str(H), T / 'i', str(w), str(h), T / 'o', *map(str, (haze, gain, 0, *m))], check=True); return np.fromfile(T / 'o', np.uint8).reshape(h, w, 4)[..., :3]
def sums(rgb, haze, gain, m):
    l = np.maximum(de(rgb / 255.) - haze, 0) / (1 - haze); r = np.maximum(l @ np.array(m).reshape(3, 3).T, 0); r *= ((l @ W) / np.maximum(r @ W, 1e-5))[..., None]; return 255 * en(np.minimum(r * gain / (1 + (gain - 1) * r.max(-1, keepdims=True)), 1))
def learn(px, iso):
    """X96View023.learn, a first picture"""
    l = (px.reshape(-1, 3) / 255.) ** 2; y = l @ W; s = np.sort(y); d = l[y <= s[len(y) // 100]].mean(0); h = min(.04 * max(.3, min(1.3, iso / 12750)), .92 * d.min()); return h, max(1, min(3, y.mean() * (1 - h) / max(y.mean() - h, 1e-6)))
if __name__ == '__main__':
    bad = 0; rng = np.random.default_rng(3); p = rng.integers(0, 256, (480, 640, 3), dtype=np.uint8); p[0, :256] = np.arange(256)[:, None]
    def ok(b, s): global bad; print('ok   ' if b else 'WRONG', s); bad += not b
    ok((gl('main', p) == p).all(), 'no veil to take off, no LUT: the same picture, to the last digit')
    for m in N:
        for h, g in (.0287, 1.96), (.05, 3), (0, 1), (.012, 1.1): d = np.abs(gl('main', p, haze=h, gain=g, m=N[m]) - sums(p, h, g, N[m])); ok(d.max() < 2.1 and (d > 1.1).mean() < 1e-4, 'colours %s, veil %.4f, x %.2f: largest difference %.2f of 255' % (m, h, g, d.max()))
    g0 = np.repeat(np.arange(256, dtype=np.uint8)[None, :, None], 3, 2); g0 = np.repeat(g0, 8, 0); r = gl('main', g0, haze=.0287, gain=1.96, m=N['5d'])[0].astype(int); ok((np.abs(r - r[:, :1]) <= 1).all() and (np.diff(r[:, 1]) >= 0).all() and r[0, 1] == 0 and r[255, 1] == 255, 'greys stay grey, never turn round, black 0, white 255')
    big = cv2.resize(rng.integers(0, 256, (18, 24, 3), dtype=np.uint8), (1440, 1080), interpolation=cv2.INTER_CUBIC); q = gl('look', big, 48, 36) / 255.; w = cv2.resize(de(big / 255.).astype(np.float32), (48, 36), interpolation=cv2.INTER_AREA); ok(np.abs(q ** 2 - w).max() < .02 and np.abs(q ** 2 - w).mean() < .003, 'the look at 48 x 36 places: mean difference %.4f in linear light' % np.abs(q ** 2 - w).mean())
    for f in sys.argv[1:]:
        f, iso, m = f.split(','); i = cv2.imread(f)[..., ::-1]; h, g = learn(gl('look', i, 48, 36), float(iso)); o = gl('main', i, haze=h, gain=g, m=N[m]); print(Path(f).name, 'ISO', iso, 'veil %.4f x %.2f' % (h, g)); cv2.imwrite(re.sub(r'\.\w+$', '_023.png', f), o[..., ::-1])
    print('ALL OK' if not bad else 'WRONG: %d' % bad); sys.exit(bad != 0)

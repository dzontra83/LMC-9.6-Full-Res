"""The light step of X96_529 in GCam's own finish on this computer (X96_523/test/finish523.py: both libraries out of the APKs, run by the ARM64 interpreter), against that of 528.
python3 light529.py XENIUS_X96_528_UNSIGNED.apk XENIUS_X96_529_UNSIGNED.apk [IMG.jpg ..]        needs gcc, numpy, opencv; for photos PIL
 1. not asked for (bit 8), and by day: the same picture as 528's library gives, bit for bit: lamps from far under to four times over the limit of the RAW, GR1 and GR3, the sun, photos
 2. asked for: strong lamps (twice over white) bit for bit as before; things a little over white end lower, at most 10 levels, and what was brighter stays brighter
 3. bright hair, made up, a tenth over the limit: its steps from pixel to pixel get smaller"""
import os, re, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
import numpy as np
ME = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(ME.parents[1] / 'X96_523/test'))
import finish523 as F
bad = 0
def ok(what, yes, more=''): global bad; bad += not yes; print('ok    ' if yes else 'WRONG ', what, more, flush=True)


with tempfile.TemporaryDirectory() as t:
    F.T = T = Path(t); [(T / n).write_bytes(ZipFile(sys.argv[2]).read('lib/arm64-v8a/' + n)) for n in ('libgcastartup.so', 'libx96light521.so')]; (T / 'old.so').write_bytes(ZipFile(sys.argv[1]).read('lib/arm64-v8a/libx96light521.so')); F.ENV = {**os.environ, 'GCAM': str(T / 'libgcastartup.so'), 'ARM': str(T / 'libx96light521.so')}
    s = (ME.parent / 'native/light529.c').read_text(); at = dict(re.findall(r'\b([A-Z]+) = (0x[0-9a-f]+)', s)); w = re.findall(r'\{(0x[0-9a-f]+), ', re.search(r'SITE\[6\]\[2\] = \{(.*?)\};', s).group(1)); b = s[s.index('IS[][2] = {'):]; w += re.findall(r'\{((?:0x[0-9a-f]+|[A-Z]+)(?: \+ \d+)?), 0x', b[:b.index('{0, 0}}')])
    (T / 'words522.inc').write_text('static const unsigned WORDS_[] = {%s, 0};\n' % ', '.join(hex(eval(k, {}, {a: int(v, 16) for a, v in at.items()})) for k in w)); assert len(w) == 47; F.cc('finish', '-DOURS', F.SRC / 'finish.c', F.SRC / 'a64.c'); OLD = {'ARM': str(T / 'old.so')}
    def three(r, a, e, yes): x, l = F.finish(r, a, {**e, **OLD, 'YES': yes}); y, m = F.finish(r, a, {**e, 'YES': yes}); z, n = F.finish(r, a, {**e, 'YES': str(int(yes) | 8)}); l[8] = m[8] = n[8] = 0; return x, y, z, l, m, n                                                      # 8: microseconds
    def order(x, z):                                                                       # what was brighter is not darker now: means of 200 steps
        a, c = (q.reshape(-1, 3)[:, 1].astype(float) for q in (x, z)); i = np.argsort(a, kind='stable'); a, c = a[i], c[i]; m = np.array([c[a == v].mean() for v in np.unique(a) if (a == v).sum() > 30]); return float(np.diff(m).min()) if len(m) > 1 else 0.
    for e, n in (({}, 'GR1'), ({'HALF': '16368'}, 'GR3')):
        for pk in (.15, .4, .6, 1.2, 4.):
            x, y, z, l, m, k = three(F.lamp(pk), F.LAMP, e, '7'); d = x.astype(int) - z; strong = l[6] > 1900
            ok('1./2. %s, lamp %.2f of the limit, %.2f times over white:' % (n, pk, l[6] / 1000), (x == y).all() and l == m and l[13] == k[13] == 0 and k[16] == 0 and ((x == z).all() if strong else d.min() >= -1 and 2 <= d.max() <= 10 and order(x, z) > -.5), 'not asked for the same; asked for %s' % ('the same' if (x == z).all() else 'at most %d levels lower in %.1f %%, order kept (%.2f)' % (d.max(), 100 * (d.max(2) > 1).mean(), order(x, z))))
    r, _, _ = F.sunny(); a = ['0x10', F.DAY[0], '0x14', F.DAY[1], '0x18', F.DAY[2], '0x4f4', 7.39, '0x44c', 6.58] + sum([[hex(0x390 + 4 * i), float(q)] for i, q in enumerate(F.DAYM.ravel())], []); x, y, z, *_ = three(r, a, {'SHADE': '3'}, '1'); ok('1. the sun by day: the same, also with bit 8 set by mistake', (x == y).all() and (x == z).all())
    import cv2
    g = np.random.default_rng(529); h = cv2.GaussianBlur(g.normal(size=(576, 768)).astype(np.float32), (0, 0), .8); h += cv2.warpAffine(h, np.float32([[1, .4, 0], [0, 1, 0]]), (768, 576), borderMode=cv2.BORDER_REFLECT) * .6; yy, xx = np.mgrid[0:576, 0:768]; L = (.25 + .82 * np.exp(-((xx - 384) ** 2 + (yy - 280) ** 2) / 2 / 120. ** 2)) * np.exp(h / h.std() * .09); r = np.minimum(L[..., None] * np.array([.758, 1, .345]), 1)
    x, y, z, l, *_ = three(r, ['0x10', 1.258, '0x14', .9008, '0x18', 2.352, '0x4f4', 1., '0x44c', -.99] + sum([[hex(0x390 + 4 * i), q] for i, q in enumerate((1.3347, -.2577, -.0431, -.1975, 1.1574, .0381, -.0578, -.8055, 1.8397))], []), {'SHADE': '0'}, '7'); st = lambda p: (np.abs(np.diff(p.astype(int), axis=1)).max(2)[200:360, 290:480] > 12).mean() * 100; ok('3. bright hair, %.1f %% of it at the limit, %.2f times over white:' % (100 * (L > 1).mean(), l[6] / 1000), (x == y).all() and st(z) < .8 * st(x), 'steps over 12 levels %.1f -> %.1f %%, brightest (99 %%) %s -> %s' % (st(x), st(z), np.percentile(x.reshape(-1, 3), 99, 0), np.percentile(z.reshape(-1, 3), 99, 0)))
    for f in map(Path, sys.argv[3:]):
        try: L, s, a, e = F.photo(f)
        except AttributeError: print('      ', f.name, 'has no gain map, left out'); continue
        v = '7' if a[a.index('0x44c') + 1] < 4 else '1'; r = F.hills(L, s); r = np.minimum(L if r is None else r, a[1]); x, y, z, l, *_ = three(r, a, e, v); d = np.abs(x.astype(int) - z).max(2)
        ok('1./2. %s, %s:' % (f.name, 'evening' if v == '7' else 'by day'), (x == y).all() and ((x == z).all() if v == '1' else (d > 3).mean() < .01 and d.max() <= 14), 'not asked for the same; asked for: %.2f %% of the photo changed by more than 3 levels, at most %d' % (100 * (d > 3).mean(), d.max()))
print('all right' if not bad else '%d WRONG' % bad); sys.exit(bad)

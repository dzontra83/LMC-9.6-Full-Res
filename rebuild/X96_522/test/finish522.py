"""X96_522 together with GCam's own finish, on this computer: both libraries come out of the APK and are run by the ARM64 interpreter in finish/.
python3 finish522.py XENIUS_X96_522_UNSIGNED.apk [-p] [IMG.jpg ..]     needs gcc and numpy; for photos also opencv and PIL. -p: the photos only
 1. the switch: a word of GCam's library changed, or memory that may not be written: no, and nothing is changed
 2. lamps on a wall, made up, from far under the limit of the RAW to four times over it, in the finish with integers (GR1, SR) and with half floats (GR3): switched off = GCam alone; on: no yellow patch; memory given back
 3. GR3: the photo is laid on a bright frame, the light over that frame's white comes from a dark one (Bento), GCam presses it together 8 times: the lamp's patch must get its shape back
 4. a black screen under the lamp, its light in the RAW no more than the noise, with an error of the black level (green here, red there): bit 2 of the switch takes the stains out, a brown cupboard beside it stays brown
 5. three photos at once: the same as each alone
 6. photos: turned back into linear light with their own HDR gain map, then through GCam's finish as it is and with ours. A JPEG has no light any more where it was cut, so mostly nothing goes over white: the same bit for bit then.
    Its flat places get a smooth hill of light after that, made up (2.2 times for warm light, 5 times for white): IMG-now-new.png, GCam left, ours right.
    Evening and indoors (the report's log_scene_brightness under 4): the dark places too"""
import io, os, re, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
import numpy as np
ME = Path(__file__).resolve().parent; SRC = ME / 'finish'; CF = '-O2 -march=native -fexcess-precision=16 -ffp-contract=off -fno-strict-aliasing -w'.split(); bad = 0
LU = np.array([.299, .587, .114]); WB = np.array([1.54785156, 1., 2.59960938]); LAMP = ['0x10', 1.40714, '0x14', .909091, '0x18', 2.36328]                                 # the photo of 29 Dec 19:55:06


def ok(what, yes, more=''): global bad; bad += not yes; print('ok    ' if yes else 'WRONG ', what, more, flush=True)
def cc(out, *a): subprocess.run(['gcc', *CF, '-I', str(T), '-o', str(T / out), *map(str, a), str(SRC / 'elf.c'), str(SRC / 'bt.c'), '-lm'], check=True)
def finish(r, args=(), env={}, name='x'):
    """r: linear light as in the RAW, 1 = its limit. -> the finished picture, what our library said"""
    h, w = r.shape[:2]; np.clip(np.round(r * 15344 + 1024), 0, 65535).astype(np.uint16).transpose(2, 0, 1).tofile(T / (name + '.u16'))
    p = subprocess.run([T / 'finish', T / (name + '.u16'), str(w), str(h), T / (name + '.rgb'), '8', *map(str, args)], capture_output=True, text=True, env={**ENV, 'YES': '7', **env}); assert p.returncode == 0, p.stderr[-600:]
    return np.fromfile(T / (name + '.rgb'), np.uint8).reshape(h, w, 3), [int(x) for x in re.findall(r'521: said ([-\d ]+), memory left mapped (-?\d+)', p.stderr)[-1][0].split()] + [int(re.findall(r'mapped (-?\d+)', p.stderr)[-1])]
def lamp(peak, w=768, h=576, col=(1.28, 1., .55), wall=.02):
    y, x = np.mgrid[0:h, 0:w].astype(float); u, v = (x / w - .5) / .075, (y / h - .42) / .11; q = u * u + v * v; g = wall * (1 + .5 * np.exp(-q / 40)) + peak * np.exp(-q / 2) + .1 * min(peak, 1) * np.exp(-q / 18)
    return np.minimum(g[..., None] * (1 + .04 * np.sin(x / 9) * np.sin(y / 13))[..., None] * np.array(col) / WB, 1)
def lampfree(peak, w=768, h=576, col=(1.28, 1., .55), wall=.02):
    """the lamp of lamp() without a limit"""
    y, x = np.mgrid[0:h, 0:w].astype(float); u, v = (x / w - .5) / .075, (y / h - .42) / .11; q = u * u + v * v; g = wall * (1 + .5 * np.exp(-q / 40)) + peak * np.exp(-q / 2); return g[..., None] * np.array(col) / WB
def gainmap(f):
    from PIL import Image
    b = f.read_bytes(); n = Image.open(f).size; g = None
    for m in list(re.finditer(b'\xff\xd8\xff', b))[1:]:
        try: j = Image.open(io.BytesIO(b[m.start():])); g = np.array(j.convert('L')) if 500 <= j.size[0] < n[0] and abs(j.size[0] / j.size[1] - n[0] / n[1]) < .02 else g
        except Exception: pass
    return g
def photo(f, w=1360):
    """a photo of the owner, back in linear light, with the numbers of its own report"""
    import cv2; from PIL import Image
    sys.path.insert(0, str(ME.parents[2] / 'tools/gcam_shotlog')); d = T / 'rep'; d.mkdir(exist_ok=True); subprocess.run([sys.executable, str(ME.parents[2] / 'tools/gcam_shotlog/gcam_shotlog.py'), str(f), '--out', str(d)], capture_output=True); t = sorted(d.glob(f.name[:-4] + '*.txt'))[0].read_text('latin1')
    N = r'(-?[\d.e+-]+)'; g = np.array([float(x) for x in re.findall(r'Channel gains at FinishRaw: \{([^}]*)\}', t)[-1].split(',')][:3]); m = np.array([float(x) for x in re.findall(r'rgb2rgb\s+' + r'\s+'.join([N] * 9), t)[-1]]).reshape(3, 3); hdr = max(1, float(re.findall(r'Final HDR ratio:\s+([\d.]+)', t)[-1])); lsb = float(re.findall(r'log_scene_brightness:\s+(-?[\d.]+)', t)[-1])
    im = np.array(Image.open(f)).astype(np.float32); h = int(round(w * im.shape[0] / im.shape[1] / 4)) * 4; s = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA) / 255; k = cv2.resize(gainmap(f).astype(np.float32) / 255, (w, h)); l = np.where(s <= .04045, s / 12.92, ((s + .055) / 1.055) ** 2.4) * (hdr ** k)[..., None] / hdr
    y, x = np.mgrid[0:h, 0:w]; sh = 1 + .9 * ((x / (w - 1) * 2 - 1) ** 2 * .64 + (y / (h - 1) * 2 - 1) ** 2 * .36); r = np.maximum((l.reshape(-1, 3) @ np.linalg.inv(m).T).reshape(l.shape), 0) / g / sh[..., None]
    b = re.findall(r'underexposure of: ([\d.]+)', t); B = float(b[-1].rstrip('.')) if b else 1.                         # GR3: how far the dark frame goes over the main frame's white
    return r, np.clip(s * 255, 0, 255).astype(np.uint8), ['0x530', B, '0x10', g[0], '0x14', g[1], '0x18', g[2], '0x4f4', hdr, '0x44c', lsb] + sum([[hex(0x390 + 4 * i), float(q)] for i, q in enumerate(m.ravel())], []), {'SHADE': '.9', **({'HALF': '16368'} if 'GR3' in f.name else {})}

def hills(r, s):
    """r: linear light, s: the photo; its flat places filled from their rim and lifted by a smooth hill. -> None: it has none"""
    import cv2
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx((s.max(2) >= 243).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), connectivity=8); up = np.ones(s.shape[:2], np.float32); r = r.copy(); some = 0
    for i in range(1, n):
        if st[i, 4] < 60 * (s.shape[1] / 1360) ** 2: continue
        k = (lab == i).astype(np.uint8); g = cv2.dilate(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); y, x = np.where(g); y0, y1, x0, x1 = max(0, y.min() - 6), y.max() + 7, max(0, x.min() - 6), x.max() + 7; m = g[y0:y1, x0:x1] > 0; a = np.log(np.maximum(r[y0:y1, x0:x1], 1e-6)); some = 1
        a[m] = np.median(a[~m], 0) if (~m).any() else a[m]
        for _ in range(1500): a[m] = ((np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1)) / 4)[m]
        r[y0:y1, x0:x1] = np.exp(a); q = cv2.GaussianBlur(k.astype(np.float32), (0, 0), max(2., (st[i, 4] / 3.14) ** .5 * .75)); warm = np.median(s[lab == i][:, 0].astype(int) - s[lab == i][:, 2]) > 14; up = np.maximum(up, 1 + (1.2 if warm else 4.) * q / q.max())
    return r * up[..., None] if some else None


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as t:
        T = Path(t); [(T / n).write_bytes(ZipFile(sys.argv[1]).read('lib/arm64-v8a/' + n)) for n in ('libgcastartup.so', 'libx96light521.so')]; ENV = {**os.environ, 'GCAM': str(T / 'libgcastartup.so'), 'ARM': str(T / 'libx96light521.so')}
        s = (ME.parent / 'native/light522.c').read_text(); at = dict(re.findall(r'\b([A-Z]+) = (0x[0-9a-f]+)', s)); w = re.findall(r'\{(0x[0-9a-f]+), ', re.search(r'SITE\[6\]\[2\] = \{(.*?)\};', s).group(1)); b = s[s.index('IS[][2] = {'):]; w += re.findall(r'\{((?:0x[0-9a-f]+|[A-Z]+)(?: \+ \d+)?), 0x', b[:b.index('{0, 0}}')])
        (T / 'words522.inc').write_text('static const unsigned WORDS_[] = {%s, 0};\n' % ', '.join(hex(eval(k, {}, {a: int(v, 16) for a, v in at.items()})) for k in w)); assert len(w) == 47
        cc('finish', '-DOURS', SRC / 'finish.c', SRC / 'a64.c'); cc('switch', '-DOURS', SRC / 'switch.c', SRC / 'a64.c'); cc('twin', '-DOURS', '-DTWIN', SRC / 'twin.c', SRC / 'a64.c')
        p = subprocess.run([T / 'switch'], capture_output=True, text=True, env=ENV); ok('1. the switch', p.returncode == 0, p.stdout.strip())
        for half in ({}, {'HALF': '16368'}) if '-p' not in sys.argv else ():
            for peak in (.15, .4, 1.2, 4.):
                r = lamp(peak); n, a = finish(r, LAMP, {'OFF': '1', **half}); o, l = finish(r, LAMP, half); yellow = lambda q: ((q[..., 0] >= 254) & (q[..., 1] >= 254) & (q[..., 2] < 200)).sum(); d = np.abs(o.astype(int) - n).max(2)
                end = lambda q: (q.max(2) >= 254).sum(); ok('2. lamp, %s, brightest place %.2f of the limit:' % ('half floats' if half else 'integers', peak), a[0] == 0 and l[0] == 1 and l[12] == (42 if half else 21) and l[13] == 0 and l[16] == 0 and yellow(o) == 0 and end(o) <= end(n) / 2 and (l[10] == 1) == bool(d.any()),
                    'a colour at its end in %d -> %d places, yellow patch %d -> %d; over white up to %.2f times; changed %.0f %%' % (end(n), end(o), yellow(n), yellow(o), l[6] / 1000, 100 * (d > 0).mean()))
        if '-p' not in sys.argv:
            B = 1.7075; r = np.minimum(lampfree(1.55), B); a_ = LAMP + ['0x530', B]; n, _ = finish(r, a_, {'OFF': '1', 'HALF': '16368'}); o, l = finish(r, a_, {'HALF': '16368'}); band = lambda q: ((q[..., 0] >= 253) & (q[..., 2] < 140)).sum(); y0 = int(576 * .42); g = o[y0 - 2:y0 + 3, 384:464].astype(float).mean((0, 2))[::4]
            ok('3. GR3, light up to %.2f times the main frame:' % r.max(), l[9] == int(B * 1000 + .5) and l[12] == 42 and l[13] == 0 and l[16] == 0 and l[14] > 0 and band(n) > 500 and band(o) < .02 * band(n) and (np.diff(g) < .8).all(), 'yellow ring %d -> %d places; light spread again in %.2f %% of the photo' % (band(n), band(o), l[14] / 1e4))
            for half in ({}, {'HALF': '16368'}):
                r = lamp(.5, wall=.02); h, w = r.shape[:2]; rng = np.random.default_rng(3); s = 3.6e-4; scr = np.s_[330:520, 180:420]; cup = np.s_[330:520, 520:700]; dark = np.full((190, 240, 3), 1.6e-4); dark[:, :120] += np.array([0, 1.4e-4, -.6e-4]); dark[:, 120:] += np.array([1.8e-4, -.4e-4, -.4e-4]); r[scr] = dark + rng.normal(size=dark.shape) * s * .25
                r[cup] = np.array([2.2e-3, 1.5e-3, .8e-3]) * np.array([1.28, 1, .55]) / WB; n_ = {'NOISE': ','.join('%.4g' % (s * s) for _ in range(3)) + ',1e-5,1e-5,1e-5', **half}; n, _ = finish(r, LAMP, {'YES': '5', **n_}); o, l = finish(r, LAMP, n_); cut = lambda q, a: q[a][20:-20, 20:-20].reshape(-1, 3).astype(float); stain = lambda q: max(np.ptp(q[330 + 20:500, a:a + 80].reshape(-1, 3).mean(0)) for a in (200, 320)); br = lambda q: cut(q, cup).mean(0)
                ok('4. a black screen with stains, %s:' % ('half floats' if half else 'integers'), l[13] == 0 and l[16] == 0 and l[15] > 0 and stain(n) > 1.5 and stain(o) < .35 * stain(n) and abs(cut(o, scr).mean(0) @ LU - cut(n, scr).mean(0) @ LU) < 2.5 and np.abs(br(o) - br(n)).max() < 1.01, 'colour %.1f -> %.1f levels; the cupboard %s -> %s' % (stain(n), stain(o), br(n).round(1), br(o).round(1)))
        for i, pk in enumerate((.4, 1.2, 4.) if '-p' not in sys.argv else ()): finish(lamp(pk, 768, 576, ((1.28, 1, .55), (1, 1, 1), (.9, 1, 1.2))[i]), name='t%d' % i)
        if '-p' not in sys.argv: p = subprocess.run([T / 'twin', '768', '576', T / 't0.u16', T / 't1.u16', T / 't2.u16'], capture_output=True, text=True, env={**ENV, 'YES': '7'}); ok('5. three photos at once', p.returncode == 0 and p.stdout.count('together: gave 1, 0 values') == 3, p.stdout.strip().split('\n')[-1])
        for f in map(Path, [a for a in sys.argv[2:] if a != '-p']):
            from PIL import Image
            L, s, a, e = photo(f)
            for r in (L, hills(L, s)):
                if r is None: continue
                r_ = np.minimum(r, a[1]); e = {**e, 'YES': '7' if a[a.index('0x44c') + 1] < 4 else '1'}; n, _ = finish(r_, a, {**e, 'OFF': '1'}); o, l = finish(r_, a, e); d = np.abs(o.astype(int) - n).max(2); Image.fromarray(np.hstack([n, o])).save(f.stem + '-now-new.png')
                ok('6. %s%s:' % (f.name, '' if r is L else ', with hills of light'), l[16] == 0 and l[13] == 0 and (l[10] == 1 or l[15] > 0 or not d.any()), 'nothing over white, the same bit for bit' if not d.any() else 'over white up to %.2f times, dark places %.1f %%; %.2f %% of the photo changed by more than 3 levels' % (l[6] / 1000, l[15] / 1e4, 100 * (d > 3).mean()))
    print('all right' if not bad else '%d WRONG' % bad); sys.exit(bad)

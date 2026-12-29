"""python3 -I test506.py DIR ULTRAHDR_APP [step]     DIR: Ultra HDR photos as GCam saved them (*.jpg). Makes the LUT version of each as LMC's step does (decoded, LUT, new JPEG, EXIF in front), runs the class (Uhdr506), then checks the
result with Pillow, with our reader of GCam's report and with Google's libultrahdr (ultrahdr_app), which is what Android uses."""
import glob, io, os, re, subprocess, sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None; D, APP = sys.argv[1:3]; R = os.path.dirname(os.path.abspath(__file__)); bad = 0
def ok(c, s):
    global bad; bad += not c; print('ok   ' if c else 'WRONG', s)
def mpf(d):
    """the two pictures listed there: (offset, size) and the bytes of the second"""
    t = d.index(b'MPF\0') + 4; e = 'little' if d[t:t + 2] == b'II' else 'big'; u = lambda p, n: int.from_bytes(d[p:p + n], e); i = t + u(t + 4, 4); p, = [t + u(i + 2 + 12 * k + 8, 4) for k in range(u(i, 2)) if u(i + 2 + 12 * k, 2) == 0xb002]
    at, n = t + u(p + 24, 4), u(p + 20, 4); assert at + n == len(d) and d[at:at + 3] == b'\xff\xd8\xff' and d[at - 2:at] == b'\xff\xd9' and d[-2:] == b'\xff\xd9', (at, n, len(d)); return (at, n), d[at:]
if len(sys.argv) < 4:
    t = np.arange(256) / 255; lut = [np.uint8(np.clip(f, 0, 1) * 255 + .5) for f in (t ** .9 * .96 + .02, t ** 1.05 * .97, t ** 1.2 * .9 + .05)]          # a warm, faded look
    for k, f in enumerate(sorted(glob.glob(D + '/*.jpg'))):
        im = Image.open(f); ex = im.info.get('exif', b''); icc = im.info.get('icc_profile'); a = np.asarray(im.convert('RGB')); b = np.stack([lut[c][a[..., c]] for c in range(3)], -1); o = io.BytesIO(); Image.fromarray(b).save(o, 'JPEG', quality=95, icc_profile=icc, subsampling=0); o = o.getvalue()
        if ex: s = ex if ex.startswith(b'Exif') else b'Exif\0\0' + ex; s = b'\xff\xe1' + (len(s) + 2).to_bytes(2, 'big') + s; o = o[:2] + s + o[2:]                                                            # where androidx puts it
        open(f[:-4] + '.lut', 'wb').write(o)
    sys.exit()
for f in sorted(glob.glob(D + '/*.jpg')):
    n = os.path.basename(f); g = f[:-4] + '.out'; a, l, o = (open(x, 'rb').read() for x in (f, f[:-4] + '.lut', g)); q = Image.open(io.BytesIO(o)); w = Image.open(io.BytesIO(a))
    ok(q.format == w.format == 'JPEG' and mpf(a)[1] == mpf(o)[1], n + ': the note (MPF) leads to the same gain map, byte for byte, right at the end of the file; Pillow takes both for the same kind of file'); ok(np.array_equal(np.asarray(q.convert('RGB')), np.asarray(Image.open(io.BytesIO(l)).convert('RGB'))), n + ': the picture with the LUT, every pixel'); ok(q.info.get('exif') == Image.open(io.BytesIO(l)).info.get('exif'), n + ': EXIF')
    r = [subprocess.run([APP, '-m', '1', '-j', x, '-P'], capture_output=True, text=True) for x in (f, f[:-4] + '.lut', g)]; r = [x.stdout + x.stderr for x in r]; ok('Image: Yes' in r[0] and 'Image: Yes' not in r[1] and r[2] == r[0], n + ': libultrahdr: photo yes, LUT step alone no, now yes with the same numbers')
    raw = g + '.raw'; subprocess.run([APP, '-m', '1', '-j', g, '-z', raw, '-o', '0', '-O', '4'], capture_output=True); z = np.fromfile(raw, np.float16) if os.path.exists(raw) else np.zeros(1); os.path.exists(raw) and os.remove(raw); ok(z.size == q.size[0] * 0 + np.prod(Image.open(io.BytesIO(l)).size) * 4 and z.max() > 1.5, n + ': shown in HDR, brightest place %.1f x white' % z.max())
sys.path.insert(0, R + '/../../../../tools'); from hdrp_decode import decode
for f in sorted(glob.glob(D + '/*.out')): ok(decode(f) == decode(f[:-4] + '.jpg'), os.path.basename(f) + ": GCam's report is still in it")
print('ALL OK' if not bad else 'WRONG'); sys.exit(bad)

"""Runs last525.c (GCam's own last merge step, called as at the end of its merge, with and without 525) with both libraries out of the finished APK, on a drawn picture with places where 1 to 9 frames fit; and threads525.c.
python3 check525.py XENIUS_X96_525_UNSIGNED.apk [merged.f16 W H FRAMES]        (gcc, numpy). merged.f16: a merged picture of one's own, W x H x 4 half floats: red, green, blue with white balance, share of the frames"""
import os, subprocess, sys, tempfile
from pathlib import Path
from zipfile import ZipFile
import numpy as np
ME = Path(__file__).resolve().parent; sys.dont_write_bytecode = True


def drawn(w=768, h=576, frames=16, seed=525):
    r = np.random.default_rng(seed); y, x = np.mgrid[0:h, 0:w].astype(float); a = np.zeros((h, w, 3)) + .03 + .25 * (x / w)[..., None] * np.array((1., .8, .6))
    for k in range(60):          # stripes and spots of many colours, some of them burnt
        c = r.random(3) * r.uniform(.05, 1.6); cx, cy, t = r.uniform(0, w), r.uniform(0, h), r.uniform(0, np.pi); u, v = (x - cx) * np.cos(t) + (y - cy) * np.sin(t), (y - cy) * np.cos(t) - (x - cx) * np.sin(t); a[(abs(u) < r.uniform(4, 90)) & (abs(v) < r.uniform(1, 12))] = c
    s = np.full((h, w), .97)
    for k, n in enumerate((1, 2, 3, 4, 6, 9)): cx, cy = 130 + 250 * (k % 3), 150 + 270 * (k // 3); d = np.hypot((x - cx) / 90, (y - cy) / 80); s = np.where(d < 1.15, n / frames + (.97 - n / frames) * np.clip((d - 1) / .15, 0, 1), s)
    return np.dstack([a + r.normal(size=a.shape) * .02 * np.sqrt(a + .01) / np.sqrt(s * frames)[..., None], s]).astype(np.float16), frames


if __name__ == '__main__':
    F = ME.parents[1] / 'X96_523/test/finish'
    with tempfile.TemporaryDirectory() as t, ZipFile(sys.argv[1]) as z:
        t = Path(t); (t / 'g.so').write_bytes(z.read('lib/arm64-v8a/libgcastartup.so')); (t / 'l.so').write_bytes(z.read('lib/arm64-v8a/libx96res525.so'))
        if len(sys.argv) > 2: (t / 'p').write_bytes(Path(sys.argv[2]).read_bytes()); w, h, n = map(int, sys.argv[3:6])
        else: p, n = drawn(); h, w = p.shape[:2]; p.tofile(t / 'p')
        subprocess.run(['gcc', '-O2', '-march=native', '-fexcess-precision=16', '-ffp-contract=off', '-fno-strict-aliasing', '-w', '-DOURS', '-I', F, '-o', t / 'x', ME / 'last525.c', F / 'a64.c', F / 'elf.c', F / 'bt.c', '-lm'], check=True)
        a = subprocess.run([t / 'x', t / 'p', str(w), str(h), str(n)], env=dict(os.environ, GCAM=str(t / 'g.so'), ARM=str(t / 'l.so')), capture_output=True, text=True); print(a.stdout, end='')
        subprocess.run(['gcc', '-O2', '-march=native', '-ffp-contract=off', '-w', '-o', t / 'y', ME / 'threads525.c', '-lpthread'], check=True); b = subprocess.run([t / 'y'], capture_output=True, text=True); print(b.stdout, end='')
    good = a.returncode == 0 and b.returncode == 0; print('all right' if good else 'WRONG'); sys.exit(not good)

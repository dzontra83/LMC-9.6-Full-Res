#!/usr/bin/env python3
"""Metrics for t_scenes.py output. Per scene: flat crop (1) -> relative luma grain, chroma grain, quad-period
artefact energy (FFT power at 1/4 and 1/2 cycles / px vs its neighbourhood); detail crop (0) -> edge contrast
(99th pct gradient of the luma), fine-detail energy (band 1/8..1/3 cyc/px on edge pixels), edge false colour
(chroma energy on edge pixels). Usage: python3 m_scenes.py OUTDIR"""
import sys, glob, os, numpy as np
from scipy.ndimage import gaussian_filter, sobel
D = sys.argv[1]
def luma(x): return 0.25 * x[..., 0] + 0.5 * x[..., 1] + 0.25 * x[..., 2]
def chroma(x): y = luma(x) + 1e-4; return np.stack([x[..., 0] / y - 1, x[..., 2] / y - 1], -1)
def tone(x): return np.clip(x, 0, None) ** (1 / 2.2)        # judge in a gamma space like the JPEG
names = sorted({os.path.basename(f).split('_')[0] for f in glob.glob(D + '/*_gcam.npy')})
vs = ['gcam', 'x241', 'r1', 'ks125', 'ks150', 'cw07', 'cw05', 'k125c05']
print('%-7s %-6s | %6s %6s %6s | %6s %6s %6s' % ('scene', 'var', 'grain', 'chrom', 'quadA', 'edge', 'fine', 'fcol'))
for n in names:
    for v in vs:
        f = np.load(f'{D}/{n}_1_{v}.npy')[16:-16, 16:-16]; d = np.load(f'{D}/{n}_0_{v}.npy')[16:-16, 16:-16]
        Y = tone(luma(f)); r = Y - gaussian_filter(Y, 3); grain = r.std() / max(Y.mean(), 1e-3) * 100
        C = chroma(f); cr = C - gaussian_filter(C, (3, 3, 0)); chrom = cr.std() * 100
        P = np.abs(np.fft.fft2(r)) ** 2; h, w = P.shape
        def pk(fy, fx):
            iy, ix = int(round(fy * h)), int(round(fx * w))
            sl = P[max(iy - 6, 0):iy + 7, max(ix - 6, 0):ix + 7]; return P[iy % h, ix % w] / np.median(sl)
        quadA = np.mean([pk(0, .25), pk(.25, 0), pk(.25, .25), pk(0, .5), pk(.5, 0)])
        Yd = tone(luma(d)); g = np.hypot(sobel(Yd, 0), sobel(Yd, 1)); e = g > np.percentile(g, 90)
        band = gaussian_filter(Yd, 0.7) - gaussian_filter(Yd, 2.0)
        # edge false colour: (R-G, B-G) in gamma space minus its 6 px smooth, on edge pixels, relative to edge contrast
        T = tone(d); Cd = np.stack([T[..., 0] - T[..., 1], T[..., 2] - T[..., 1]], -1)
        fcol = np.sqrt(((Cd - gaussian_filter(Cd, (6, 6, 0))) ** 2).sum(-1))[e].mean() / np.percentile(g, 99) * 100
        print('%-7s %-6s | %6.2f %6.2f %6.1f | %6.3f %6.4f %6.2f' % (n, v, grain, chrom, quadA, np.percentile(g, 99), np.abs(band[e]).mean(), fcol))
    print()

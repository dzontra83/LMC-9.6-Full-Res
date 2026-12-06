#!/usr/bin/env python3
"""Row-streak meter for X96 JPEGs (no RAW needed). Turns the JPEG into sensor orientation (portrait main-camera JPEGs
are the RAW rotated: np.rot90(J, 1), checked by SIFT registration on the 14:05-14:06 set), keeps flat areas, and
reports: rms vertical / horizontal pixel difference (1.0 = isotropic grain) and lag-1 / lag-2 noise autocorrelation along
sensor rows (h) and columns (v). 239 set: index 1.54-2.01, h lag-1 +0.43..+0.71, v lag-1 -0.11..-0.25; the single
RAW frames are isotropic (white noise, no in-cell or row / column correlation).
Usage: python3 streak.py a.jpg [b.jpg ...]"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
for fn in sys.argv[1:]:
    J = np.asarray(Image.open(fn).convert('L'), dtype=np.float32)
    if J.shape[0] > J.shape[1]: J = np.rot90(J, 1)
    gy, gx = np.gradient(gaussian_filter(J, 4)); g = np.hypot(gx, gy); lo = gaussian_filter(J, 8)
    m = (g < np.percentile(g, 25)) & (lo > 2) & (lo < 250)
    dy = np.diff(J, axis=0)[:, :-1]; dx = np.diff(J, axis=1)[:-1, :]; mm = m[:-1, :-1]
    res = J - gaussian_filter(J, 2.5); var = (res ** 2)[m].mean()
    ac = lambda L, ax: ((res[:, L:] * res[:, :-L])[m[:, L:] & m[:, :-L]].mean() if ax == 'h' else (res[L:] * res[:-L])[m[L:] & m[:-L]].mean()) / var
    print(f'{fn}: streak index {np.sqrt((dy[mm]**2).mean()) / np.sqrt((dx[mm]**2).mean()):.2f} | grain sd {np.sqrt(var):.2f} | '
          f'autocorr h L1 {ac(1,"h"):+.2f} L2 {ac(2,"h"):+.2f}  v L1 {ac(1,"v"):+.2f} L2 {ac(2,"v"):+.2f} | flat {100*m.mean():.0f}%')

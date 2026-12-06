#!/usr/bin/env python3
"""Edge zigzag meter (JPEG only): for strong near-vertical / near-horizontal edges in sensor orientation, the
sub-pixel edge position per row (per column) about a fitted straight line. Reports rms jitter and the mean
residual by row phase mod 4 (a quad-geometry fault shows a fixed phase pattern). Usage: zigzag.py a.jpg ..."""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import sobel, gaussian_filter, label, find_objects
def edges(J, axis):
    A = J if axis == 0 else J.T                       # axis 0: vertical edges, position along x per row
    gx = sobel(gaussian_filter(A, 0.6), 1); gy = sobel(gaussian_filter(A, 0.6), 0)
    strong = (np.abs(gx) > np.percentile(np.abs(gx), 99.3)) & (np.abs(gy) < 0.25 * np.abs(gx))
    lab, n = label(strong, structure=np.ones((3, 3)))
    res = []; ph = []
    for sl in find_objects(lab):
        if sl is None: continue
        r0, r1 = sl[0].start, sl[0].stop
        if r1 - r0 < 40 or sl[1].stop - sl[1].start > 12: continue
        c = (sl[1].start + sl[1].stop) // 2
        if c < 8 or c > A.shape[1] - 9: continue
        rows = np.arange(r0, r1); pos = []
        for r in rows:
            w = np.abs(np.diff(A[r, c-7:c+8]))
            pos.append(c - 7 + 0.5 + (w * np.arange(len(w))).sum() / max(w.sum(), 1e-6))
        pos = np.array(pos); p = np.polyfit(rows, pos, 1); e = pos - np.polyval(p, rows)
        if np.abs(e).max() > 3: continue
        res.append(e); ph.append(rows % 4)
    if not res: return None
    e = np.concatenate(res); ph = np.concatenate(ph)
    return len(res), np.sqrt((e**2).mean()), [e[ph == k].mean() for k in range(4)], np.sqrt((np.diff(np.concatenate([r for r in res]))**2).mean() / 2)
for fn in sys.argv[1:]:
    J = np.asarray(Image.open(fn).convert('L'), dtype=np.float32)
    if J.shape[0] > J.shape[1]: J = np.rot90(J, 1)
    out = []
    for ax, nm in ((0, 'vertical edges (x per row)'), (1, 'horizontal edges (y per col)')):
        r = edges(J, ax)
        out.append(f'{nm}: n={r[0]} rms {r[1]:.3f} px, row-to-row {r[3]:.3f} px, by phase%4 ' + ' '.join(f'{v:+.3f}' for v in r[2]) if r else f'{nm}: none')
    print(fn.split('_')[-2][-6:], fn.split('_')[-1], ' || '.join(out))

#!/usr/bin/env python3
"""Detail coherence of a JPEG against its own RAW dump (any mode). Usage: detail_any.py RAW JPG wbR wbB
RAW: X96RAW_*.raw16 (8192x6144 or 8160x6128 rows, stride 8192 px, quad RGGB, black 64). Rotation found by SIFT."""
import sys, numpy as np, cv2
from PIL import Image
from scipy.ndimage import gaussian_filter, shift as ndshift
rp, jp, wr, wb = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
a = np.fromfile(rp, '<u2'); rows = a.size // 8192; a = a.reshape(rows, 8192).astype(np.float32) - 64
A = np.zeros((6144, 8192), np.float32); A[:rows] = a
g = np.ones((4, 4), np.float32); g[0:2, 0:2] = wr; g[2:4, 2:4] = wb
R = A * np.tile(g, (1536, 2048)); s = np.percentile(R, 99.5)
Rt = 255 * np.clip(gaussian_filter(R, 0.7) / s, 0, 1) ** (1 / 2.2)
b = R.reshape(3072, 2, 4096, 2).mean(axis=(1, 3)); G = (b[0::2, 1::2] + b[1::2, 0::2]) / 2
g8 = (255 * np.clip(G / np.percentile(G, 99.5), 0, 1) ** (1 / 2.2)).astype(np.uint8)
J = np.asarray(Image.open(jp).convert('L'), dtype=np.float32)
best = None
for k in (0, 1, 3):
    jr = np.rot90(J, k)
    if jr.shape != (6144, 8192): continue
    js = cv2.resize(jr, (2048, 1536), interpolation=cv2.INTER_AREA).astype(np.uint8)
    sf = cv2.SIFT_create(4000); k1, d1 = sf.detectAndCompute(g8, None); k2, d2 = sf.detectAndCompute(js, None)
    m = cv2.BFMatcher().knnMatch(d1, d2, k=2); good = [x for x, y in m if x.distance < 0.7 * y.distance]
    if len(good) < 20: continue
    src = np.float32([k1[x.queryIdx].pt for x in good]); dst = np.float32([k2[x.trainIdx].pt for x in good])
    M, inl = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=1.5)
    if best is None or inl.sum() > best[1]: best = (k, int(inl.sum()), M)
k, n, M = best; M = M.copy(); M[:, 2] *= 4
Jr = cv2.warpAffine(np.rot90(J, k).copy(), cv2.invertAffineTransform(M), (8192, 6144), flags=cv2.INTER_CUBIC)
T, P = 96, 12
lap = np.abs(cv2.Laplacian(gaussian_filter(Rt, 1.5), cv2.CV_32F)); thr = np.percentile(lap, 70)
bands = ((0.04, 0.10), (0.10, 0.17), (0.17, 0.25), (0.25, 0.33), (0.33, 0.42))
acc = [[] for _ in bands]; amp = [[] for _ in bands]; nt = 0
cand = [(y, x) for y in range(300, rows - 300 - T, T) for x in range(300, 8192 - 300 - T, T) if lap[y:y+T, x:x+T].mean() > thr and 25 < Jr[y:y+T, x:x+T].mean() < 230]
np.random.default_rng(1).shuffle(cand)
w = np.hanning(T)[:, None] * np.hanning(T)[None, :]
fy = np.fft.fftfreq(T)[:, None]; fx = np.fft.fftfreq(T)[None, :]; rr = np.hypot(fx, fy); m0 = (rr > 0.04) & (rr < 0.1)
for (y, x) in cand[:700]:
    bt = Rt[y:y+T, x:x+T]; dy = dx = 0.0
    for it in range(2):
        at = ndshift(Jr[y-P:y+T+P, x-P:x+T+P], (dy, dx), order=3)[P:-P, P:-P]
        (ddx, ddy), resp = cv2.phaseCorrelate(np.float64(bt * w), np.float64(at * w)); dx -= ddx; dy -= ddy
        if abs(dx) > P - 2 or abs(dy) > P - 2: break
    if abs(dx) > P - 2 or abs(dy) > P - 2 or resp < 0.3: continue
    at = ndshift(Jr[y-P:y+T+P, x-P:x+T+P], (dy, dx), order=3)[P:-P, P:-P]
    FA = np.fft.fft2((at - at.mean()) * w); FB = np.fft.fft2((bt - bt.mean()) * w)
    if np.abs((FA * np.conj(FB))[m0].sum()) / np.sqrt((np.abs(FA[m0])**2).sum() * (np.abs(FB[m0])**2).sum()) < 0.9: continue
    nt += 1
    for bi, (lo, hi) in enumerate(bands):
        mm = (rr >= lo) & (rr < hi); sab = (FA[mm] * np.conj(FB[mm])).sum()
        acc[bi].append(np.abs(sab) / np.sqrt((np.abs(FA[mm])**2).sum() * (np.abs(FB[mm])**2).sum()))
        amp[bi].append(np.sqrt((np.abs(FA[mm])**2).sum() / (np.abs(FB[mm])**2).sum()))
print(f'{jp.split("/")[-1]} rot {k} inliers {n} tiles {nt}: coherence / amplitude per band ' + ' | '.join(f'{lo:.2f}-{hi:.2f}: {np.median(acc[i]):.2f} / {np.median(amp[i]):.2f}' for i, (lo, hi) in enumerate(bands)))

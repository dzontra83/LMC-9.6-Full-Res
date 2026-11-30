"""Burst remosaic prototype (host).
Inputs: quad raw frames q[k] (float, black removed) and their single-frame ER outputs e[k] (Bayer RGGB).
Methods (same alignment, robustness and kernel for B2 and NEW):
  B1  = ER of the reference frame alone
  B2  = merge of per-frame ER Bayer frames (today's pipeline idea: ER each frame, then merge)
  NEW = burst remosaic: real quad samples of every frame splatted onto the reference Bayer grid; ER(ref) only as a
        weak prior where coverage is thin
"""
import numpy as np
from numpy.fft import fft2, ifft2

def quad_col(H, W):
    y, x = np.mgrid[0:H, 0:W]
    qy, qx = (y >> 1) & 1, (x >> 1) & 1
    return np.where((qy == 0) & (qx == 0), 0, np.where((qy == 1) & (qx == 1), 2, 1)).astype(np.int8)

def bayer_col(H, W):
    y, x = np.mgrid[0:H, 0:W]
    return np.where(((y & 1) == 0) & ((x & 1) == 0), 0, np.where(((y & 1) == 1) & ((x & 1) == 1), 2, 1)).astype(np.int8)

def luma_half(b):  # Bayer -> half-res luma (2x2 sum)
    return b[0::2, 0::2] + b[0::2, 1::2] + b[1::2, 0::2] + b[1::2, 1::2]

def pc_shift(a, b):
    """shift d such that b(x) ~ a(x - d)... returns (dy, dx) of content of b relative to a, sub-pixel"""
    wy = np.hanning(a.shape[0])[:, None]; wx = np.hanning(a.shape[1])[None, :]; w = wy * wx
    A = fft2((a - a.mean()) * w); B = fft2((b - b.mean()) * w)
    R = B * np.conj(A); R /= np.abs(R) + 1e-9
    r = np.real(ifft2(R)); n0, n1 = r.shape
    i = np.unravel_index(np.argmax(r), r.shape); out = []
    for ax, n in ((0, n0), (1, n1)):
        p = i[ax]
        idx_m = list(i); idx_p = list(i); idx_m[ax] = (p - 1) % n; idx_p[ax] = (p + 1) % n
        cm, c0, cp = r[tuple(idx_m)], r[i], r[tuple(idx_p)]
        den = cm - 2 * c0 + cp; f = 0.5 * (cm - cp) / den if den != 0 else 0.0
        s = p + f; s = s - n if s > n / 2 else s
        out.append(s)
    return np.array(out)

def align(e_ref, e_k, T=64):
    """per-tile shift field (full-res px) of frame k vs reference, from half-res luma; returns dy, dx per full pixel"""
    La, Lb = luma_half(e_ref), luma_half(e_k); H2, W2 = La.shape
    # global first
    g = pc_shift(La, Lb)
    ny, nx = H2 // T, W2 // T; sy = np.zeros((ny, nx)); sx = np.zeros((ny, nx))
    for j in range(ny):
        for i in range(nx):
            y0, x0 = j * T, i * T
            gy, gx = int(round(g[0])), int(round(g[1]))
            yb, xb = y0 + gy, x0 + gx
            if yb < 0 or xb < 0 or yb + T > H2 or xb + T > W2: sy[j, i], sx[j, i] = g; continue
            d = pc_shift(La[y0:y0 + T, x0:x0 + T], Lb[yb:yb + T, xb:xb + T])
            sy[j, i], sx[j, i] = gy + d[0], gx + d[1]
    from scipy.ndimage import median_filter, zoom
    sy = median_filter(sy, 3, mode='nearest'); sx = median_filter(sx, 3, mode='nearest')
    H, W = e_ref.shape
    fy = zoom(sy, (H / ny / 1.0 / 1, W / nx), order=1) * 2; fx = zoom(sx, (H / ny, W / nx), order=1) * 2
    return fy[:H, :W], fx[:H, :W], g * 2

def warp_luma(L, dy, dx):
    from scipy.ndimage import map_coordinates
    H, W = L.shape; y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    return map_coordinates(L, [y + dy, x + dx], order=1, mode='nearest')

def robustness(e_ref, e_k, dyf, dxf, sig):
    """weight in [0,1] per full-res pixel: 1 where the aligned frame matches the reference within noise"""
    from scipy.ndimage import uniform_filter, zoom
    La = luma_half(e_ref); Lb = luma_half(e_k)
    w = warp_luma(Lb, dyf[0::2, 0::2] / 2, dxf[0::2, 0::2] / 2)
    d = uniform_filter(w - La, 3)
    s = np.sqrt(np.maximum(La, 1) * sig[0] * 4 + sig[1] * 4) / 3.0 + 1.0   # local noise of a 3x3 mean of 2x2 sums
    r = np.clip(1.5 - np.abs(d) / (3 * s), 0, 1)
    return np.kron(r, np.ones((2, 2), np.float32))

def splat(samples, col_s, py, px, wrob, H, W, bcol, sig_rb=0.75, sig_g=0.6, R=1):
    """accumulate samples (flat) of colour col_s at ref positions (py, px) onto Bayer sites of the same colour"""
    acc = np.zeros(H * W, np.float64); wsum = np.zeros(H * W, np.float64)
    cy = np.rint(py).astype(np.int32); cx = np.rint(px).astype(np.int32)
    for oy in range(-R, R + 1):
        for ox in range(-R, R + 1):
            ty, tx = cy + oy, cx + ox
            ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
            tyo, txo = np.where(ok, ty, 0), np.where(ok, tx, 0)
            same = ok & (bcol[tyo, txo] == col_s)
            d2 = (ty - py) ** 2 + (tx - px) ** 2
            s2 = np.where(col_s == 1, sig_g ** 2, sig_rb ** 2)
            w = np.where(same, np.exp(-d2 / (2 * s2)) * wrob, 0.0)
            idx = tyo * W + txo
            acc += np.bincount(idx, weights=w * samples, minlength=H * W)
            wsum += np.bincount(idx, weights=w, minlength=H * W)
    return acc.reshape(H, W), wsum.reshape(H, W)

def run(q, e, ref=0, sig=(0.3, 3.0), prior=0.3, frames=None, log=print, sig_rb=0.75, sig_g=0.6):
    H, W = q[0].shape; qc = quad_col(H, W); bc = bayer_col(H, W)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    accN = np.zeros((H, W)); wN = np.zeros((H, W)); accB = np.zeros((H, W)); wB = np.zeros((H, W))
    frames = range(len(q)) if frames is None else frames
    for k in frames:
        if k == ref: dy = dx = np.zeros((H, W), np.float32); rob = np.ones((H, W), np.float32); g = np.zeros(2)
        else:
            dy, dx, g, _ = align2(e[ref], e[k]); rob = robustness(e[ref], e[k], dy, dx, sig)
        log('frame %d global shift %.2f %.2f px, robust mean %.3f' % (k, g[0], g[1], rob.mean()))
        # sample at frame-k pixel p appears at ref position p - d(p)  (d sampled at p ~ d at ref pos, small field)
        py = (y - dy).ravel(); px = (x - dx).ravel(); wr = rob.ravel()
        a, w = splat(q[k].ravel(), qc.ravel(), py, px, wr, H, W, bc, sig_rb, sig_g); accN += a; wN += w
        a, w = splat(e[k].ravel(), bc.ravel(), py, px, wr, H, W, bc, sig_rb, sig_g); accB += a; wB += w
    new = (accN + prior * e[ref]) / (wN + prior)
    b2 = (accB + prior * e[ref]) / (wB + prior)
    return new, b2, wN

# ---- better alignment: full-res box luma, global phase correlation, per-tile Lucas-Kanade, affine fit ----
def luma_full(b):
    from scipy.ndimage import uniform_filter
    return uniform_filter(b, 2, mode='nearest') * 4

def lk_tile(a, b, d0, iters=6):
    """Lucas-Kanade: find d so that b(p + d) ~ a(p) over tile a (with b the full image)"""
    from scipy.ndimage import map_coordinates
    gy, gx = np.gradient(a); A = np.array([[np.sum(gy * gy), np.sum(gy * gx)], [np.sum(gy * gx), np.sum(gx * gx)]])
    if np.linalg.det(A) < 1e-6: return d0, 0.0
    Ai = np.linalg.inv(A); d = np.array(d0, float)
    return d, A
def align2(e_ref, e_k, T=128):
    from scipy.ndimage import map_coordinates
    La, Lb = luma_full(e_ref), luma_full(e_k); H, W = La.shape
    g = pc_shift(La[::2, ::2], Lb[::2, ::2]) * 2
    pts = []; sh = []; wts = []
    yy, xx = np.mgrid[0:T, 0:T].astype(np.float64)
    for y0 in range(8, H - T - 8, T):
        for x0 in range(8, W - T - 8, T):
            a = La[y0:y0 + T, x0:x0 + T]; gy, gx = np.gradient(a)
            A = np.array([[np.sum(gy * gy), np.sum(gy * gx)], [np.sum(gy * gx), np.sum(gx * gx)]])
            ev = np.linalg.eigvalsh(A)
            if ev[0] < 1e-3 * ev[1] or ev[0] <= 0: continue
            Ai = np.linalg.inv(A); d = g.copy()
            for it in range(8):
                bw = map_coordinates(Lb, [y0 + yy + d[0], x0 + xx + d[1]], order=1, mode='nearest')
                r = bw - a
                step = -Ai @ np.array([np.sum(gy * r), np.sum(gx * r)])
                d += step
                if np.abs(step).max() < 0.002: break
            pts.append((y0 + T / 2, x0 + T / 2)); sh.append(d.copy()); wts.append(ev[0])
    pts = np.array(pts); sh = np.array(sh); wts = np.array(wts)
    # affine fit, robust (two passes)
    X = np.c_[np.ones(len(pts)), pts]
    keep = np.ones(len(pts), bool)
    for _ in range(3):
        cy = np.linalg.lstsq(X[keep], sh[keep, 0], rcond=None)[0]; cx = np.linalg.lstsq(X[keep], sh[keep, 1], rcond=None)[0]
        res = np.hypot(X @ cy - sh[:, 0], X @ cx - sh[:, 1]); keep = res < max(3 * np.median(res[keep]), 0.05)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    dy = cy[0] + cy[1] * y + cy[2] * x; dx = cx[0] + cx[1] * y + cx[2] * x
    return dy.astype(np.float32), dx.astype(np.float32), np.array([dy.mean(), dx.mean()]), float(np.median(res[keep]))

"""Frames for align526.c: threads at two depths before a soft wall as bright as they are, seen by a hand that moves sideways; quad raw frames with noise, and for every tile with one thread the way across it (x, y) and how far the thread has moved that way, in places (others: 0 0 9999)"""
import numpy as np


def soft(a, s):
    r = int(3 * s + 1); k = np.exp(-.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
    for ax in (0, 1): a = np.apply_along_axis(lambda v: np.convolve(np.pad(v, r, mode='edge'), k, 'valid'), ax, a)
    return a


def frames(w=1024, h=768, n=5, seed=526, noise=(.33, 2.)):
    r = np.random.default_rng(seed); y, x = np.mgrid[0:h, 0:w].astype(float); hw, hh = w + 64, h + 64; yy, xx = np.mgrid[0:hh, 0:hw]
    wall = np.stack([soft(r.normal(0, 1, (hh, hw)), 9.) for _ in range(3)], -1); wall = np.array((.045, .080, .042)) * (1 + 3.5 * wall)          # light in the sensor's own red, green and blue
    L = []
    for k in range(46): a, t = r.uniform(0, np.pi), r.uniform(1.5, 4.5); L.append((r.uniform(.25, .85) * w, r.uniform(.05, .95) * h, np.cos(a), np.sin(a), t, r.uniform(80, 420), (.97, 1.)[k % 2], np.array((.105, .008, .012)) * r.uniform(.6, 1.2)))
    out, truth = [], []; q = (np.arange(h)[:, None] >> 1 & 1) * 2 + (np.arange(w)[None] >> 1 & 1)
    for i in range(n):
        g = (0., 0.) if i == 0 else tuple(r.uniform(-5, 5, 2)); p = np.array((3.1, -1.9)) * i; ix, iy = x - g[0] + 32, y - g[1] + 32; x0, y0 = np.floor(ix).astype(int), np.floor(iy).astype(int); fx, fy = (ix - x0)[..., None], (iy - y0)[..., None]
        c = (wall[y0, x0] * (1 - fx) + wall[y0, x0 + 1] * fx) * (1 - fy) + (wall[y0 + 1, x0] * (1 - fx) + wall[y0 + 1, x0 + 1] * fx) * fy; T = np.zeros((3, h // 16, w // 16), np.float32); T[2] = 9999; many = np.zeros(T.shape[1:], int)
        for lx, ly, co, si, t, le, d, col in L:
            sx, sy = g[0] + p[0] * d, g[1] + p[1] * d; u, v = (x - lx - sx) * co + (y - ly - sy) * si, -(x - lx - sx) * si + (y - ly - sy) * co; m = 1 / (1 + np.exp(np.clip((np.abs(v) - t) / .45, -50, 50))) / (1 + np.exp(np.clip((np.abs(u) - le) / .45, -50, 50))); c = c * (1 - m[..., None]) + col * m[..., None]
            s = m[:h // 16 * 16, :w // 16 * 16].reshape(h // 16, 16, w // 16, 16).mean((1, 3)); many += s > .01; s = s > .15; T[0][s], T[1][s], T[2][s] = -si, co, (sy * co - sx * si) / 2
        v = np.choose(q, [c[..., 0], c[..., 1], c[..., 1], c[..., 2]]) * 959; T[2][many != 1] = 9999; out.append(np.clip(np.round(64 + v + r.normal(size=v.shape) * np.sqrt(noise[0] * np.maximum(v, 0) + noise[1])), 0, 1023).astype(np.uint16)); truth.append(T)
    return np.stack(out), np.stack(truth)

#!/usr/bin/env python3
"""Offline GR1 merge comparison on owner RAW dumps (x96_rawdump214_on.txt, one 50 MP RAW16 frame each).
Runs GCam's own quad extraction and guide (the 241 GR1 default) on Mesa, then several merge variants on the same
covariance, single frame (flow 0, rejection 1). Noise model: fitted per scene from the RAW's same-colour 2x2 clumps.
Uniforms: the phone's captured 240 values (covariance_parameters1 = 4.545, 1.010, -31, 3.030 ...), white balance from
the log's JOIN line. Output per scene / crop: rgb .npy per variant (linear, WB applied) for the metrics script.
Usage: python3 t_scenes.py OUTDIR  (scene list below; GCam GLSL blocks extracted locally, never committed)"""
import sys, os, re, glob, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hx import *

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = '/home/claude/data'
SCENES = [  # name, raw, crops (y, x) in sensor coords, multiples of 4; size 1024 x 768
    ('bright', 'z1/X96RAW_158374764707645_id3_8192x6144_rs16384_q1_m3.raw16'),
    ('dim',    'z4/X96RAW_164149983311464_id3_8192x6144_rs16384_q1_m3.raw16'),
    ('detail', 'z3/X96RAW_160030113755294_id3_8192x6144_rs16384_q1_m3.raw16'),
    ('night',  'z3/X96RAW_160134481950989_id3_8192x6144_rs16384_q1_m3.raw16'),
]
W, H = 1024, 768

def wb_for(ts):
    for f in glob.glob(D + '/**/*.txt', recursive=True):
        t = open(f, errors='ignore').read()
        m = re.search(r'rawTS=' + ts + r' .*?COLOR_CORRECTION_GAINS=RggbChannelVector\{R:([\d.]+), G_even:[\d.]+, G_odd:[\d.]+, B:([\d.]+)', t)
        if m: return float(m.group(1)), float(m.group(2))
    return 1.5, 2.6

def crops(a):
    """two crops: the most detailed and the flattest mid-tone 1024 x 768 window (sensor coords)."""
    g = a[::32, ::32].astype(np.float32) - 64
    from scipy.ndimage import uniform_filter
    gy, gx = np.gradient(g); e = uniform_filter(np.hypot(gx, gy), (H // 32, W // 32)); m = uniform_filter(g, (H // 32, W // 32))
    sc_d = e / np.maximum(m, 4); sc_f = e / np.maximum(m, 4)
    bad = np.zeros_like(g, bool); bad[:H // 64 + 2] = bad[-H // 64 - 2:] = True; bad[:, :W // 64 + 2] = bad[:, -W // 64 - 2:] = True
    sc_d[bad] = -1; sc_f[bad | (m < np.percentile(m, 30)) | (m > np.percentile(m, 95))] = 1e9
    out = []
    for sc, f in ((sc_d, np.argmax), (sc_f, np.argmin)):
        iy, ix = np.unravel_index(f(sc), sc.shape)
        out.append(((iy * 32 - H // 2) // 4 * 4, (ix * 32 - W // 2) // 4 * 4))
    return out

def noise_fit(raw, gains, black):
    """var(u) = a + b*u in normalised units from 2x2 same-colour clumps (quad sensor), greens only, flat clumps."""
    c = raw.astype(np.float32).reshape(raw.shape[0] // 4, 4, raw.shape[1] // 4, 4)
    gq = np.concatenate([c[:, 0:2, :, 2:4].reshape(c.shape[0], 4, -1), c[:, 2:4, :, 0:2].reshape(c.shape[0], 4, -1)], 2)  # not exact layout, only stats
    q = c[:, 0:2, :, 2:4].transpose(0, 2, 1, 3).reshape(-1, 4) * gains[1] + black[1]
    mu = q.mean(1); v = q.var(1, ddof=1)
    bins = np.quantile(mu, np.linspace(0.02, 0.9, 12)); X = []; Y = []
    for lo, hi in zip(bins[:-1], bins[1:]):
        s = (mu >= lo) & (mu < hi)
        if s.sum() > 200: X.append(mu[s].mean()); Y.append(np.percentile(v[s], 40) / 0.82)   # robust: low-texture clumps
    b, a = np.polyfit(X, Y, 1); return max(a, 1e-7), max(b, 1e-6)

gsrc = hdr + blk('kGuideImageUniforms') + blk('kGuideImageDefines') + blk('kVaryingTexCoord') + blk('kOutputFragColor') + blk('kOutputGaussCov') + blk('kFunctionMirrorUVs') + blk('kFunctionBayerInput') + blk('kGuideImageFunctions') + blk('kGuideImageEntryPoint')
GN = program(gsrc)
msrc = hdr + blk('kMergeUniforms') + blk('kMergeDefines') + blk('kVaryingTexCoord') + blk('kOutputFragColor') + blk('kOutputMergeWeightGb') + blk('kFunctionMirrorUVs') + blk('kFunctionBayerInput') + blk('kMergeFunctions') + blk('kMergeEntryPoint')
ours, _ = crw(msrc, 0)
def variant(defs, ks=1.0):
    s = ours
    if ks != 1.0:
        s = s.replace('vec3 qc = X96QuadCov(covariance);', 'vec3 qc = X96QuadCov(covariance) * %.6f;' % (1.0 / ks / ks))
        assert 'X96QuadCov(covariance) *' in s
    v = s.split('\n', 1); return program(v[0] + '\n' + ''.join('#define %s %s\n' % kv for kv in defs) + v[1])
VARIANTS = [('gcam', program(msrc)), ('x241', variant([])), ('r1', variant([('X96_R', '1')])),
            ('ks125', variant([], 1.25)), ('ks150', variant([], 1.5)),
            ('cw07', variant([('X96_CW', '0.7')])), ('cw05', variant([('X96_CW', '0.5')])), ('k125c05', variant([('X96_CW', '0.5')], 1.25))]

for name, rel in SCENES:
    ts = re.search(r'RAW_(\d+)_', rel).group(1); wbr, wbb = wb_for(ts)
    a = np.fromfile(os.path.join(D, rel), '<u2').reshape(6144, 8192)
    G = (wbr / 959, 1 / 959, 1 / 959, wbb / 959); B = tuple(-64 * g for g in G)
    for ci, (y0, x0) in enumerate(crops(a)):
        raw = a[y0:y0 + H, x0:x0 + W].copy()
        na, nb = noise_fit(raw, G, B)
        L = (np.arange(10) + 0.5) / 10; u = np.clip((L - 0.05) / 0.9, 0, 1)
        lut = np.zeros((2, 10, 4), np.float32); vs = na + nb * u
        lut[1, :, 1] = vs / 2; lut[0, :, 0] = np.sqrt(vs)
        NT = tex_f32(lut, nearest=False)
        GU = {'tex_size': (W // 2, H // 2, 2 / W, 2 / H), 'covariance_parameters1': (4.54545, 1.0101, -31, 3.0303), 'covariance_parameters2': (0.721501, 44.4723, 0, 0),
              'cov_range_rg_factors': (-0.015019, 0.040904, -0.014296, 0.038934), 'cov_range_b_factor': (0.498181, 0.071418), 'noise_texture_scale_bias': (0.9, 0.5, 0.05, 0.25),
              'frame_border_padded': (0, 0, 1, 1), 'gains': G, 'black_levels_times_gains': B, 'green_clipping_point': 1e30, 'force_reference_color_rgb': (1, 0, 0, 0)}
        MU = {'tex_size': (W // 2, H // 2, 2 / W, 2 / H), 'frame_info': (0, 0, 1, 1), 'flow_scale_offset': (1, 1, 0, 0), 'cov_range_rg': (0.367188, 24.4477, 0.367188, 25.6845),
              'cov_range_b': (-6.97557, 14.0021), 'frame_border_padded': (0, 0, 1, 1), 'gains': G, 'black_levels_times_gains': B}
        et = tex_f32(extract(raw)); rej = tex_f32(np.ones((H // 2, W // 2), np.float32)); flw = tex_f32(np.zeros((H // 2, W // 2, 2), np.float32))
        col, cov = render(GN, W // 2, H // 2, {'bayer_texture': et, 'noise_estimates_texture': NT}, GU, nout=2)
        c = np.round(np.clip(cov[..., :3], 0, 1) * 1023) / 1023                          # RGB10_A2 on the phone
        ct = tex_f32(np.concatenate([c, np.zeros_like(c[..., :1])], -1), nearest=False)
        for vn, vp in VARIANTS:
            o, wgb = render(vp, W, H, {'bayer_texture': et, 'flow_texture': flw, 'kernel_covariance_texture': ct, 'rejection_texture': rej}, MU, nout=2)
            rgb = o[..., :3] / np.stack([o[..., 3], wgb[..., 0], wgb[..., 1]], -1)
            np.save(f'{OUT}/{name}_{ci}_{vn}.npy', rgb.astype(np.float32))
        print(name, ci, (y0, x0), 'wb', wbr, wbb, 'noise a %.2e b %.2e' % (na, nb), flush=True)

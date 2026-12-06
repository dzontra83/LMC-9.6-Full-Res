# X96_219 merge test on Mesa with GCam's own Sabre merge GLSL (blocks extracted locally, not committed).
# Variants: true Bayer sensor (reference), quad 217 / 218 / 219 (+ parameter variants).
# Scenes: grey slanted edge, grey thin wire, grey line pattern, grey zone plate, coloured edge (orange on dark),
# flat noise field. Covariance: per-pixel from the true scene structure (aniso along edges, iso in flat areas).
# Raw is written with per-channel WB gains and black level, so any colour bias in the merge shows up.
from glh import *
import sys
from scipy.ndimage import gaussian_filter
W, H = 256, 256
def hdr(quad): return "#version 320 es\n"+blk('kExtensionTextureGather')+blk('kDefAndroid')+(blk('kDefQuadBayer') if quad else '')+blk('kDefBayerRggb')+blk('kDefCopy16BitExtractedBayerTex')+blk('kTypePrecision')+blk('kUniformTexSize')
def msrc(quad): return hdr(quad)+blk('kMergeUniforms')+blk('kMergeDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kOutputMergeWeightGb')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kMergeFunctions')+blk('kMergeEntryPoint')
def withmerge(src, merge, defs=''):
    src = src.replace('void SampleNeighborhoodRBF(', 'void X96NatSampleNeighborhoodRBF(', 1)
    i = src.index('void main()'); return src[:i]+defs+open(merge).read()+'\n'+src[i:]
extq = program(hdr(1)+blk('kExtractBayerUniforms')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kExtractBayerFunctions')+blk('kExtractBayerEntryPoint'))
extb = program(hdr(0)+blk('kExtractBayerUniforms')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kExtractBayerFunctions')+blk('kExtractBayerEntryPoint'))
V = [('bayer-ref', None, '', 0), ('x217', 'x217_merge_217.glsl', '', 1), ('x218', 'x218_merge.glsl', '', 1), ('x219', 'x219_merge.glsl', '', 1)]
if '--no219' in sys.argv: V.pop(); sys.argv.remove('--no219')
for a in sys.argv[1:]:
    n, d = a.split('=', 1); V.append((n, 'x219_merge.glsl', d.replace(';', '\n') + '\n', 1))
progs = {}
for name, mf, defs, quad in V:
    progs[name] = (program(withmerge(msrc(1), mf, defs)) if mf else program(msrc(0)), quad)
ys, xs = np.mgrid[0:H, 0:W].astype(np.float64)
SL = 0.37
GAIN = np.array([2.04, 1.0, 1.0, 1.58]); BLACK = 64.0; SCALE = 900.0   # raw = scene/gain*SCALE + BLACK
def scene(kind, dx, dy):
    x = xs + 0.5 + dx; y = ys + 0.5 + dy
    if kind == 'edge': g = np.clip((x + SL*y - 128)/0.6 + 0.5, 0, 1)*0.6 + 0.2
    elif kind == 'wire': d = np.abs((x + SL*y - 128)/np.hypot(1, SL)); g = 0.75 - 0.55*np.clip(1.6 - d, 0, 1)
    elif kind == 'lines': g = 0.5 + 0.4*np.sin(2*np.pi*(x*0.9 + y*0.35)/6.0)
    elif kind == 'zone': g = 0.5 + 0.4*np.cos(((x - W/2)**2 + (y - H/2)**2)/180.0)
    elif kind == 'flat': g = np.full_like(x, 0.3)
    if kind == 'cedge':
        m = np.clip((x + SL*y - 128)/0.6 + 0.5, 0, 1)
        return np.stack([0.05 + 0.75*m, 0.05 + 0.35*m, 0.05 + 0.02*m], -1)
    return np.stack([g, g, g], -1)
def mosaic(rgb, quad, rng=None, sig=0.0):
    s = 1 if quad else 0
    qc = ((ys.astype(int) >> s) & 1)*2 + ((xs.astype(int) >> s) & 1)
    v = np.choose(qc, [rgb[..., 0]/GAIN[0], rgb[..., 1]/GAIN[1], rgb[..., 1]/GAIN[2], rgb[..., 2]/GAIN[3]])*SCALE + BLACK
    if sig: v = v + rng.normal(0, sig, v.shape)
    return np.clip(np.round(v), 0, 65535).astype(np.uint16)
def precision_map(kind):
    g = scene(kind, 0, 0)[..., 1]
    gx = gaussian_filter(g, 1.0, order=(0, 1)); gy = gaussian_filter(g, 1.0, order=(1, 0))
    jxx = gaussian_filter(gx*gx, 1.5); jyy = gaussian_filter(gy*gy, 1.5); jxy = gaussian_filter(gx*gy, 1.5)
    tr = jxx + jyy; q = np.sqrt((jxx - jyy)**2/4 + jxy**2); coh = np.where(tr > 1e-8, 2*q/np.maximum(tr, 1e-12), 0)
    l1 = tr/2 + q
    ux = np.where(np.abs(jxy) > 1e-12, l1 - jyy, np.where(jxx >= jyy, 1.0, 0.0)); uy = np.where(np.abs(jxy) > 1e-12, jxy, np.where(jxx >= jyy, 0.0, 1.0))
    nn = np.hypot(ux, uy) + 1e-12; ux /= nn; uy /= nn
    a = 2.0 + 4.0*coh; b = 2.0 - 1.4*coh          # across / along precision (pixels^-2)
    vx, vy = -uy, ux
    C = np.stack([a*ux*ux + b*vx*vx, a*uy*uy + b*vy*vy, a*ux*uy + b*vx*vy], -1)
    return C[::2, ::2]   # covariance texture at half resolution (like GCam's guide)
U_ = {'tex_size': (W//2, H//2, 2/W, 2/H), 'frame_info': (0, 0, 1, 0), 'flow_scale_offset': (1, 1, 0, 0),
      'black_levels_times_gains': tuple(-BLACK/SCALE*GAIN), 'gains': tuple(GAIN/SCALE), 'frame_border_padded': (0, 0, 1, 1),
      'cov_range_rg': (0, 1, 0, 1), 'cov_range_b': (0, 1)}
# covariance can be negative in z: pack via range
def covtex(C):
    lo = C.min(axis=(0, 1)); hi = C.max(axis=(0, 1)); rg = np.maximum(hi - lo, 1e-6)
    packed = (C - lo)/rg
    return tex_f32(np.concatenate([packed, np.zeros(packed.shape[:2] + (1,))], -1).astype(np.float32)), (lo[0], rg[0], lo[1], rg[1]), (lo[2], rg[2])
rej = tex_f32(np.ones((H//2, W//2), np.float32))
def run(kind, nf, seed=3, sig=0.0):
    rng = np.random.default_rng(seed)
    shifts = [(0.0, 0.0)] + [tuple(rng.uniform(-0.6, 0.6, 2)) for _ in range(nf - 1)]
    ct, crg, cb = covtex(precision_map('edge' if kind == 'cedge' else kind))
    U = dict(U_); U['cov_range_rg'] = crg; U['cov_range_b'] = cb
    out = {}
    for name, (p, quad) in progs.items():
        nr = np.random.default_rng(seed + 100)
        acc = np.zeros((H, W, 3)); wac = np.zeros((H, W, 3))
        for dx, dy in shifts:
            raw = mosaic(scene(kind, dx, dy), quad, nr, sig)
            e, = render(extq if quad else extb, W//2, H//2, {'bayer_texture': tex_u16(raw)}, {'tex_size': (W, H, 1/W, 1/H), 'crop_offset': (0, 0)})
            fl = tex_f32(np.tile(np.array([-dx/W, -dy/H], np.float32), (H//2, W//2, 1)))
            c, wgb = render(p, W, H, {'bayer_texture': tex_f32(e), 'flow_texture': fl, 'kernel_covariance_texture': ct, 'rejection_texture': rej}, U, nout=2)
            acc += c[..., :3]; wac += np.stack([c[..., 3], wgb[..., 0], wgb[..., 1]], -1)
        out[name] = acc/np.maximum(wac, 1e-9)
    return out
IN = (slice(20, -20), slice(20, -20))
def best_shift(o, kind):
    best = (9, 0, 0)
    for sx in np.arange(-1.5, 0.51, 0.25):
        for sy in np.arange(-1.5, 0.51, 0.25):
            t = scene(kind, sx, sy)
            e = np.sqrt(np.mean((o[IN][..., 1] - t[IN][..., 1])**2))
            if e < best[0]: best = (e, sx, sy)
    return best
def jag(o, kind, ch=1):
    G = o[..., ch]; xsub = []
    for r in range(40, H - 40):
        row = G[r]
        if kind in ('edge', 'cedge'):
            lvl = 0.5 if (kind == 'edge' or ch == 1 and False) else None
            if kind == 'cedge': lvl = (0.05 + [0.8, 0.4, 0.07][ch])/2
            x0 = int(round(128 - SL*(r + 0.5)))
            i = np.where((row[:-1] < lvl) & (row[1:] >= lvl))[0]; i = i[(i > x0 - 8) & (i < x0 + 8)]
            if len(i) != 1: xsub.append(np.nan); continue
            i = i[0]; xsub.append(i + (lvl - row[i])/(row[i+1] - row[i]))
        else:
            x0 = int(round(128 - SL*(r + 0.5))) - 6; seg = row[x0:x0 + 12]; i = np.argmin(seg)
            if 0 < i < len(seg) - 1:
                a, b, c = seg[i-1], seg[i], seg[i+1]; xsub.append(x0 + i + 0.5*(a - c)/(a - 2*b + c + 1e-12))
            else: xsub.append(np.nan)
    xsub = np.array(xsub); r = np.arange(40, H - 40); m = ~np.isnan(xsub)
    fit = np.polyfit(r[m], xsub[m], 1); res = xsub[m] - np.polyval(fit, r[m])
    return np.sqrt(np.mean(res**2))
def falsecol(o):   # grey scenes: chroma should be 0
    s = o[IN]; return np.sqrt(np.mean((s[..., 0] - s[..., 1])**2 + (s[..., 2] - s[..., 1])**2))
def rmse3(o, kind):
    e, sx, sy = best_shift(o, kind); t = scene(kind, sx, sy)
    return np.sqrt(np.mean((o[IN] - t[IN])**2, axis=(0, 1)))
def width(o):
    G = o[..., 1]; ws = []
    for r in range(60, H - 60, 7):
        x0 = int(round(128 - SL*(r + 0.5))); row = G[r, x0 - 10:x0 + 10]; lo, hi = 0.26, 0.74
        ws.append(np.argmax(row > hi) - np.argmax(row > lo))
    return np.mean(ws)
for nf in (1, 4):
    E = run('edge', nf); Wr = run('wire', nf); L = run('lines', nf); Z = run('zone', nf); CE = run('cedge', nf)
    print(f'--- frames={nf}  (jag px; false colour = RMS chroma on grey scenes; rmse vs truth)')
    for name in progs:
        fc = np.mean([falsecol(x[name]) for x in (E, Wr, L, Z)])
        ce = rmse3(CE[name], 'cedge')
        print(f'{name:14s} edge-jag {jag(E[name], "edge"):.3f} wire-jag {jag(Wr[name], "wire"):.3f} R-jag(cedge) {jag(CE[name], "cedge", 0):.3f} '
              f'w10-90 {width(E[name]):.1f} | falsecol {fc:.4f} | lines {np.mean(rmse3(L[name], "lines")):.4f} zone {np.mean(rmse3(Z[name], "zone")):.4f} '
              f'cedge RGB {ce[0]:.4f} {ce[1]:.4f} {ce[2]:.4f} Bmax {np.abs(CE[name][IN][...,2]-scene("cedge",*best_shift(CE[name],"cedge")[1:])[IN][...,2]).max():.3f}')
for nf in (1, 4):
    F = run('flat', nf, seed=7, sig=6.0)
    print(f'--- flat grey 0.3 + noise, frames={nf}: mean R G B (bias x1000), noise std R G B (x1000)')
    for name in progs:
        s = F[name][IN]; mu = s.mean((0, 1)); sd = s.std((0, 1))
        print(f'{name:14s} bias {1000*(mu[0]-0.3):+.2f} {1000*(mu[1]-0.3):+.2f} {1000*(mu[2]-0.3):+.2f}   std {1000*sd[0]:.2f} {1000*sd[1]:.2f} {1000*sd[2]:.2f}')

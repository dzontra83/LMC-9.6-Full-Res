"""The native part of X96_490 with GCam's own library in an emulator (unicorn). First everything X96_485 was checked with, then the blurred frames: GCam's own code measures made-up 10 bit frames, our part decides, GCam's Drop() lets them go.
python3 -B native490.py libx96cfa187.so libgcastartup.so [folder with GCam's reports] [-first]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; T = (HERE.parent.parent / 'X96_485/test/native485.py').read_text()
T = T.replace('0x269900 + 1144', '0x269900 + 4096').split("print('ALL OK' if not BAD")[0]; FIRST = '-first' in sys.argv        # -first: our part goes in before that of 484 (the first photo of the day in DCG), then all of 485's checks
if FIRST: sys.argv.remove('-first'); m = 'mem = {a: bytes(uc.mem_read(a, n))'; assert T.count(m) == 1; T = T.replace(m, "ok('490 goes in first', d(0x490) == 1 and d(0x490) == 2); PROT.clear()\n" + m)
exec(T)
if FIRST: ok('and is still there', d(0x490) == 2); print('ALL OK' if not BAD else 'FAIL: %s' % BAD); sys.exit(bool(BAD))
import numpy as np
def call(pc, *x):
    for i, v in enumerate(x): uc.reg_write(UC_ARM64_REG_X0 + i, v & (1 << 64) - 1)
    uc.reg_write(UC_ARM64_REG_SP, STACK + 0x180000); uc.reg_write(UC_ARM64_REG_LR, END); uc.emu_start(pc, END, count=50000000); assert uc.reg_read(UC_ARM64_REG_PC) == END, 'not finished'; return struct.unpack('<i', struct.pack('<I', X(0) & 0xffffffff))[0]
print('--- 490'); ENH, NORM, LOOK, WAY = 0x32d65d4, 0x32fe0a8, 0x3305230, 0x5a88178
word = lambda a: struct.unpack('<I', uc.mem_read(a, 4))[0]; PROT.clear(); svc.answer = 0
before2 = {a: bytes(uc.mem_read(a, n)) for a, n in ((0x32d4000, 0x4000), (0x32fc000, 0x4000), (0x5a88000, 0x4000))}
for a in (ENH, NORM + 4, 0x54da2d4, 0x32fda3c, WAY + 16):
    w = bytes(uc.mem_read(a, 4)); uc.mem_write(a, b'\x1f\x20\x03\xd5'); r = d(0x490); uc.mem_write(a, w); ok('another word at %x: refused (%d), nothing written' % (a, r), -99 < r < 0 and not PROT and all(bytes(uc.mem_read(a, len(m))) == m for a, m in before2.items()))
svc.answer = -13; r = d(0x490); ok('memory may not be changed: refused (%d)' % r, r == -99 and all(bytes(uc.mem_read(a, len(m))) == m for a, m in before2.items())); svc.answer = 0; PROT.clear()
order = []; h = uc.hook_add(UC_HOOK_MEM_WRITE, lambda u, t, a, n, v, x: order.append((a, n)) if a < 0x9200000 else None); r = d(0x490); uc.hook_del(h)
ok('changed (%d), pages %s' % (r, ['%x' % p[1] for p in PROT]), r == 1 and sorted(p[1] for p in PROT) == [0x32d4000, 0x32fc000, 0x5a88000] and all(p[0] == 226 and p[2:] == (0x4000, 7) for p in PROT)); ok('whole words, the way in before the calls: %s' % ['%x' % a for a, n in order], [a for a, n in order] == [WAY, WAY + 4, WAY + 8, WAY + 12, ENH, NORM] and all(n == 4 for a, n in order))
ok('a second time: nothing to do', d(0x490) == 2); ok('the part of 484 is still there and still says so', d(0x484) == 2 and word(0x5a88134) == 0x58000050)

# GCam's measuring needs a few things that are not here: black level, noise, gyro, a copy of its settings. The pixels are measured by its own code
BLACK, WHITE, NOISE = 64, 1023, [2e-4]
def black(u, a, s, x): w32(X(4), float(BLACK)); ret()
def nomodel(u, a, s, x): uc.mem_write(uc.reg_read(UC_ARM64_REG_X8), b'\0' * 0x60); ret()
for a, h in ((0x33bb0a4, black), (0x5e9698c, nomodel), (0x5e996dc, lambda *a: (setS(0, NOISE[0]), ret())), (0x33ba358, off), (0x5f00b84, lambda *a: ret()), (0x5f00bfc, lambda *a: ret()), (0x5e9c918, lambda *a: ret()), (0x2024150, lambda *a: ret()), (0x32bcb5c, lambda *a: (uc.mem_write(X(0), bytes(uc.mem_read(X(1), 0x588))), ret())), (0x20dddd4, lambda *a: ret())): uc.hook_add(UC_HOOK_CODE, h, None, a, a)
W, H, ST = 384, 288, 800; SHOT = 0x50000000; uc.mem_map(SHOT, 0x1000000); FR, PX = SHOT + 0x10000, SHOT + 0x100000; rng = np.random.default_rng(5)
NEW = SYM_G = None
def gsym(name):
    s, sy = tables(GCAM); return [v for n, v in sy if n == name][0]
NEWVIEW = gsym('Java_com_google_googlex_gcam_GcamModuleJNI_new_1RawWriteView_1_1SWIG_11')
def scene(kind=0):
    y, x = np.mgrid[0:H, 0:W].astype(float); r = np.random.default_rng(9)
    if kind == 1: return 60 + 0 * x                                                                  # a plain wall
    v = 60 + 40 * np.sin(x / 9) * np.sin(y / 11) + 60 * ((x // 23 + y // 17) % 2)
    for _ in range(60): a, b, s = r.integers(0, H - 20), r.integers(0, W - 20), r.integers(3, 18); v[a:a + s, b:b + s] = r.uniform(5, 300)
    return v
def soft(v, n):
    if n <= 0: return v
    k = np.ones(2 * n + 1) / (2 * n + 1); return np.apply_along_axis(lambda q: np.convolve(np.pad(q, n, 'edge'), k, 'valid'), 1, v)
def image(blur=0, light=1., kind=0, sigma=2.5):
    v = soft(scene(kind), blur) * light; return np.clip(np.rint(v + BLACK + rng.normal(0, sigma, v.shape)), 0, WHITE).astype('<u2')
drops = []; uc.hook_add(UC_HOOK_CODE, lambda u, a, s, x: drops.append((X(0) - FR) // 0x1000), None, 0x54da2c8, 0x54da2c8)
def photo(frames, base, enhanced=False, unseen=0, on=1, sigma=2.5):
    """frames: (blur, light) or a dict; the last `unseen` ones GCam has not measured. Runs GCam's own call of its last step; returns the numbers of the frames that went, and what the part notes"""
    uc.mem_write(SHOT, b'\0' * 0x100000); n = len(frames); S0, LIST = SHOT + 0x800, SHOT + 0xf000; uc.mem_write(S0, struct.pack('<QQ', LIST, LIST + 8 * n)); uc.mem_write(S0 + 0x34f8, struct.pack('<4i', 0, W, 0, H)); uc.mem_write(S0 + 0x2da0 + 0x160, struct.pack('<ii', WHITE, 1)); uc.mem_write(S0 + 0x43e0, struct.pack('<i', base))
    ext.used = 0; NOISE[0] = (sigma / (WHITE - BLACK)) ** 2; d(0x492, 0, on)
    for i, q in enumerate(frames):
        q = q if isinstance(q, dict) else dict(blur=q[0], light=q[1]); f, p = FR + 0x1000 * i, PX + 0x40000 * (i % 32); uc.mem_write(LIST + 8 * i, struct.pack('<Q', f)); uc.mem_write(f, b'\0' * 0x1000); w32(f + 16, 33. * q.get('light', 1)); w32(f + 20, 4.); w32(f + 24, 1.); uc.mem_write(f + 0x660, struct.pack('<i', q.get('type', 1)))
        if q.get('gone'): continue
        im = image(q.get('blur', 0), q.get('light', 1), q.get('kind', 0), sigma); buf = np.zeros((H, ST // 2), '<u2'); buf[:, :W] = im; uc.mem_write(p, buf.tobytes()); v = photo.view(p); uc.mem_write(f + 0x8d8, struct.pack('<Q', v))
    top = max(33. * (q if isinstance(q, dict) else dict(light=q[1])).get('light', 1) * 4 for q in frames)
    for i in range(n - unseen):                                                                      # as GCam does: the number, then "there is one"
        f = FR + 0x1000 * i; v = struct.unpack('<Q', uc.mem_read(f + 0x8d8, 8))[0]
        if not v: continue
        out = SHOT + 0xe000; uc.reg_write(UC_ARM64_REG_X8, out); setS(0, top); call(0x33bb2dc, v, S0 + 0x34f8, S0 + 0x2da0, f + 16, f + 0x830, S0 + 0x2810, S0 + 0x4448); uc.mem_write(f + 0x830, bytes(uc.mem_read(out, 20))); uc.mem_write(f + 0x844, b'\1')
    drops.clear(); sp = STACK + 0x180000; uc.mem_write(sp, b'\0' * 0x600); uc.reg_write(UC_ARM64_REG_SP, sp); uc.reg_write(UC_ARM64_REG_X19, S0); keep = {20: 0x32c0, 21: 0x2121, 22: S0 + 0x4440, 23: S0 + (0x34f8 if enhanced else 0x2778), 24: 0x32c0, 25: 0x2810, 26: 0x2626, 27: 0x2727, 28: 0x2828}
    for r, v in keep.items(): uc.reg_write(UC_ARM64_REG_X0 + r, v)
    for i in range(8, 16): uc.reg_write(UC_ARM64_REG_D0 + i, 0x4000000000000000 + i)
    uc.emu_start(0x32d65b0 if enhanced else 0x32fe088, 0x32d65d8 if enhanced else 0x32fe0ac, count=2000000000)
    assert uc.reg_read(UC_ARM64_REG_PC) == (0x32d65d8 if enhanced else 0x32fe0ac); assert all(uc.reg_read(UC_ARM64_REG_X0 + r) == v for r, v in keep.items()) and uc.reg_read(UC_ARM64_REG_X19) == S0 and uc.reg_read(UC_ARM64_REG_SP) == sp and all(uc.reg_read(UC_ARM64_REG_D0 + i) == 0x4000000000000000 + i for i in range(8, 16)), 'registers'
    gone = [i for i in range(n) if not (frames[i] if isinstance(frames[i], dict) else {}).get('gone') and struct.unpack('<Q', uc.mem_read(FR + 0x1000 * i + 0x8d8, 8))[0] == 0]; assert sorted(drops) == gone, (drops, gone)
    photo.k = [struct.unpack('<i4f', uc.mem_read(FR + 0x1000 * i + 0x830, 20)) for i in range(n)]; photo.has = [uc.mem_read(FR + 0x1000 * i + 0x844, 1)[0] for i in range(n)]
    st = lambda i: d(0x491, i); fl = lambda i: struct.unpack('<f', struct.pack('<i', st(i)))[0]; photo.state = dict(on=st(0), left=st(1), photos=st(2), frames=st(3), blurred=st(4), kept=st(5), ref=fl(6), noise=fl(7), gone=[round(fl(8 + j), 2) for j in range(min(8, len(gone)))]); return gone
def view(p):
    call(NEWVIEW, 1, 2, W, H, ST // 2, 2, p); return uc.reg_read(UC_ARM64_REG_X0)
photo.view = view
S15 = 15.                                                                                             # noise like that of the 50 MP sensor in a dim room, for this picture
Q, B1, B2, B3 = (0, 1.), (2, 1.), (4, 1.), (9, 1.)                                                    # sharp, a bit soft, soft, blurred
rel = lambda: ['%.2f' % ((q[1] - photo.state['noise']) / photo.state['ref']) for q in photo.k] if photo.state['ref'] else []
if __name__ == '__main__':
    g = photo([Q] * 15 + [Q] * 2, 2, unseen=2, sigma=S15); st = photo.state; ok('17 sharp frames: all stay, the last two are measured as well', g == [] and photo.has == [1] * 17 and all(q[0] == 1 for q in photo.k) and st['frames'] == 17 and st['kept'] == 17 and st['photos'] == 1, st)
    g = photo([Q, Q, Q, B3, Q, B3, Q, Q, Q, Q, B3, Q, Q, Q, Q] + [Q] * 2, 2, unseen=2, sigma=S15); st = photo.state; ok('three blurred ones among them: exactly these go', g == [3, 5, 10] and st['blurred'] == 3 and st['kept'] == 14 and st['left'] == 3 and len(st['gone']) == 3 and all(x < .5 for x in st['gone']), g, st['gone'])
    g = photo([Q] * 15 + [Q, B3], 2, unseen=2, sigma=S15); ok('the last one blurred, GCam never looked at it: goes', g == [16], g)
    g = photo([Q, B1, Q, B1, Q, B1, Q, Q, Q, Q], 0, sigma=S15); ok('a bit soft only: all stay', g == [], rel())
    g = photo([Q, Q] + [B3] * 13 + [Q, Q], 1, unseen=2, sigma=S15); ok('13 of 17 blurred: not more than half goes', len(g) == 8 and set(g) <= set(range(2, 15)) and photo.state['blurred'] == 13 and photo.state['kept'] == 9, g)
    g = photo([Q, B2, (30, 1.), B2, (30, 1.), B2, (30, 1.), B2], 0, sigma=6.); ok('8 frames, 7 of them too soft: the three worst go, five stay', g == [2, 4, 6], g, rel())
    g = photo([Q, Q, B3, Q, Q, Q, Q, Q], 2, sigma=S15); ok('the blurred one is the reference frame (the moment of the press): stays, and nothing else is thrown out', g == [], rel())
    g = photo([Q, Q, B3, Q, Q, Q, Q, B3], 0, enhanced=True, sigma=S15); ok('HDR+E: the same', g == [2, 7], g)
    D = (0, .125); g = photo([D, D, Q, Q, B3, Q, Q, Q, Q, B3, Q, Q], 1, sigma=S15); ok('dark frames for lamps, one of them the reference: they stay and do not count, the blurred ones go', g == [4, 9] and photo.state['frames'] == 10, g)
    g = photo([dict(light=.17, type=5), Q, Q, B3, Q, Q, Q, Q, Q], 2, sigma=S15); ok("GCam's own dark frame stays", g == [3], g)
    g = photo([dict(light=1.2, blur=9, type=3), Q, Q, dict(blur=9, type=3), Q, Q, Q, Q, Q], 2, sigma=S15); ok("frames of a bracket: GCam's own rule, not ours", g == [], g)
    g = photo([dict(kind=1)] * 4 + [dict(kind=1)] * 8, 2, sigma=S15); ok('a plain wall: nothing to compare, all stay', g == [] and photo.state['blurred'] == 0, photo.state)
    g = photo([Q, B3, B3, Q, Q], 0, sigma=S15); ok('five frames: all stay', g == [])
    g = photo([Q, Q, dict(gone=1), Q, B3, dict(gone=1), Q, Q, Q], 0, sigma=S15); ok('frames GCam has thrown out already', g == [4], g)
    g = photo([Q, B3, Q, Q, Q, B3, Q, Q], 0, on=0, sigma=S15); ok('switched off: all stay', g == [] and photo.state['on'] == 0)
    n0 = [0]; hk = uc.hook_add(UC_HOOK_CODE, lambda *a: n0.__setitem__(0, n0[0] + 1), None, LX, LX + 0x270000); photo([Q] * 60, 0, sigma=S15); uc.hook_del(hk); ok('60 frames: %d steps of our code' % n0[0], n0[0] < 60000)
    if len(sys.argv) > 3:                                                                             # GCam's own numbers of real photos (its reports), through the finished code; the same rule written down here once more, in Python
        import glob, os, re; tot = cut = diff = 0; SEEN = [None]; real = uc.hook_add(UC_HOOK_CODE, lambda *a: (uc.mem_write(uc.reg_read(UC_ARM64_REG_X8), struct.pack('<i4f', 1, *SEEN[0], 0, 0)), ret()), None, 0x33bb2dc, 0x33bb2dc); uc.mem_write(PX, b'\0' * 0x1000); share = []
        for f in sorted(glob.glob(sys.argv[3] + '/*.txt')):
            t = open(f, errors='replace').read(); s = re.findall(r'sharpness_measurement \(frame\s+(\d+)\): (\w+), ([^,\s]+), ([^,\s]+)', t); b = re.search(r'Base frame index: (\d+)', t); tet = re.search(r'TETs \(ms\): ([\d., ]+)', t)
            if not (s and b and tet): continue
            tet = [float(x) for x in tet.group(1).split(',') if x.strip()]; n = len(tet); b = int(b.group(1)); K = {int(i): (float(d1), float(n1)) for i, o, d1, n1 in s if o == 'valid' and int(i) < n}
            if not K: continue
            enhanced = not re.search(r'\] \[zsl\]', t); uc.mem_write(SHOT, b'\0' * 0x100000); S0, LIST = SHOT + 0x800, SHOT + 0xf000; uc.mem_write(S0, struct.pack('<QQ', LIST, LIST + 8 * n)); uc.mem_write(S0 + 0x43e0, struct.pack('<i', b)); ext.used = 0; d(0x492, 0, 1); SEEN[0] = K[max(K)]
            for i in range(n):
                f0 = FR + 0x1000 * i; uc.mem_write(LIST + 8 * i, struct.pack('<Q', f0)); uc.mem_write(f0, b'\0' * 0x1000); w32(f0 + 16, tet[i]); w32(f0 + 20, 1.); w32(f0 + 24, 1.); uc.mem_write(f0 + 0x660, struct.pack('<i', 1)); uc.mem_write(f0 + 0x8d8, struct.pack('<Q', view(PX)))
                if i in K: uc.mem_write(f0 + 0x830, struct.pack('<i4f', 1, *K[i], 0, 0)); uc.mem_write(f0 + 0x844, b'\1')
            drops.clear(); sp = STACK + 0x180000; uc.mem_write(sp, b'\0' * 0x600); uc.reg_write(UC_ARM64_REG_SP, sp); uc.reg_write(UC_ARM64_REG_X19, S0)
            for r, v in {20: 0x32c0, 22: S0 + 0x4440, 23: S0 + (0x34f8 if enhanced else 0x2778), 24: 0x32c0, 25: 0x2810}.items(): uc.reg_write(UC_ARM64_REG_X0 + r, v)
            uc.emu_start(0x32d65b0 if enhanced else 0x32fe088, 0x32d65d8 if enhanced else 0x32fe0ac, count=20000000); got = sorted(drops)
            mid = sorted(tet)[n // 2]; grp = [i for i in range(n) if mid * .8 < tet[i] < mid * 1.25]; V = {i: K.get(i, SEEN[0]) for i in grp}; want = []
            if n >= 6 and len(grp) >= 6:
                noise = sorted(v[1] for v in V.values())[len(V) // 2]; k = {i: v[0] - noise for i, v in V.items()}; ref = k[b] if b in k and k[b] >= 0 else sorted(k.values())[-2]
                if ref > .4 * noise: room = len(grp) - (5 if len(grp) < 10 else (len(grp) + 1) // 2); want = sorted(sorted((i for i in grp if i != b and k[i] < .5 * ref), key=lambda i: k[i])[:max(0, room)])
            tot += 1; cut += bool(got); diff += got != want; share.append(len(got) / n) if got else None
            if got != want and diff < 4: print('     ', os.path.basename(f)[4:19], got, want)
        uc.hook_del(real); ok('%d logged photos: %d lose frames (in the middle %.0f %% of them, at most %.0f %%), the same ones as by the rule' % (tot, cut, 100 * sorted(share)[len(share) // 2], 100 * max(share)), diff == 0 and tot > 100)
    print('ALL OK' if not BAD else 'FAIL: %s' % BAD); sys.exit(bool(BAD))

"""The native part of X96_485 with GCam's own library in an emulator (unicorn): both libraries are loaded far apart, the changes are made the way the phone makes them, then GCam's code runs.
python3 -B native485.py libx96cfa187.so libgcastartup.so"""
import math, struct, sys
from unicorn import *
from unicorn.arm64_const import *
OURS, GCAM = (open(p, 'rb').read() for p in sys.argv[1:3]); LX, BAD = 0x700000000, []
uc = Uc(UC_ARCH_ARM64, UC_MODE_ARM); X = lambda i: uc.reg_read(UC_ARM64_REG_X0 + i); LOG, PROT, INV, names = [], [], {}, {}
STUB, STACK, HEAP = 0x10000000, 0x20000000, 0x30000000
def segs(b):
    o, = struct.unpack_from('<Q', b, 0x20)
    for i in range(struct.unpack_from('<H', b, 0x38)[0]):
        t, f, off, va, pa, fs, ms, al = struct.unpack_from('<IIQQQQQQ', b, o + 56 * i)
        if t == 1: yield f, off, va, fs, ms
def tables(b):
    o, = struct.unpack_from('<Q', b, 0x28); s = [struct.unpack_from('<IIQQQQIIQQ', b, o + 64 * i) for i in range(struct.unpack_from('<H', b, 0x3c)[0])]; d, = [x for x in s if x[1] == 11]; st = s[d[6]]
    def sym(i): n, inf, oth, shn, val, sz = struct.unpack_from('<IBBHQQ', b, d[4] + 24 * i); return b[st[4] + n:b.find(b'\0', st[4] + n)].decode(), val
    return s, [sym(i) for i in range(d[5] // 24)]
def load(b, base, size):
    uc.mem_map(base, size); s, sy = tables(b)
    for f, off, va, fs, ms in segs(b): uc.mem_write(base + va, b[off:off + fs])
    for x in s:
        if x[1] != 4: continue
        for o in range(x[4], x[4] + x[5], 24):
            r, inf, add = struct.unpack_from('<QQq', b, o); t = inf & 0xffffffff
            if t == 0x403: uc.mem_write(base + r, struct.pack('<Q', base + add))
            elif t in (0x401, 0x402, 0x101): n, v = sy[inf >> 32]; uc.mem_write(base + r, struct.pack('<Q', base + v + add if v else names.setdefault(n, STUB + 4 * (len(names) + 1))))
    return dict(sy)
uc.mem_map(STUB, 0x100000); uc.mem_write(STUB, struct.pack('<I', 0xd65f03c0) * 0x4000); load(GCAM, 0, 0x9200000); SYM = load(OURS, LX, 0x270000); INV.update({v: k for k, v in names.items()})
uc.mem_map(STACK, 0x200000); uc.mem_map(HEAP, 0x1000000); uc.reg_write(UC_ARM64_REG_CPACR_EL1, 3 << 20); uc.mem_map(0x40000000, 0x10000); uc.reg_write(UC_ARM64_REG_TPIDR_EL0, 0x40001000)
S = lambda i: struct.unpack('<f', struct.pack('<I', uc.reg_read(UC_ARM64_REG_S0 + i)))[0]
def setS(i, v): uc.reg_write(UC_ARM64_REG_S0 + i, struct.unpack('<I', struct.pack('<f', v))[0])
def f32(a): return struct.unpack('<f', uc.mem_read(a, 4))[0]
def w32(a, v): uc.mem_write(a, struct.pack('<f', v))
def bits(f): return struct.unpack('<i', struct.pack('<f', f))[0]
def ret(): uc.reg_write(UC_ARM64_REG_PC, uc.reg_read(UC_ARM64_REG_LR))
def fmt(u, a, sz, d):
    s = bytes(uc.mem_read(X(0), X(1))).decode('latin1'); args = [struct.unpack('<Q', uc.mem_read(X(2) + 16 * i, 8))[0] for i in range(X(3))]
    LOG.append(s + '  <- ' + ' '.join('%.5g' % struct.unpack('<f', struct.pack('<I', v & 0xffffffff))[0] for v in args)); uc.mem_write(uc.reg_read(UC_ARM64_REG_X8), b'\0' * 24); ret()
def frac(u, a, sz, d): w32(X(3), .9); w32(X(4), .9); setS(0, .9); ret()                               # share of pixels from the long exposure
def const(v): return lambda u, a, sz, d: (setS(0, v), ret())
def off(u, a, sz, d): uc.reg_write(UC_ARM64_REG_X0, 0); ret()                                        # developer switches: not set
def ext(u, a, sz, d):
    n = INV.get(a)
    if n in ('exp2f', 'powf', 'log2f'): setS(0, {'exp2f': lambda: 2 ** S(0), 'powf': lambda: S(0) ** S(1), 'log2f': lambda: math.log2(S(0))}[n]())
    elif n in ('memcpy', 'memmove'): uc.mem_write(X(0), bytes(uc.mem_read(X(1), X(2)))) if X(2) else None
    elif n == 'memset': uc.mem_write(X(0), bytes([X(1) & 255]) * X(2)) if X(2) else None
    elif n in ('malloc', '_Znwm'): p = HEAP + 0x100000 + ext.used; ext.used += (X(0) + 31) & ~15; uc.reg_write(UC_ARM64_REG_X0, p)
    elif n not in ('free', '__cxa_atexit', 'ATrace_beginSection', 'ATrace_endSection'): raise Exception('import %s from %x' % (n, uc.reg_read(UC_ARM64_REG_LR)))
ext.used = 0
for a, h in ((0x5f5c5c0, fmt), (0x5ef9944, lambda *a: ret()), (0x5faeddc, lambda *a: ret()), (0x5a8aa10, frac), (0x5a8aeac, const(100.)), (0x5a8d268, const(.01)), (0x5f473e4, off), (0x5f47450, off)): uc.hook_add(UC_HOOK_CODE, h, None, a, a)
uc.hook_add(UC_HOOK_CODE, ext, None, STUB, STUB + 0xffff)
def svc(u, no, d): PROT.append((X(8), X(0), X(1), X(2))); uc.reg_write(UC_ARM64_REG_X0, svc.answer & (1 << 64) - 1)
svc.answer = 0; uc.hook_add(UC_HOOK_INTR, svc)
END = STUB + 0x80000
def call(pc, *x):
    for i, v in enumerate(x): uc.reg_write(UC_ARM64_REG_X0 + i, v & (1 << 64) - 1)
    uc.reg_write(UC_ARM64_REG_SP, STACK + 0x180000); uc.reg_write(UC_ARM64_REG_LR, END); uc.emu_start(pc, END, count=200000); return struct.unpack('<i', struct.pack('<I', X(0) & 0xffffffff))[0]
def d(what, at=0, v=0): return call(LX + SYM['Java_X96Cfa187_d'], 1, 2, what, at, v)
def ok(t, c, *more):
    print('ok   ' if c else 'FAIL ', t, *more); BAD.append(t) if not c else None
def run(short, long_, ev, low, high, plan=False, ratio=9.8, portrait=1.16):
    """GCam's code from the measured values to the final ones: reference frame (its limits low .. high) or plan"""
    LOG.clear(); uc.mem_write(HEAP, b'\0' * 0x4000); h, frame, inp, opt, res, img, faces, sp = (HEAP + k for k in (0x100, 0x400, 0x600, 0x700, 0x800, 0xa00, 0x1800, 0)); sp = STACK + 0x100000
    w32(h, .04); w32(h + 4, 33966.); w32(h + 8, ratio); uc.mem_write(h + 0x50, struct.pack('<Q', HEAP + 0x3000)); uc.mem_write(frame, struct.pack('<Q', img)); uc.mem_write(frame + 0x28, struct.pack('<QQ', faces, faces)); w32(img + 0x100, 100.)
    w32(inp, ev); w32(inp + 0x10, -1.); uc.mem_write(opt, struct.pack('<I', 0 if plan else 2)); uc.mem_write(opt + 0xc, b'\1\1'); w32(res, short); w32(res + 0x2c, long_); w32(res + 0x58, long_ * portrait); uc.mem_write(sp, b'\0' * 0x200); w32(sp + 0x20, low); w32(sp + 0x24, high)
    keep = {19: h, 20: res, 21: inp, 22: frame, 23: opt, 24: 7, 25: 8, 26: 9, 27: 10, 28: 11, 29: sp + 0xc0}
    for r, v in keep.items(): uc.reg_write(UC_ARM64_REG_X0 + r if r < 29 else UC_ARM64_REG_X29, v)
    for i in range(8, 16): uc.reg_write(UC_ARM64_REG_D0 + i, 0x4000000000000000 + i)
    uc.reg_write(UC_ARM64_REG_SP, sp); uc.emu_start(0x5a870b4 if plan else 0x5a86fd0, 0x5a8717c, count=2000000)
    run.kept = [uc.reg_read(UC_ARM64_REG_X0 + r) for r in range(19, 29)] + [uc.reg_read(UC_ARM64_REG_X29), uc.reg_read(UC_ARM64_REG_SP)] + [uc.reg_read(UC_ARM64_REG_D0 + i) for i in range(8, 16)]
    return [round(f32(res + k), 2) for k in (0, 4, 0x2c, 0x30, 0x58, 0x5c)], [x for x in LOG if 'verrid' in x or 'exceeds' in x or 'Preserv' in x or 'reduced' in x or 'increased' in x]
def put(v): uc.mem_write(HEAP + 0x8000 + 0x154, struct.pack('<i', v))
def get(): return struct.unpack('<i', uc.mem_read(HEAP + 0x8000 + 0x154, 4))[0]
SET, GET, P = 0x32af674, 0x32af680, HEAP + 0x8000
def setter(v, p=P): call(SET, 1, 2, p, 3, v); return get()

put(-1); ok('GCam as it is: -1 is written over our choice', setter(1) == 1 and setter(-1) == -1)
def choose(which, value):
    """GCam comes to the reference frame of a photo with 17 frames, our / its number in the settings: what it takes; None = it goes on to choose itself. The value that stays in the settings"""
    LOG.clear(); f = HEAP + 0xc000; uc.mem_write(f, b'\0' * 0x3000); uc.mem_write(f + 0x40, struct.pack('<17Q', *[f + 0x400] * 17)); uc.mem_write(f, struct.pack('<QQ', f + 0x40, f + 0x40 + 8 * 17)); h = f + 0x2000; uc.mem_write(f + 0x400 + 0x8d8, struct.pack('<Q', h))
    for o in 8, 0x18, 0x30, 0x48: uc.mem_write(h + o, struct.pack('<Q', 1))
    put(value); pc, own = {'zsl': (0x3308c4c, 0x3308cd8), 'other': (0x3307770, 0x33077f8)}[which]; choose.own = 0; k = uc.hook_add(UC_HOOK_CODE, lambda u, a, s, x: (setattr(choose, 'own', 1), u.emu_stop()), None, own, own)
    x = [f, 0x11, 0x12, 0x13, P, 0x15, 0x16, 0x17] if which == 'zsl' else [f, 0x11, 0x12, P, 0x14, 0x15, 0x16, 0]
    for i, v in enumerate(x + [0x800 + i for i in range(8, 29)]): uc.reg_write(UC_ARM64_REG_X0 + i, v)
    sp = STACK + 0x180000; uc.mem_write(sp, b'\0' * 0x40); uc.reg_write(UC_ARM64_REG_SP, sp); uc.reg_write(UC_ARM64_REG_LR, END); uc.emu_start(pc, END, count=200000); uc.hook_del(k)
    if choose.own: choose.regs = [uc.reg_read(UC_ARM64_REG_X0 + i) for i in range(19, 29)]
    return (None if choose.own else X(0) & 0xffffffff), get(), [q for q in LOG if 'verrid' in q]
put(0); first = {(w, v): choose(w, v)[:2] for w in ('zsl', 'other') for v in (-1, 0, 1, 3)}; ok('GCam as it is takes a given frame, chooses itself with -1', all(first[w, v] == ((None if v < 0 else v), v) for w, v in first), first)
regs0 = {w: (choose(w, -1), choose.regs)[1] for w in ('zsl', 'other')}
lamp = (67.68, 1123.34, -.307, 57.12 / 1.1, 57.12 * 26.5); plan = (565.93, 2427.28, -.307, 0, 0); before, regs = [], []
for q, w in (lamp, 0), (plan, 1): before.append(run(*q, plan=w)); regs.append(run.kept)
mem = {a: bytes(uc.mem_read(a, n)) for a, n in ((0x32af660, 64), (0x5a870c0, 0x160), (0x5a88100, 0x100), (0x3308c80, 0x80), (0x33077a0, 0x80))}; PAGES = ((0x32ac000, 0x4000), (0x3304000, 0x8000), (0x5a84000, 0x8000)); was = [bytes(uc.mem_read(*x)) for x in PAGES]
# a library that is not the expected one, memory that may not be changed: nothing happens
ok('the old d(int)', [d(i) for i in (0, 5, 47, 48, 999)] == [struct.unpack('<i', uc.mem_read(LX + 0x43968 + 4 * i, 4))[0] for i in (0, 5, 47)] + [0, 0])
for a in (0x32af67c, 0x5a871f4, 0x5a88170, 0x3308cb0, 0x33077cc):
    w = bytes(uc.mem_read(a, 4)); uc.mem_write(a, b'\x1f\x20\x03\xd5'); r = d(0x484); uc.mem_write(a, w); ok('another word at %x: refused (%d), nothing written' % (a, r), r < 0 and not PROT and all(bytes(uc.mem_read(a, len(m))) == m for a, m in mem.items()))
svc.answer = -13; r = d(0x484); ok('memory may not be changed: refused (%d)' % r, r == -20 and all(bytes(uc.mem_read(a, len(m))) == m for a, m in mem.items())); svc.answer = 0; PROT.clear()
order = []; h = uc.hook_add(UC_HOOK_MEM_WRITE, lambda u, t, a, n, v, x: order.append((a, n)) if a < 0x9200000 else None); r = d(0x484); uc.hook_del(h)
ok('changed (%d), pages %s' % (r, ['%x' % p[1] for p in PROT]), r == 1 and [p[0] for p in PROT] == [226] * 5 and [p[1:] for p in PROT] == [(a, 0x4000, 7) for a in (0x5a84000, 0x5a88000, 0x3308000, 0x3304000, 0x32ac000)])
ok('whole words only, the way in before the calls, each word flushed', all(n == 4 for a, n in order) and [a for a, n in order] == [0x5a88134 + 4 * k for k in range(16)] + [0x5a870d8, 0x5a871f4, 0x3308cac, 0x33077cc, 0x32af674, 0x32af678, 0x32af67c])
now = [bytes(uc.mem_read(*x)) for x in PAGES]; ch = [b + 4 * k for (b, _), x, y in zip(PAGES, was, now) for k in range(len(x) // 4) if x[4 * k:4 * k + 4] != y[4 * k:4 * k + 4]]
ok('nothing else changed: %d words' % len(ch), set(ch) <= {a for a, n in order} and len(ch) >= 22); ok('a second time: nothing to do', d(0x484) == 2)
# 1 the choice of the reference frame
put(-1); r = [setter(-1), setter(1), setter(-1), setter(3), setter(-1), setter(0), setter(-2)]; ok('the choice stays when GCam writes -1, its own choices are kept: %s' % r, r == [-1, 1, 1, 3, 3, 0, 0]); put(77); ok('no settings object: nothing written, no crash', setter(1, 0) == 77)
call(GET, 1, 2, P); ok('the getter behind it', X(0) & 0xffffffff == 77); put(1); ok('read back from Java', d(0x487, P + 0x154) == 1)
def leave(v=None): return d(0x485, 24) if v is None else d(0x486, 24, v)
for w in ('zsl', 'other'):
    a = choose(w, 1); ok('%s: our frame is taken, and stays in the settings: %s' % (w, a), a[:2] == (1, 1) and leave() == 0); leave(1); b = choose(w, 1); ok('%s: no dark frames in the photo: GCam chooses itself, as with -1: %s' % (w, b), b[:2] == (None, -1) and leave() == 0 and choose.regs == regs0[w]); c = choose(w, 1); ok('%s: only once: %s' % (w, c[:2]), c[:2] == (1, 1))
    leave(1); e = choose(w, 3); f = choose(w, -1); ok("%s: GCam's own choices stay: %s %s" % (w, e[:2], f[:2]), e[:2] == (3, 3) and f[:2] == (None, -1) and leave() == 0)
# 3 the exposure
state = lambda i: struct.unpack('<f', struct.pack('<i', d(0x485, i)))[0]
a = run(*lamp); g = run.kept; b = run(*plan, plan=True); ok('nothing asked for: as before, registers kept', [a, b] == before and [g, run.kept] == regs, a[0]); n = d(0x485, 5)
ok('plan noted: %d run(s), %s' % (n, [round(state(8 + 4 * ((n - 1) & 3) + k), 2) for k in range(4)]), n == 1 and [round(state(8 + 4 * ((n - 1) & 3) + k), 2) for k in range(4)] == [b[0][k] for k in (0, 1, 2, 3)])
def want(lo, hi, v): d(0x486, 2, bits(v)); d(0x486, 0, bits(lo)); d(0x486, 1, bits(hi))
L = b[0][3]
for name, tet, sh in (('1/4 of the light', 114.2, 120.), ('1/8 of the light', 57.12, 67.68)):
    want(tet / 1.1 * .8, tet * 1.02, 2427.28); u = d(0x485, 4); r, t = run(sh, 1123.34, -.307, tet / 1.1, tet * 26.5); kept = run.kept; print('      %s: white %.1f, room %.1f (GCam alone %.1f, plan %.1f), range %.1f' % (name, r[1], r[3], before[0][0][3], L, r[3] / r[1])); [print('        ', x) for x in t]
    ok('%s: the room as asked for, as far as GCam brightens such a frame' % name, abs(r[3] - min(L, tet * 26.5)) < .5 and r[2] == 2427.28 and abs(r[4] / r[2] - 1.16) < .001 and kept[:-8] == regs[0][:-8] and kept[-7:] == regs[0][-7:] and d(0x485, 4) == u + 1 and abs(state(3) - 1123.34) < .01 and r[3] / r[1] <= 24.01)
# 485: a room that GCam finds brighter on the dark frame than we ask for stays as it is, digit by digit
d(0x486, 1, 0); own = run(120., 3100., -.307, 114.2 / 1.1, 114.2 * 26.5); kept = run.kept; want(114.2 / 1.1 * .8, 114.2 * 1.02, 2427.28); u = d(0x485, 4); r = run(120., 3100., -.307, 114.2 / 1.1, 114.2 * 26.5)
ok('a brighter room stays as GCam measured it: %.1f' % r[0][3], r == own and run.kept == kept and d(0x485, 4) == u + 1 and abs(state(3) - 3100) < .01); want(114.2 / 1.1 * .8, 114.2 * 1.02, 3100.); ok('just as bright: the same', run(120., 3100., -.307, 114.2 / 1.1, 114.2 * 26.5) == own); want(57.12 / 1.1 * .8, 57.12 * 1.02, 2427.28); u = d(0x485, 4) - 1
r = run(*plan, plan=True); ok('plan and viewfinder are not touched', r == before[1]); r = run(300., 2000., -.307, 457. / 1.1, 457 * 26.5); x = d(0x485, 4); ok('another reference frame: not touched', r[0][2] == 2000 and x == u + 1)
d(0x486, 1, 0); ok('switched off again', run(*lamp) == before[0] and d(0x485, 4) == x)
for k in range(6): run(100. + k, 500. + k, 0, 0, 0, plan=True)
n = d(0x485, 5); ok('the four newest runs are kept', [round(state(8 + 4 * ((n - 1 - k) & 3) + 2)) for k in range(4)] == [505, 504, 503, 502])
# the library anywhere in memory, on a page of 4 KB only
for B in (0x7123451000, 0x6ffffff000, 0x7a00002000):
    u2 = Uc(UC_ARCH_ARM64, UC_MODE_ARM); asked = []; u2.mem_map(B, 0x9200000); u2.mem_write(B, GCAM[:0x5fbaa00]); u2.mem_map(LX, 0x270000); [u2.mem_write(LX + va, OURS[o:o + fs]) for f, o, va, fs, ms in segs(OURS)]; u2.mem_map(STUB, 0x1000); u2.mem_map(STACK, 0x10000); u2.reg_write(UC_ARM64_REG_CPACR_EL1, 3 << 20)
    def svc2(u, no, d): asked.append((u.reg_read(UC_ARM64_REG_X0), u.reg_read(UC_ARM64_REG_X1), u.reg_read(UC_ARM64_REG_X2))); u.reg_write(UC_ARM64_REG_X0, 0)
    wrote = []; u2.hook_add(UC_HOOK_INTR, svc2); u2.hook_add(UC_HOOK_MEM_WRITE, lambda u, ty, ad, n, v, x: wrote.append(ad) if B <= ad < B + 0x9200000 else None)
    for i, v in enumerate((1, 2, 0x484, B, 0)): u2.reg_write(UC_ARM64_REG_X0 + i, v)
    u2.reg_write(UC_ARM64_REG_SP, STACK + 0x8000); u2.reg_write(UC_ARM64_REG_LR, STUB + 0x100); u2.emu_start(LX + SYM['Java_X96Cfa187_d'], STUB + 0x100, count=100000); w = lambda a, n=1: struct.unpack('<%dI' % n, u2.mem_read(B + a, 4 * n))
    to = lambda a: a + ((w(a)[0] & 0x3ffffff) << 2); ways = [struct.unpack('<Q', u2.mem_read(B + to(a) + 8, 8))[0] - LX for a in (0x5a870d8, 0x5a871f4, 0x3308cac, 0x33077cc)]
    ok('library at %x: changed, every write inside the pages asked for' % B, u2.reg_read(UC_ARM64_REG_X0) == 1 and len(wrote) == 23 and all(any(x <= a < x + n and x % 0x4000 == 0 and n == 0x4000 and m == 7 for x, n, m in asked) for a in wrote) and to(0x5a870d8) == 0x5a88134 and to(0x5a871f4) == 0x5a88144 and to(0x3308cac) == 0x5a88154 and to(0x33077cc) == 0x5a88164 and all(0x269900 <= x < 0x269900 + 1144 for x in ways) and len(set(ways)) == 4)
print('ALL OK' if not BAD else 'FAIL: %s' % BAD); sys.exit(bool(BAD))

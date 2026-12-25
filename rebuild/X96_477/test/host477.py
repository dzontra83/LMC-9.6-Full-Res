"""Runs GCam's own CreateBayerInput (0x34a78bc, libgcastartup.so 9.6) in an emulator, as it is and with input477.S in place of its per-pixel loop and upload, and compares what glTexImage2D gets.
Usage: python3 host477.py libgcastartup.so [views]        needs unicorn, clang, llvm-objcopy (the library is not in this repo)"""
import hashlib, random, struct, subprocess, sys, tempfile
from pathlib import Path
from unicorn import *
from unicorn.arm64_const import *
HERE = Path(__file__).resolve().parent; LIB = Path(sys.argv[1]).read_bytes(); N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
SITE, END, FUNC = 0x34a7a88, 0x34a7b78, 0x34a78bc
def new_code():
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['clang', '--target=aarch64-linux-android', '-c', str(HERE / 'input477.S'), '-o', d + '/o'], check=True); subprocess.run(['llvm-objcopy', '-O', 'binary', '-j', '.text', d + '/o', d + '/b'], check=True)
        c = bytearray(Path(d + '/b').read_bytes()); assert len(c) == END - SITE
    todo = [0x5faed04, 0x387f468, 0x5fb8860]           # the three calls, in order
    for i in range(0, len(c), 4):
        if struct.unpack_from('<I', c, i)[0] == 0x94000000: struct.pack_into('<I', c, i, 0x94000000 | (todo.pop(0) - SITE - i >> 2) & 0x3ffffff)
    assert not todo; return bytes(c)
NEW = new_code()
if __name__ != '__main__': raise SystemExit
PLT = {'finish': 0x5fb8860, 'bind': 0x5fb8810, 'store': 0x5fb8de0, 'upload': 0x5fb9760, 'memset': 0x5fb8540, 'new': 0x5faed04, 'delete': 0x5faeddc, 'check': 0x3880ef0, 'create16': 0x387f078, 'create10': 0x387f2b0}
class M:
    def __init__(s, code):
        u = s.u = Uc(UC_ARCH_ARM64, UC_MODE_ARM); u.mem_map(0, 0x6400000); u.mem_write(0, LIB[:0x5fbaa00])
        if code: u.mem_write(SITE, code)
        s.H, s.S, s.V, s.T = 0x10000000, 0x20000000, 0x30000000, 0x40000000; u.mem_map(s.H, 0x4000000); u.mem_map(s.S, 0x100000); u.mem_map(s.V, 0x4000000); u.mem_map(s.T, 0x10000)
        u.reg_write(UC_ARM64_REG_CPACR_EL1, 3 << 20)
        for k, a in PLT.items(): u.hook_add(UC_HOOK_CODE, lambda uc, ad, sz, k: s.stub(k), k, a, a)
        u.hook_add(UC_HOOK_BLOCK, lambda uc, ad, sz, _: s.cnt(sz)); s.n = 0
    def cnt(s, sz): s.n += sz // 4
    def stub(s, k):
        u = s.u; r = lambda i: u.reg_read(UC_ARM64_REG_X0 + i); ret = 0
        if k == 'new': ret = s.top; s.live[ret] = r(0); s.top += (r(0) + 63) & ~63; u.mem_write(ret, b'\xa5' * r(0))
        elif k == 'delete':
            if r(0): del s.live[r(0)]
        elif k == 'memset': u.mem_write(r(0), bytes([r(1) & 255]) * r(2)); ret = r(0)
        elif k == 'finish': s.finish += 1; s.after = len(s.up)
        elif k == 'store': s.st[r(0)] = r(1)
        elif k == 'create16': u.mem_write(s.T + 0x100, struct.pack('<5I', 7, r(0), r(1), 0, 0x8234)); u.mem_write(u.reg_read(UC_ARM64_REG_X8), struct.pack('<Q', s.T + 0x100))
        elif k == 'create10': raise AssertionError('10-bit path')
        elif k == 'upload':
            p = struct.unpack('<Q', u.mem_read(u.reg_read(UC_ARM64_REG_SP), 8))[0]; w, h = r(3), r(4); s.up.append((r(0), r(1), r(2), w, h, r(5), r(6), r(7), hashlib.sha256(u.mem_read(p, w * h * 2)).hexdigest())); s.ptr = p; s.at = s.n
        for i in range(1, 18): u.reg_write(UC_ARM64_REG_X0 + i, 0xdead0000 + i)          # what a call may destroy
        u.reg_write(UC_ARM64_REG_X0, ret); u.reg_write(UC_ARM64_REG_PC, u.reg_read(UC_ARM64_REG_LR))
    def run(s, w, h, sx, sy, data, off, frame):
        u = s.u; s.top, s.live, s.finish, s.st, s.up, s.n = s.H, {}, 0, {}, [], 0; u.mem_write(s.V + 0x1000, data)
        v = bytearray(0xd8); struct.pack_into('<Q', v, 8, s.V + 0x1000 + 2 * off); struct.pack_into('<9q', v, 0x10, 0, w, sx, 0, h, sy, 0, 1, w * h); u.mem_write(s.V, bytes(v)); u.mem_write(s.T, bytes(0x200))
        sp = s.S + 0x80000; keep = {}
        for i in range(19, 29): u.reg_write(UC_ARM64_REG_X0 + i, 0x1111 * i)
        u.reg_write(UC_ARM64_REG_X27, frame); u.reg_write(UC_ARM64_REG_SP, sp)
        for i, x in enumerate((s.T, s.V, s.T + 0x40, 2, 0)): u.reg_write(UC_ARM64_REG_X0 + i, x)
        u.reg_write(UC_ARM64_REG_X8, s.T + 0x20); u.reg_write(UC_ARM64_REG_LR, 0x6300000)
        for i in range(19, 29): keep[i] = u.reg_read(UC_ARM64_REG_X0 + i)
        u.emu_start(FUNC, 0x6300000, count=60_000_000)
        assert u.reg_read(UC_ARM64_REG_PC) == 0x6300000 and u.reg_read(UC_ARM64_REG_SP) == sp and all(u.reg_read(UC_ARM64_REG_X0 + i) == x for i, x in keep.items()), 'registers'
        assert not s.live, 'memory not freed'; assert struct.unpack('<Q', u.mem_read(s.T + 0x20, 8))[0] == s.T + 0x100, 'result'; assert u.mem_read(s.V + 0x1000, len(data)) == data, 'frame changed'
        return s.up, s.st
A, B, R = M(None), M(NEW), random.Random(477); kinds = {}
for i in range(N):
    w, h = R.choice((1, 2, 31, 32, 33, 64, 96, R.randrange(1, 130))), R.randrange(1, 40); k = R.choice(('no gaps', 'gaps', 'gaps', 'step 2', 'upside down')) if i else 'no gaps'
    if not i: w, h = 128, 96
    sx, sy = (2, 2 * w + R.randrange(9)) if k == 'step 2' else (1, w if k == 'no gaps' else w + R.randrange(1, 70)); off = 0
    if k == 'upside down': off, sy = sy * (h - 1), -sy
    data = R.randbytes(2 * (abs(sy) * h + sx * w)); f = R.randrange(17); a, b = A.run(w, h, sx, sy, data, off, f), B.run(w, h, sx, sy, data, off, f)
    assert a == b and len(a[0]) == 1, (w, h, sx, sy, a, b); assert B.finish == (f % 4 == 0) and A.finish == 0 and (not B.finish or B.after == 1); assert (B.ptr == B.V + 0x1000) == (k == 'no gaps' or sx == 1 and sy == w or h == 1 and 0), (k, w, h)
    kinds[k] = kinds.get(k, 0) + 1
    if not i: print('128 x 96 without gaps: %d instructions as it is (%.1f per pixel, 8192 x 6144: %.2f thousand million), %d with input477' % (A.n, A.n / w / h, A.n / w / h * 8192 * 6144 / 1e9, B.n))
print('ALL OK:', N, 'views, the same pixels to glTexImage2D', kinds); print('code', NEW.hex())

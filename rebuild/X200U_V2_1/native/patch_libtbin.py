#!/usr/bin/env python3
"""Make V2's libtbin.so loadable: it was linked -nostdlib but compiled with outline atomics, so it imports
__aarch64_{cas,swp,ldadd}*_* from libgcc/compiler-rt, which Android's linker cannot find:
  dlopen failed: cannot locate symbol "__aarch64_cas8_acq_rel" referenced by ".../libtbin.so"
(device log 2026-12-11 21:05 → TemporalBinning$N <clinit> fails → X2Switch.copy throws → capture aborted).

Each import has its own 16-byte PLT stub. On the SM8750 (ARMv8.1+ LSE) every helper is exactly one LSE instruction +
ret (lse_helpers.s), so each stub is rewritten in place as `<lse op>; ret; nop; nop`, and its JUMP_SLOT relocation is
cleared to R_AARCH64_NONE with symbol 0 (bionic skips NONE; with sym 0 it does no lookup, so BIND_NOW no longer fails).
The undefined symbols stay in .dynsym unreferenced, which the linker ignores. Nothing else in the file changes.

Also used for V2's 281-era libx96cfa187.so (imports __aarch64_swp4_acq / __aarch64_cas4_acq_rel the same way).
Usage: python3 patch_libtbin.py in.so out.so
"""
import struct, sys, hashlib

src, dst = sys.argv[1:3]
b = bytearray(open(src, 'rb').read())
SRC_SHA = hashlib.sha256(b).hexdigest()

# --- minimal ELF64 parsing
assert b[:4] == b'\x7fELF' and b[4] == 2 and b[5] == 1
e_shoff, = struct.unpack_from('<Q', b, 0x28); e_shentsize, e_shnum, e_shstrndx = struct.unpack_from('<HHH', b, 0x3a)
secs = []
for i in range(e_shnum):
    nm, typ, flags, addr, off, size, link, info, align, entsize = struct.unpack_from('<IIQQQQIIQQ', b, e_shoff + i * e_shentsize)
    secs.append(dict(nm=nm, typ=typ, addr=addr, off=off, size=size, link=link, entsize=entsize))
shstr = secs[e_shstrndx]
def sname(s): o = shstr['off'] + s['nm']; return b[o:b.index(0, o)].decode()
S = {sname(s): s for s in secs}
def v2o(va):
    for s in secs:
        if s['addr'] and s['addr'] <= va < s['addr'] + s['size'] and s['typ'] != 8: return s['off'] + va - s['addr']
    raise KeyError(hex(va))
dynsym, dynstr, relaplt, plt = S['.dynsym'], S['.dynstr'], S['.rela.plt'], S['.plt']
def symname(idx):
    o = dynsym['off'] + 24 * idx; n, = struct.unpack_from('<I', b, o); p = dynstr['off'] + n
    return b[p:b.index(0, p)].decode()

LSE = {   # name -> 32-bit encoding (from lse_helpers.s assembled with clang -march=armv8.1-a)
    '__aarch64_cas8_acq_rel': 0xc8e0fc41,   # casal   x0, x1, [x2]
    '__aarch64_ldadd4_acq_rel': 0xb8e00020, # ldaddal w0, w0, [x1]
    '__aarch64_cas4_acq_rel': 0x88e0fc41,   # casal   w0, w1, [x2]
    '__aarch64_swp1_acq': 0x38a08020,       # swpab   w0, w0, [x1]
    '__aarch64_swp4_acq_rel': 0xb8e08020,   # swpal   w0, w0, [x1]
    '__aarch64_swp4_acq': 0xb8a08020,       # swpa    w0, w0, [x1]
    '__aarch64_ldadd8_acq_rel': 0xf8e00020, # ldaddal x0, x0, [x1]
}
RET, NOP = 0xd65f03c0, 0xd503201f

# map GOT slot -> PLT stub (stubs after the 32-byte PLT0, 16 bytes each: adrp x16; ldr x17,[x16,#lo]; add; br x17)
stubs = {}
for k in range((plt['size'] - 32) // 16):
    va = plt['addr'] + 32 + 16 * k; o = v2o(va)
    adrp, ldr, add, br = struct.unpack_from('<4I', b, o)
    assert adrp & 0x9f00001f == 0x90000010 and br == 0xd61f0220, hex(va)
    immlo = (adrp >> 29) & 3; immhi = (adrp >> 5) & 0x7ffff; page = ((immhi << 2 | immlo) << 12)
    if page & (1 << 32): page -= 1 << 33
    got = (va & ~0xfff) + page + ((ldr >> 10) & 0xfff) * 8
    stubs[got] = (va, o)

done = []
n = relaplt['size'] // 24
for i in range(n):
    o = relaplt['off'] + 24 * i
    r_off, r_info, r_add = struct.unpack_from('<QQq', b, o)
    typ = r_info & 0xffffffff; sym = r_info >> 32
    assert typ == 1026, (i, typ)                                  # R_AARCH64_JUMP_SLOT
    name = symname(sym); assert name in LSE, name
    va, so = stubs[r_off]
    struct.pack_into('<4I', b, so, LSE[name], RET, NOP, NOP)
    struct.pack_into('<QQq', b, o, r_off, 0, 0)                     # R_AARCH64_NONE, sym 0
    done.append((name, hex(va)))
assert done and len(done) == n, done
open(dst, 'wb').write(b)
for nm, va in done: print('patched', nm, '@', va)
print('in ', SRC_SHA)
print('out', hashlib.sha256(b).hexdigest())

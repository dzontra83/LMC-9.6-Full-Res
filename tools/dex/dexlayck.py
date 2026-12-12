"""dexlayck.py — structural (layout) check of a dex, modelled on ART's DexFileVerifier intra-section pass.

Walks every map section in file order, parses each item to find its exact end, and requires:
  - zero bytes in every gap (between items and between sections), alignment of 4-aligned sections,
  - the item count in the map to consume the section exactly up to the next section,
  - every offset referenced from ids / class_defs / class_data / annotations to be the start of an item of the right type,
  - header sizes / offsets, file_size, checksum and signature to match.
  python3 -I dexlayck.py file.dex     (exit 1 on any problem)
"""
import sys, struct, zlib, hashlib

def uleb(b, p):
    r = s = 0
    while True:
        x = b[p]; p += 1; r |= (x & 0x7f) << s; s += 7
        if not x & 0x80: return r, p

def sleb(b, p):
    r = s = 0
    while True:
        x = b[p]; p += 1; r |= (x & 0x7f) << s; s += 7
        if not x & 0x80:
            if x & 0x40: r -= 1 << s
            return r, p

def enc_value(b, p):
    x = b[p]; p += 1; t = x & 0x1f; a = x >> 5
    if t == 0x1c: return enc_array(b, p)
    if t == 0x1d: return enc_ann(b, p)
    if t in (0x1e, 0x1f): return p
    return p + a + 1

def enc_array(b, p):
    n, p = uleb(b, p)
    for _ in range(n): p = enc_value(b, p)
    return p

def enc_ann(b, p):
    _, p = uleb(b, p); n, p = uleb(b, p)
    for _ in range(n): _, p = uleb(b, p); p = enc_value(b, p)
    return p

ALIGN4 = {0x0000, 1, 2, 3, 4, 5, 6, 7, 8, 0x1000, 0x1001, 0x1002, 0x1003, 0x2001, 0x2006}
FIXED = {1: 4, 2: 4, 3: 12, 4: 8, 5: 8, 6: 32, 7: 4, 8: 8}

def item_end(t, b, p):
    if t == 0: return p + 0x70
    if t in FIXED: return p + FIXED[t]
    if t == 0x1000: return p + 4 + 12 * struct.unpack_from('<I', b, p)[0]
    if t == 0x1001: return p + 4 + 2 * struct.unpack_from('<I', b, p)[0]
    if t == 0x1002: return p + 4 + 4 * struct.unpack_from('<I', b, p)[0]
    if t == 0x1003: return p + 4 + 4 * struct.unpack_from('<I', b, p)[0]
    if t == 0x2006:
        _, f, m, a = struct.unpack_from('<IIII', b, p); return p + 16 + 8 * (f + m + a)
    if t == 0x2002:
        _, q = uleb(b, p); return b.index(0, q) + 1
    if t == 0x2004: return enc_ann(b, p + 1)
    if t == 0x2005: return enc_array(b, p)
    if t == 0x2000:
        q = p; c = []
        for _ in range(4): v, q = uleb(b, q); c.append(v)
        for _ in range(c[0] + c[1]): _, q = uleb(b, q); _, q = uleb(b, q)
        for _ in range(c[2] + c[3]): _, q = uleb(b, q); _, q = uleb(b, q); _, q = uleb(b, q)
        return q
    if t == 0x2001:
        regs, ins, outs, tries, dbg, n = struct.unpack_from('<HHHHII', b, p); q = p + 16 + 2 * n
        if tries:
            if n & 1: q += 2
            q += 8 * tries; hs, q = uleb(b, q)
            for _ in range(hs):
                sz, q = sleb(b, q)
                for _ in range(abs(sz)): _, q = uleb(b, q); _, q = uleb(b, q)
                if sz <= 0: _, q = uleb(b, q)
        return q
    if t == 0x2003:
        q = p; _, q = uleb(b, q); n, q = uleb(b, q)
        for _ in range(n): _, q = uleb(b, q)
        while True:
            op = b[q]; q += 1
            if op == 0: return q
            if op == 1: _, q = uleb(b, q)
            elif op == 2: _, q = sleb(b, q)
            elif op == 3:
                for _ in range(3): _, q = uleb(b, q)
            elif op == 4:
                for _ in range(4): _, q = uleb(b, q)
            elif op in (5, 6, 9): _, q = uleb(b, q)
    raise ValueError('unknown section type %x' % t)

def check(path):
    b = open(path, 'rb').read(); E = []
    if b[:4] != b'dex\n': return ['bad magic']
    if struct.unpack_from('<I', b, 8)[0] != zlib.adler32(b[12:]) & 0xffffffff: E.append('checksum mismatch')
    if b[12:32] != hashlib.sha1(b[32:]).digest(): E.append('signature mismatch')
    if struct.unpack_from('<I', b, 32)[0] != len(b): E.append('file_size mismatch')
    mo = struct.unpack_from('<I', b, 0x34)[0]; n = struct.unpack_from('<I', b, mo)[0]
    mp = sorted((struct.unpack_from('<HHII', b, mo + 4 + 12 * i) for i in range(n)), key=lambda m: m[3])
    starts = {}; pos = 0
    for k, (t, _, c, o) in enumerate(mp):
        if o < pos: E.append('section %x at 0x%x overlaps previous end 0x%x' % (t, o, pos)); continue
        if any(b[pos:o]): E.append('non-zero gap 0x%x..0x%x before section %x' % (pos, o, t))
        if t in ALIGN4 and o & 3: E.append('section %x at 0x%x not 4-aligned' % (t, o))
        p = o; s = starts.setdefault(t, set())
        for i in range(c):
            if t in ALIGN4:
                a = (p + 3) & ~3
                if any(b[p:a]): E.append('non-zero padding in %x at 0x%x' % (t, p))
                p = a
            s.add(p); p = item_end(t, b, p)
        nxt = mp[k + 1][3] if k + 1 < len(mp) else len(b)
        if p > nxt: E.append('section %x (count %d) runs past next section: 0x%x > 0x%x' % (t, c, p, nxt))
        pos = p
    if any(b[pos:]): E.append('non-zero tail after last section')
    sec = {t: (c, o) for t, _, c, o in mp}
    # header vs map
    for t, ho in ((1, 0x38), (2, 0x40), (3, 0x48), (4, 0x50), (5, 0x58), (6, 0x60)):
        hc, hoff = struct.unpack_from('<II', b, ho)
        if (hc, hoff) != sec.get(t, (0, 0)) and hc: E.append('header ids %d (%d,0x%x) != map %r' % (t, hc, hoff, sec.get(t)))
    def ref(t, off, what):
        if off and off not in starts.get(t, ()): E.append('%s -> 0x%x is not a %x item' % (what, off, t))
    ns, so = sec[1]
    for i in range(ns): ref(0x2002, struct.unpack_from('<I', b, so + 4 * i)[0], 'string_id %d' % i)
    npr, po = sec.get(3, (0, 0))
    for i in range(npr): ref(0x1001, struct.unpack_from('<I', b, po + 12 * i + 8)[0], 'proto %d params' % i)
    nc, co = sec.get(6, (0, 0))
    for i in range(nc):
        v = struct.unpack_from('<8I', b, co + 32 * i)
        ref(0x1001, v[3], 'class %d interfaces' % i); ref(0x2006, v[5], 'class %d annotations' % i)
        ref(0x2000, v[6], 'class %d class_data' % i); ref(0x2005, v[7], 'class %d static values' % i)
        if v[6]:
            q = v[6]; c = []
            for _ in range(4): x, q = uleb(b, q); c.append(x)
            for _ in range(c[0] + c[1]): _, q = uleb(b, q); _, q = uleb(b, q)
            for _ in range(c[2] + c[3]):
                _, q = uleb(b, q); _, q = uleb(b, q); cod, q = uleb(b, q); ref(0x2001, cod, 'class %d code' % i)
    for p in starts.get(0x2001, ()):
        ref(0x2003, struct.unpack_from('<I', b, p + 8)[0], 'code@0x%x debug' % p)
    for p in starts.get(0x1003, ()):
        for j in range(struct.unpack_from('<I', b, p)[0]): ref(0x2004, struct.unpack_from('<I', b, p + 4 + 4 * j)[0], 'annset@0x%x' % p)
    for p in starts.get(0x1002, ()):
        for j in range(struct.unpack_from('<I', b, p)[0]): ref(0x1003, struct.unpack_from('<I', b, p + 4 + 4 * j)[0], 'annsetref@0x%x' % p)
    for p in starts.get(0x2006, ()):
        ca, f, m, a = struct.unpack_from('<IIII', b, p); ref(0x1003, ca, 'anndir@0x%x class' % p)
        for j in range(f + m): ref(0x1003, struct.unpack_from('<I', b, p + 16 + 8 * j + 4)[0], 'anndir@0x%x member' % p)
        for j in range(a): ref(0x1002, struct.unpack_from('<I', b, p + 16 + 8 * (f + m + j) + 4)[0], 'anndir@0x%x params' % p)
    return E

if __name__ == '__main__':
    e = check(sys.argv[1])
    for x in e[:40]: print(x)
    print('%s: %d problems' % (sys.argv[1], len(e))); sys.exit(1 if e else 0)

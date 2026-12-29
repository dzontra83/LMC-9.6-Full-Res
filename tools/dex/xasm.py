#!/usr/bin/env python3
"""Shared Xenius dex tooling (P383): moved here from rebuild/P149A, P149B, P163 and the build scripts.

  DexGen, A        dex writer + assembler for generated helper classes (classes3.dex)
  S                assembler for in-place patches of existing methods (labels, 21t / 22t / 30t)
  one, mid, sid    lookups in a parsed Dex (dex.py)
  fix_outs, iter_insns, find   helpers for dexpatch.Code
  fix_hdr          dex header SHA-1 + Adler-32
  rebuild_apk      rewrite an APK with replaced / added entries (stored entries aligned: .so 16 KiB, others 4)
Both assemblers refuse const/4 values outside -8..7 (P381 / P382 bugs: PACE 12 and a shift of 8 wrapped to negative).
"""
import struct, hashlib, zlib, zipfile
from dexpatch import walk


def uleb(v):
    o = bytearray()
    while True:
        b = v & 0x7f; v >>= 7
        if v: o.append(b | 0x80)
        else: o.append(b); return bytes(o)


def mutf8(s):
    return s.encode('utf-8')  # ASCII only here


def shorty(t):
    return 'L' if t[0] in 'L[' else t


def parse_proto(p):  # '(Ljava/lang/Object;I)V' -> ret, [params]
    assert p[0] == '('
    i = 1; ps = []
    while p[i] != ')':
        j = i
        while p[j] == '[': j += 1
        if p[j] == 'L': j = p.index(';', j)
        ps.append(p[i:j + 1]); i = j + 1
    return p[i + 1:], ps


class DexGen:
    def __init__(self):
        self.strings = set(); self.types = set(); self.protos = set(); self.methods = set(); self.classes = []
        self.fields = set(); self.ifields = {}

    def S(self, s): self.strings.add(s); return ('s', s)
    def T(self, t): self.strings.add(t); self.types.add(t); return ('t', t)
    def P(self, p):
        r, ps = parse_proto(p)
        sh = shorty(r) + ''.join(shorty(x) for x in ps)
        self.strings.add(sh); self.T(r); [self.T(x) for x in ps]
        self.protos.add(p); return ('p', p)
    def M(self, c, n, p):
        self.T(c); self.S(n); self.P(p); self.methods.add((c, n, p)); return ('m', (c, n, p))

    def Fd(self, c, n, t):
        self.T(c); self.S(n); self.T(t); self.fields.add((c, n, t)); return ('f', (c, n, t))

    def cls(self, name, sup, acc, direct, virtual=(), ifaces=(), ifields=()):
        """direct/virtual: list of (name, proto, access, code or None). code = (regs, ins, outs, words(list with refs))"""
        self.T(name); self.T(sup); [self.T(i) for i in ifaces]
        for n, p, a, code in list(direct) + list(virtual): self.M(name, n, p)
        for n, t in ifields: self.Fd(name, n, t)
        self.ifields[name] = list(ifields)
        self.classes.append((name, sup, acc, list(direct), list(virtual), list(ifaces)))

    def build(self):
        strings = sorted(self.strings, key=lambda s: [ord(c) for c in s])
        sidx = {s: i for i, s in enumerate(strings)}
        types = sorted(self.types, key=lambda t: sidx[t]); tidx = {t: i for i, t in enumerate(types)}
        def pkey(p):
            r, ps = parse_proto(p); return (tidx[r], [tidx[x] for x in ps])
        protos = sorted(self.protos, key=pkey); pidx = {p: i for i, p in enumerate(protos)}
        methods = sorted(self.methods, key=lambda m: (tidx[m[0]], sidx[m[1]], pidx[m[2]]))
        midx = {m: i for i, m in enumerate(methods)}
        fields = sorted(self.fields, key=lambda f: (tidx[f[0]], sidx[f[1]], tidx[f[2]]))
        fidx = {f: i for i, f in enumerate(fields)}

        def res(w):
            if isinstance(w, int): return w
            k, v = w
            return {'s': sidx, 't': tidx, 'p': pidx, 'm': midx, 'f': fidx}[k][v]

        H = 0x70
        off = H
        sid_off = off; off += 4 * len(strings)
        tid_off = off; off += 4 * len(types)
        pid_off = off; off += 12 * len(protos)
        fid_off = off; off += 8 * len(fields)
        mid_off = off; off += 8 * len(methods)
        cd_off = off; off += 32 * len(self.classes)
        data_off = off
        data = bytearray()
        def here(): return data_off + len(data)
        def align4():
            while here() % 4: data.append(0)

        # type_lists (protos with params)
        align4(); tl_start = here(); tl_off = {}; ntl = 0
        for p in protos:
            r, ps = parse_proto(p)
            if not ps: continue
            align4(); tl_off[p] = here(); ntl += 1
            data.extend(struct.pack('<I', len(ps)) + b''.join(struct.pack('<H', tidx[x]) for x in ps))
        if_off = {}
        for name, sup, acc, direct, virtual, ifaces in self.classes:
            if not ifaces: continue
            align4(); if_off[name] = here(); ntl += 1
            data.extend(struct.pack('<I', len(ifaces)) + b''.join(struct.pack('<H', tidx[x]) for x in ifaces))
        # code items
        align4(); code_start = here(); ncode = 0; code_off = {}
        for name, sup, acc, direct, virtual, ifaces in self.classes:
            for n, p, a, code in direct + virtual:
                if code is None: continue
                align4(); code_off[(name, n, p)] = here(); ncode += 1
                regs, ins, outs, words = code[:4]
                tries = code[4] if len(code) > 4 else []
                ws = [res(w) for w in words]
                data.extend(struct.pack('<HHHHII', regs, ins, outs, len(tries), 0, len(ws)))
                data.extend(struct.pack('<%dH' % len(ws), *ws))
                if tries:
                    if len(ws) % 2: data.extend(b'\0\0')
                    hl = bytearray(uleb(len(tries))); hoff = []
                    for st, cnt, h in tries:
                        hoff.append(len(hl)); hl += b'\x00' + uleb(h)      # sleb(0): catch-all only
                    for (st, cnt, h), ho in zip(tries, hoff): data.extend(struct.pack('<IHH', st, cnt, ho))
                    data.extend(hl)
        # string data
        sd_start = here(); sd_off = []
        for s in strings:
            sd_off.append(here()); data.extend(uleb(len(s)) + mutf8(s) + b'\0')
        # class data
        cdata_start = here(); cdata_off = []
        for name, sup, acc, direct, virtual, ifaces in self.classes:
            cdata_off.append(here())
            ms = sorted(direct, key=lambda d: midx[(name, d[0], d[1])])
            vs = sorted(virtual, key=lambda d: midx[(name, d[0], d[1])])
            ifs = sorted(fidx[(name, n, t)] for n, t in self.ifields.get(name, []))
            data.extend(uleb(0) + uleb(len(ifs)) + uleb(len(ms)) + uleb(len(vs)))
            prev = 0
            for fi in ifs: data.extend(uleb(fi - prev) + uleb(0x1)); prev = fi
            for lst in (ms, vs):
                prev = 0
                for n, p, a, code in lst:
                    mi = midx[(name, n, p)]
                    data.extend(uleb(mi - prev) + uleb(a) + uleb(code_off.get((name, n, p), 0))); prev = mi
        # map
        align4(); map_off = here()
        items = [(0x0000, 1, 0), (0x0001, len(strings), sid_off), (0x0002, len(types), tid_off),
                 (0x0003, len(protos), pid_off)] + ([(0x0004, len(fields), fid_off)] if fields else []) + [(0x0005, len(methods), mid_off), (0x0006, len(self.classes), cd_off)]
        if ntl: items.append((0x1001, ntl, tl_start))
        items += [(0x2001, ncode, code_start), (0x2002, len(strings), sd_start), (0x2000, len(self.classes), cdata_start),
                  (0x1000, 1, map_off)]
        data.extend(struct.pack('<I', len(items)))
        for t, n, o in items: data.extend(struct.pack('<HHII', t, 0, n, o))
        total = data_off + len(data)

        out = bytearray(total)
        for i, s in enumerate(strings): struct.pack_into('<I', out, sid_off + 4 * i, sd_off[i])
        for i, t in enumerate(types): struct.pack_into('<I', out, tid_off + 4 * i, sidx[t])
        for i, p in enumerate(protos):
            r, ps = parse_proto(p)
            sh = shorty(r) + ''.join(shorty(x) for x in ps)
            struct.pack_into('<III', out, pid_off + 12 * i, sidx[sh], tidx[r], tl_off.get(p, 0))
        for i, (c, n, p) in enumerate(methods): struct.pack_into('<HHI', out, mid_off + 8 * i, tidx[c], pidx[p], sidx[n])
        for i, (c, n, t) in enumerate(fields): struct.pack_into('<HHI', out, fid_off + 8 * i, tidx[c], tidx[t], sidx[n])
        for i, (name, sup, acc, direct, virtual, ifaces) in enumerate(self.classes):
            struct.pack_into('<8I', out, cd_off + 32 * i, tidx[name], acc, tidx[sup], if_off.get(name, 0), 0xffffffff, 0, cdata_off[i], 0)
        out[data_off:] = data
        out[0:8] = b'dex\n035\0'
        struct.pack_into('<I', out, 32, total); struct.pack_into('<I', out, 36, H); struct.pack_into('<I', out, 40, 0x12345678)
        struct.pack_into('<II', out, 44, 0, 0)        # link
        struct.pack_into('<I', out, 52, map_off)
        struct.pack_into('<II', out, 56, len(strings), sid_off)
        struct.pack_into('<II', out, 64, len(types), tid_off)
        struct.pack_into('<II', out, 72, len(protos), pid_off)
        struct.pack_into('<II', out, 80, len(fields), fid_off if fields else 0)
        struct.pack_into('<II', out, 88, len(methods), mid_off)
        struct.pack_into('<II', out, 96, len(self.classes), cd_off)
        struct.pack_into('<II', out, 104, len(data), data_off)
        out[12:32] = hashlib.sha1(out[32:]).digest()
        struct.pack_into('<I', out, 8, zlib.adler32(bytes(out[12:])) & 0xffffffff)
        return bytes(out)


# ---------------- assembler ----------------
class A:
    def __init__(self): self.w = []; self.lab = {}; self.fix = []
    def L(self, n): self.lab[n] = len(self.w)
    def pc(self): return len(self.w)
    def inv(self, op, m, regs):
        assert len(regs) <= 5 and all(r < 16 for r in regs), ('35c invoke regs must be v0..v15', regs)   # P390
        g = regs[4] if len(regs) == 5 else 0; p = 0
        for i, r in enumerate(regs[:4]): p |= r << (4 * i)
        self.w += [op | len(regs) << 12 | g << 8, m, p]
    def mr(self, a): self.w += [0x0a | a << 8]
    def invr(self, op, m, first, n): self.w += [op | n << 8, m, first]
    def mrw(self, a): self.w += [0x0b | a << 8]
    def mro(self, a): self.w += [0x0c | a << 8]
    def cs(self, a, s): self.w += [0x1a | a << 8, s]
    def c4(self, a, v): assert -8 <= v <= 7, ('const/4 range', v); self.w += [0x12 | a << 8 | (v & 15) << 12]   # P382C
    def c16(self, a, v): self.w += [0x13 | a << 8, v & 0xffff]
    def c32(self, a, v): self.w += [0x14 | a << 8, v & 0xffff, (v >> 16) & 0xffff]
    def t21(self, op, a, t): self.w += [op | a << 8, t]           # check-cast/new-instance/const-class
    def iof(self, a, b, t): self.w += [0x20 | a << 8 | b << 12, t]  # instance-of
    def b21(self, op, a, t): self.fix.append((len(self.w), t)); self.w += [op | a << 8, 0]
    def b22(self, op, a, b, t): self.fix.append((len(self.w), t)); self.w += [op | a << 8 | b << 12, 0]
    def go(self, t): self.fix.append((len(self.w), t)); self.w += [0x29, 0]   # goto/16
    def raw(self, *x): self.w += list(x)
    def done(self):
        for at, t in self.fix:
            off = self.lab[t] - at; assert -32768 <= off < 32768; self.w[at + 1] = off & 0xffff
        return self.w




class S:
    """small assembler with label fix-ups (21t, 22t, 30t)."""
    def __init__(self, base=0): self.base = base; self.w = []; self.fix = []; self.lab = {}
    def pc(self): return self.base + len(self.w)
    def L(self, n): self.lab[n] = self.pc()
    def raw(self, *x): self.w += list(x)
    def inv(self, op, m, regs):
        assert len(regs) <= 5 and all(r < 16 for r in regs)
        g = regs[4] if len(regs) == 5 else 0; p = 0
        for i, r in enumerate(regs[:4]): p |= r << (4 * i)
        self.w += [op | len(regs) << 12 | g << 8, m, p]
    def mr(self, a): self.w += [0x0a | a << 8]
    def mro(self, a): self.w += [0x0c | a << 8]
    def cs(self, a, s): assert s < 65536; self.w += [0x1a | a << 8, s]
    def c4(self, a, v): assert -8 <= v <= 7, ('const/4 range', v); self.w += [0x12 | a << 8 | (v & 15) << 12]
    def c16(self, a, v): self.w += [0x13 | a << 8, v & 0xffff]
    def c32(self, a, v): self.w += [0x14 | a << 8, v & 0xffff, (v >> 16) & 0xffff]
    def lit8(self, op, a, b, v): self.w += [op | a << 8, b | (v & 0xff) << 8]
    def b21(self, op, a, t): self.fix.append((len(self.w), self.pc(), t, 1)); self.w += [op | a << 8, 0]
    def b22(self, op, a, b, t): self.fix.append((len(self.w), self.pc(), t, 1)); self.w += [op | a << 8 | b << 12, 0]
    def go(self, t): self.fix.append((len(self.w), self.pc(), t, 2)); self.w += [0x2a, 0, 0]
    def done(self):
        for i, src, t, k in self.fix:
            off = (self.lab[t] if isinstance(t, str) else t) - src
            self.w[i + 1] = off & 0xffff
            if k == 2: self.w[i + 2] = (off >> 16) & 0xffff
            else: assert -32768 <= off < 32768
        return self.w



def one(d, cls, name):
    r = d.find(cls, name); assert len(r) == 1, (cls, name, r); return r[0]
def mid(d, cls, name, proto):
    r = [i for i, (c, p, n) in enumerate(d.methods) if c == cls and n == name and d.mname(i).endswith(proto)]
    assert len(r) == 1, (cls, name, r); return r[0]
def sid(d, s): return d.strings.index(s)


def fix_hdr(out):
    out[12:32] = hashlib.sha1(out[32:]).digest()
    struct.pack_into('<I', out, 8, zlib.adler32(bytes(out[12:])) & 0xffffffff)



def fix_outs(c):
    mx = c.outs
    for pc, op, ln in iter_insns(c.w):
        if op in range(0x6e, 0x73) or op == 0x24: mx = max(mx, c.w[pc] >> 12)
        elif op in range(0x74, 0x79) or op == 0x25: mx = max(mx, c.w[pc] >> 8)
    c.outs = mx


def iter_insns(w):
    for pc, ln, pay in walk(w):
        if not pay: yield pc, w[pc] & 0xff, ln


def find(c, pat, start=0, n=1):
    r = [i for i in range(start, len(c.w) - len(pat) + 1) if all(p is None or c.w[i + k] == p for k, p in enumerate(pat))]
    assert len(r) == n, (pat, r); return r


def rebuild_apk(src, dst, repl, add, drop=()):
    zi = zipfile.ZipFile(src)
    with open(src, 'rb') as f: blob = f.read()
    out = bytearray(); central = bytearray(); n = 0
    def emit(name, ver, flag, meth, mt, md, crc, csz, usz, payload, cver, eattr):
        nonlocal out, central, n
        fname = name.encode(); off = len(out); extra = b''
        if meth == 0:
            align = 16384 if name.endswith('.so') else 4
            need = (-(off + 30 + len(fname))) % align
            if need and need < 4: need += align
            if need: extra = struct.pack('<HH', 0xd935, need - 4) + b'\0' * (need - 4)
        out += struct.pack('<IHHHHHIIIHH', 0x04034b50, ver, flag, meth, mt, md, crc, csz, usz, len(fname), len(extra)) + fname + extra + payload
        central += struct.pack('<IHHHHHHIIIHHHHHII', 0x02014b50, cver, ver, flag, meth, mt, md, crc, csz, usz, len(fname),
                               0, 0, 0, 0, eattr, off) + fname
        n += 1
    def deflate(data):
        co = zlib.compressobj(9, zlib.DEFLATED, -15); return co.compress(data) + co.flush()
    for info in zi.infolist():
        name = info.filename
        if name.startswith('META-INF/') and name.rsplit('.', 1)[-1] in ('SF', 'RSA', 'DSA', 'EC', 'MF'): continue
        if name in drop: continue
        lh = info.header_offset
        sig, ver, flag, meth, mt, md, crc, csz, usz, nl, el = struct.unpack_from('<IHHHHHIIIHH', blob, lh)
        assert meth == 8 or not name.endswith('.so') or True
        dstart = lh + 30 + nl + el
        if name in repl:
            data = repl[name]; comp = deflate(data)
            emit(name, ver, flag & ~8, 8, mt, md, zlib.crc32(data) & 0xffffffff, len(comp), len(data), comp,
                 info.create_version | (info.create_system << 8), info.external_attr)
        else:
            assert meth == 8 or meth == 0
            emit(name, ver, flag & ~8, meth, mt, md, info.CRC, info.compress_size, info.file_size,
                 blob[dstart:dstart + info.compress_size], info.create_version | (info.create_system << 8), info.external_attr)
    for name, data in add.items():
        comp = deflate(data)
        emit(name, 20, 0, 8, 0, 0x5b74, zlib.crc32(data) & 0xffffffff, len(comp), len(data), comp, 20, 0)
    cd = len(out); out += central
    out += struct.pack('<IHHHHIIH', 0x06054b50, 0, 0, n, n, len(central), cd, 0)
    open(dst, 'wb').write(out)



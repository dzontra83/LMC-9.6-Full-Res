"""Finished ARM64 code -> C, instruction by instruction, so that it can run here without an emulator: every register is a variable, every address of an instruction a case. Knows what our own small libraries use and stops at anything else.
image(elf or .bin text by llvm-objdump) ; memory under 0x300000 is the image, all other addresses are real ones; jumps out of the code go to out(address)"""
import re, subprocess
S = {'b': (1, 'u8'), 'h': (2, 'u16')}
HEAD = '''#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64; typedef int64_t i64; typedef int32_t i32;
typedef struct { u64 x[32]; u64 v[32][2]; int n, z, c, o; u64 steps; } cpu; extern u8 *img; int out(cpu *, u64); void stop(const char *, u64);
u8 *img; static int (*outf)(cpu *, u64); int out(cpu *p, u64 a) { return outf(p, a); } static u64 bad; void stop(const char *s, u64 a) { bad = a ? a : 1; }
void setup(u8 *i, void *f) { img = i; outf = (int (*)(cpu *, u64))f; } u64 failed(void) { return bad; }
static inline u8 *M(u64 a) { return a < 0x300000 ? img + a : (u8 *)a; }
#define LD(T, a) ({ T t_; memcpy(&t_, M(a), sizeof t_); t_; })
#define ST(T, a, v) ({ T t_ = (T)(v); memcpy(M(a), &t_, sizeof t_); })
static inline float fs(u64 v) { u32 w = (u32)v; float f; memcpy(&f, &w, 4); return f; } static inline u64 sf(float f) { u32 w; memcpy(&w, &f, 4); return w; }
static inline void sub32(cpu *p, u32 a, u32 b) { u32 r = a - b; p->n = r >> 31; p->z = !r; p->c = a >= b; p->o = ((a ^ b) & (a ^ r)) >> 31; }
static inline void sub64(cpu *p, u64 a, u64 b) { u64 r = a - b; p->n = r >> 63; p->z = !r; p->c = a >= b; p->o = ((a ^ b) & (a ^ r)) >> 63; }
static inline void add32(cpu *p, u32 a, u32 b) { u32 r = a + b; p->n = r >> 31; p->z = !r; p->c = r < a; p->o = (~(a ^ b) & (a ^ r)) >> 31; }
static inline void add64(cpu *p, u64 a, u64 b) { u64 r = a + b; p->n = r >> 63; p->z = !r; p->c = r < a; p->o = (~(a ^ b) & (a ^ r)) >> 63; }
static inline void log32(cpu *p, u32 r) { p->n = r >> 31; p->z = !r; p->c = p->o = 0; } static inline void log64(cpu *p, u64 r) { p->n = r >> 63; p->z = !r; p->c = p->o = 0; }
static inline void fcm(cpu *p, float a, float b) { p->n = a < b; p->z = a == b; p->c = !(a < b); p->o = a != a || b != b; }
static inline void nzcv(cpu *p, int f) { p->n = f >> 3 & 1; p->z = f >> 2 & 1; p->c = f >> 1 & 1; p->o = f & 1; }
'''
COND = {'eq': 'p->z', 'ne': '!p->z', 'hs': 'p->c', 'cs': 'p->c', 'lo': '!p->c', 'cc': '!p->c', 'mi': 'p->n', 'pl': '!p->n', 'vs': 'p->o', 'vc': '!p->o', 'hi': '(p->c && !p->z)', 'ls': '(!p->c || p->z)', 'ge': '(p->n == p->o)', 'lt': '(p->n != p->o)', 'gt': '(!p->z && p->n == p->o)', 'le': '(p->z || p->n != p->o)'}
def rd(r):
    if r in ('xzr', 'wzr'): return '0ULL'
    if r == 'sp': return 'p->x[31]'
    k, n = r[0], int(r[1:]); return {'x': 'p->x[%d]', 'w': '((u64)(u32)p->x[%d])', 's': 'fs(p->v[%d][0])', 'd': 'p->v[%d][0]'}[k] % n
def wr(r, e):
    if r in ('xzr', 'wzr'): return '(void)(%s);' % e
    if r == 'sp': return 'p->x[31] = %s;' % e
    k, n = r[0], int(r[1:]); return {'x': 'p->x[%d] = (u64)(%s);', 'w': 'p->x[%d] = (u32)(%s);', 's': 'p->v[%d][1] = 0; p->v[%d][0] = sf(%s);', 'd': 'p->v[%d][1] = 0; p->v[%d][0] = %s;'}[k] % ((n, e) if k in 'xw' else (n, n, e))
def imm(s): return int(s.strip('#'), 0)
def num(v): return '%dULL' % (v & (1 << 64) - 1)
def split(s):
    o, d, c = [], 0, ''
    for ch in s:
        if ch in '[{': d += 1
        if ch in ']}': d -= 1
        if ch == ',' and d == 0: o.append(c.strip()); c = ''
        else: c += ch
    return o + [c.strip()] if c.strip() else o
def ext(r, m):
    """a register with what is done to it: lsl #n, sxtw #n, uxtw .."""
    v = rd(r)
    if not m: return v
    q = m.split(); n = imm(q[1]) if len(q) > 1 else 0; w = r[0] == 'w'
    if q[0] == 'lsl': return '(%s << %d)' % (v, n)
    if q[0] == 'lsr': return '(%s >> %d)' % (v, n)
    if q[0] == 'asr': return '((u64)((%s)%s >> %d))' % ('i32' if w else 'i64', v, n)
    return '((u64)(%s)%s << %d)' % ({'sxtw': 'i64)(i32', 'uxtw': 'u32', 'uxth': 'u16', 'uxtb': 'u8', 'sxth': 'i64)(int16_t', 'sxtx': 'i64'}[q[0]], v, n)
def second(a): return num(imm(a[0]) << (imm(a[1].split()[1]) if len(a) > 1 else 0)) if a[0][0] == '#' else ext(a[0], a[1] if len(a) > 1 else '')
def address(a):
    """[..] and what follows -> (before, address, after)"""
    m = re.fullmatch(r'\[([^\]]*)\](!?)', a[0]); q = split(m.group(1)); b = rd(q[0]); e = b
    if len(q) > 1: e = '%s + %s' % (b, num(imm(q[1])) if q[1][0] == '#' else ext(q[1], q[2] if len(q) > 2 else ''))
    if m.group(2): return '%s = %s; ' % (b, e), b, ''
    return ('', '(%s)' % e, ' %s += %s;' % (b, num(imm(a[1]))) if len(a) > 1 else '')
MOST = {'mul': 3, 'sdiv': 3, 'udiv': 3, 'csel': 4, 'fcsel': 4, 'csinc': 4, 'cinc': 3, 'cset': 2, 'madd': 4, 'msub': 4, 'smull': 3, 'umull': 3, 'fadd': 3, 'fsub': 3, 'fmul': 3, 'fdiv': 3, 'fmaxnm': 3, 'fminnm': 3, 'fcmp': 2, 'fmov': 2, 'sxtw': 2, 'mov': 2, 'movk': 3, 'movi': 2, 'ccmp': 4, 'fccmp': 4, 'lsl': 3, 'lsr': 3, 'asr': 3, 'ubfiz': 4, 'sbfiz': 4, 'neg': 3, 'mvn': 3, 'cmp': 3, 'cmn': 3, 'add': 4, 'sub': 4, 'and': 4, 'orr': 4, 'bic': 4, 'subs': 4}
def one(at, op, a, nxt):
    assert len(a) <= MOST.get(op, 4), (op, a)                                                        # a form with more parts than are read here stops
    W = lambda r: r[0] == 'w'; bit = lambda r: 32 if W(r) else 64; c = op.split('.')
    if op in ('nop', 'isb', 'dsb', 'dc', 'ic', 'dmb'): return ';'
    if op == 'svc': return 'p->x[0] = 0;'
    if op == 'mrs': return wr(a[0], {'CNTVCT_EL0': '(p->steps += 24000)', 'CNTFRQ_EL0': '24000000ULL', 'TPIDR_EL0': '0'}[a[1].upper()])
    if op == 'mov' and a[0][0] != 'v': return wr(a[0], num(imm(a[1])) if a[1][0] == '#' else rd(a[1]))
    if op == 'movk': s = imm(a[2].split()[1]) if len(a) > 2 else 0; return wr(a[0], '(%s & ~(0xffffULL << %d)) | %dULL << %d' % (rd(a[0]), s, imm(a[1]), s))
    if op == 'movi': assert imm(a[1]) == 0; n = int(re.match(r'[vdq](\d+)', a[0]).group(1)); return 'p->v[%d][0] = p->v[%d][1] = 0;' % (n, n)
    if op == 'mvn': return wr(a[0], '~%s' % second(a[1:]))
    if op == 'neg': return wr(a[0], '0 - %s' % second(a[1:]))
    if op in ('adr', 'adrp'): return wr(a[0], num(int(re.match(r'(0x[0-9a-f]+)', a[1]).group(1), 16)))
    if op in ('add', 'sub', 'and', 'orr', 'eor', 'bic', 'orn'): return wr(a[0], {'add': '%s + %s', 'sub': '%s - %s', 'and': '%s & %s', 'orr': '%s | %s', 'eor': '%s ^ %s', 'bic': '%s & ~%s', 'orn': '%s | ~%s'}[op] % (rd(a[1]), second(a[2:])))
    if op in ('subs', 'adds', 'cmp', 'cmn'):
        if op[0] == 'c': a = ['xzr' if a[0][0] == 'x' or a[0] == 'sp' else 'wzr'] + a
        x, y = rd(a[1]), second(a[2:]); s = op in ('subs', 'cmp'); z = '%s%d(p, %s, %s);' % ('sub' if s else 'add', bit(a[1]), x, y); return '{ u64 q_ = %s %s %s; %s %s }' % (x, '-' if s else '+', y, z, wr(a[0], 'q_'))
    if op in ('ands', 'tst'):
        if op == 'tst': a = ['wzr' if W(a[0]) else 'xzr'] + a
        return '{ u64 q_ = %s & %s; log%d(p, q_); %s }' % (rd(a[1]), second(a[2:]), bit(a[1]), wr(a[0], 'q_'))
    if op in ('ccmp', 'fccmp'):
        if op[0] == 'f': return 'if (%s) fcm(p, %s, %s); else nzcv(p, %d);' % (COND[a[3]], rd(a[0]), rd(a[1]), imm(a[2]))
        return 'if (%s) sub%d(p, %s, %s); else nzcv(p, %d);' % (COND[a[3]], bit(a[0]), rd(a[0]), second(a[1:2]), imm(a[2]))
    if op in ('lsl', 'lsr', 'asr'):
        n = '%d' % imm(a[2]) if a[2][0] == '#' else '(%s & %d)' % (rd(a[2]), bit(a[0]) - 1); return wr(a[0], '%s %s %s' % (('(%s)' % ('i32' if W(a[0]) else 'i64') if op == 'asr' else '') + rd(a[1]), '<<' if op == 'lsl' else '>>', n))
    if op in ('ubfiz', 'sbfiz', 'ubfx', 'sbfx'):
        l, w = imm(a[2]), imm(a[3]); v = rd(a[1]); s = op[0] == 's'
        if op.endswith('iz'): return wr(a[0], '((%s)(%s << %d) >> %d) << %d' % ('i64' if s else 'u64', v, 64 - w, 64 - w, l))
        return wr(a[0], '(%s)(%s << %d) >> %d' % ('i64' if s else 'u64', v, 64 - l - w, 64 - w))
    if op in ('sxtw', 'sxth', 'sxtb', 'uxth', 'uxtb'): return wr(a[0], '(i64)(%s)%s' % ({'sxtw': 'i32', 'sxth': 'int16_t', 'sxtb': 'int8_t', 'uxth': 'u16', 'uxtb': 'u8'}[op], rd(a[1])))
    if op == 'mul': return wr(a[0], '%s * %s' % (rd(a[1]), rd(a[2])))
    if op in ('madd', 'msub'): return wr(a[0], '%s %s %s * %s' % (rd(a[3]), '+' if op == 'madd' else '-', rd(a[1]), rd(a[2])))
    if op in ('smull', 'umull'): t = 'i64)(i32' if op[0] == 's' else 'u64)(u32'; return wr(a[0], '(%s)%s * (%s)%s' % (t, rd(a[1]), t, rd(a[2])))
    if op in ('sdiv', 'udiv'): t = ('i' if op[0] == 's' else 'u') + str(bit(a[0])); return wr(a[0], '%s ? (u64)((%s)%s / (%s)%s) : 0' % (rd(a[2]), t, rd(a[1]), t, rd(a[2])))
    if op in ('csel', 'fcsel'): return wr(a[0], '%s ? %s : %s' % (COND[a[3]], rd(a[1]), rd(a[2])))
    if op == 'csinc': return wr(a[0], '%s ? %s : %s + 1' % (COND[a[3]], rd(a[1]), rd(a[2])))
    if op == 'cinc': return wr(a[0], '%s ? %s + 1 : %s' % (COND[a[2]], rd(a[1]), rd(a[1])))
    if op in ('cset', 'csetm'): return wr(a[0], '%s ? %s : 0' % (COND[a[1]], '1ULL' if op == 'cset' else '~0ULL'))
    if op in ('ldp', 'stp'):
        pre, e, post = address(a[2:]); n = {'x': 8, 'd': 8, 'w': 4, 's': 4, 'q': 16}[a[0][0]]
        if n == 16: x, y = a[0][1:], a[1][1:]; k = 'memcpy(p->v[%s], M(e_), 16); memcpy(p->v[%s], M(e_ + 16), 16);' if op == 'ldp' else 'memcpy(M(e_), p->v[%s], 16); memcpy(M(e_ + 16), p->v[%s], 16);'; return '{ %su64 e_ = %s; %s%s }' % (pre, e, k % (x, y), post)
        if op == 'stp': return '{ %su64 e_ = %s; %s%s }' % (pre, e, ' '.join('ST(u%d, e_ + %d, %s);' % (8 * n, n * i, 'p->v[%s][0]' % r[1:] if r[0] in 'ds' else rd(r)) for i, r in enumerate(a[:2])), post)
        return '{ %su64 e_ = %s; u64 a_ = LD(u%d, e_), b_ = LD(u%d, e_ + %d); %s%s }' % (pre, e, 8 * n, 8 * n, n, ' '.join('p->v[%s][1] = 0; p->v[%s][0] = %s;' % (r[1:], r[1:], v) if r[0] in 'ds' else wr(r, v) for r, v in zip(a[:2], ('a_', 'b_'))), post)
    m = re.fullmatch(r'(ldr|ldur|str|stur|ldxr)(s?)([bhw]?)', op)
    if m:
        if a[0][0] == 'q':
            pre, e, post = address(a[1:]); n = a[0][1:]; return '{ %su64 e_ = %s; %s%s }' % (pre, e, 'memcpy(p->v[%s], M(e_), 16);' % n if m.group(1)[0] == 'l' else 'memcpy(M(e_), p->v[%s], 16);' % n, post)
        pre, e, post = address(a[1:]); r = a[0]; n = {'b': 8, 'h': 16, 'w': 32}.get(m.group(3)) or {'x': 64, 'd': 64, 'w': 32, 's': 32}[r[0]]
        if m.group(1)[0] == 's': return '{ %sST(u%d, %s, %s);%s }' % (pre, n, e, 'p->v[%s][0]' % r[1:] if r[0] in 'ds' else rd(r), post)
        if r[0] in 'ds': return '{ %su64 t0_ = LD(u%d, %s); p->v[%s][1] = 0; p->v[%s][0] = t0_;%s }' % (pre, n, e, r[1:], r[1:], post)
        return '{ %su64 t0_ = (u64)%sLD(u%d, %s);%s %s }' % (pre, '(i64)(%s)' % {8: 'int8_t', 16: 'int16_t', 32: 'i32'}[n] if m.group(2) else '', n, e, post, wr(r, 't0_'))
    if op == 'stxr': pre, e, post = address(a[2:]); return '{ ST(u%d, %s, %s); %s }' % (bit(a[1]), e, rd(a[1]), wr(a[0], '0'))
    if op == 'fmov':
        if a[1][0] == '#': return wr(a[0], '%sf' % float(a[1][1:]))
        if a[0][0] in 'wx': return wr(a[0], 'p->v[%s][0]' % a[1][1:])
        if a[1][0] in 'wx': n = a[0][1:]; return 'p->v[%s][1] = 0; p->v[%s][0] = %s;' % (n, n, rd(a[1]))
        return wr(a[0], rd(a[1]))
    if op in ('fadd', 'fsub', 'fmul', 'fdiv'): assert a[0][0] == 's'; return wr(a[0], '%s %s %s' % (rd(a[1]), {'fadd': '+', 'fsub': '-', 'fmul': '*', 'fdiv': '/'}[op], rd(a[2])))
    if op in ('fmaxnm', 'fminnm'): return wr(a[0], '%sf(%s, %s)' % (op[:4], rd(a[1]), rd(a[2])))
    if op in ('fmadd', 'fmsub', 'fnmsub', 'fnmadd'): x, y, z = map(rd, a[1:]); return wr(a[0], {'fmadd': 'fmaf(%s, %s, %s)', 'fmsub': 'fmaf(-%s, %s, %s)', 'fnmsub': 'fmaf(%s, %s, -%s)', 'fnmadd': 'fmaf(-%s, %s, -%s)'}[op] % (x, y, z))
    if op == 'fneg': return wr(a[0], '-%s' % rd(a[1]))
    if op == 'fcmp': return 'fcm(p, %s, %s);' % (rd(a[0]), '0.f' if a[1][0] == '#' else rd(a[1]))
    if op in ('scvtf', 'ucvtf'): return wr(a[0], '(float)(%s)%s%s' % (('i' if op[0] == 's' else 'u') + str(bit(a[1])), rd(a[1]), ' / %d.f' % (1 << imm(a[2])) if len(a) > 2 else ''))
    if op in ('fcvtzs', 'fcvtzu'):
        assert len(a) == 2; return wr(a[0], '(%s)%s' % (('i' if op[-1] == 's' else 'u') + str(bit(a[0])), rd(a[1])))
    t = lambda s: int(re.match(r'0x([0-9a-f]+)', s).group(1), 16)
    if op == 'b': return 'GO(%d);' % t(a[0])
    if c[0] == 'b' and len(c) == 2: return 'if (%s) GO(%d);' % (COND[c[1]], t(a[0]))
    if op in ('cbz', 'cbnz'): return 'if (%s%s) GO(%d);' % ('!' if op == 'cbz' else '', rd(a[0]), t(a[1]))
    if op in ('tbz', 'tbnz'): return 'if (%s(%s >> %d & 1)) GO(%d);' % ('!' if op == 'tbz' else '', rd(a[0]), imm(a[1]), t(a[2]))
    if op == 'bl': return 'p->x[30] = %d; GO(%d);' % (nxt, t(a[0]))
    if op == 'blr': return '{ u64 q_ = %s; p->x[30] = %d; GO(q_); }' % (rd(a[0]), nxt)
    if op == 'br': return 'GO(%s);' % rd(a[0])
    if op == 'ret': return 'GO(p->x[30]);'
    raise NotImplementedError('%x %s %s' % (at, op, a))
def translate(elf, name='run'):
    t = subprocess.run(['llvm-objdump', '-d', '--no-show-raw-insn', elf], check=True, capture_output=True, text=True).stdout; o = []; seen = set()
    for l in t.split('\n'):
        m = re.match(r'\s*([0-9a-f]+):\s+(\S+)\s*(.*)$', l)
        if not m or re.fullmatch(r'[0-9a-f]{2}', m.group(2)): continue                                    # constants lie between the code
        at = int(m.group(1), 16); a = re.sub(r'//.*|<[^>]*>', '', m.group(3)).strip()
        if m.group(2) in ('.word', '<unknown>', 'udf'): continue
        seen.add(m.group(2)); o.append('case %d: p->steps++; %s' % (at, one(at, m.group(2), split(a), at + 4)))
    return HEAD + '#define GO(a) do { pc = (a); goto again; } while (0)\n__attribute__((optimize("O1"))) void %s(cpu *p, u64 pc, u64 end) { again: if (bad || pc == end) return; switch (pc) {\n' % name + '\n'.join(o) + '\ndefault: if (out(p, pc)) { pc = p->x[30]; goto again; } stop("jump", pc); return; } }\n', seen

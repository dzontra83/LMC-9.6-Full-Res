#include "a64.h"
#include <string.h>
#include <math.h>
#include <stdio.h>
const char *a64_why; u64 a64_where; u64 a64_ret = 0x7ffff0000000ull;
#define NH 65536
static struct { u64 a; hook f; } H[NH];
void a64_hook(u64 a, hook f) { u32 i = (u32)((a >> 2) * 2654435761u) >> 16; while (H[i].a && H[i].a != a) i = (i + 1) & (NH - 1); H[i].a = a; H[i].f = f; }
static u8 page[1 << 20];                                                       // coarse: is there a hook in this 4 KB page (hashed)?
u64 a64_skip;                                  // the next look-up of this address finds nothing (a hook calls what it replaced)
static inline hook find(u64 a) { if (a == a64_skip) { a64_skip = 0; return 0; } u32 i = (u32)((a >> 2) * 2654435761u) >> 16; while (H[i].a) { if (H[i].a == a) return H[i].f; i = (i + 1) & (NH - 1); } return 0; }
#define FAIL(s) do { a64_why = s; a64_where = p->pc; return 1; } while (0)
#define B(hi, lo) ((w >> (lo)) & ((1u << ((hi) - (lo) + 1)) - 1))
#define b1(n) ((w >> (n)) & 1)
#define LD(T, a) ({ T t_; memcpy(&t_, (void *)(u64)(a), sizeof t_); t_; })
#define ST(T, a, v) ({ T t_ = (T)(v); memcpy((void *)(u64)(a), &t_, sizeof t_); })
static inline i64 sx(u64 v, int n) { return (i64)(v << (64 - n)) >> (64 - n); }
static inline u64 ror(u64 v, int r, int n) { u64 m = n == 64 ? ~0ull : (1ull << n) - 1; v &= m; r %= n; return r ? ((v >> r) | (v << (n - r))) & m : v; }
static int bitmask(u32 N, u32 immr, u32 imms, int reg, u64 *wm, u64 *tm) {
  int len = 31 - __builtin_clz((N << 6 | (~imms & 63)) | 0); if ((N << 6 | (~imms & 63)) == 0 || len < 1) return 1; int es = 1 << len; if (es > reg) return 1; u32 l = es - 1, S = imms & l, R = immr & l; if (wm && S == l && !tm) return 1;
  u64 m = es == 64 ? ~0ull : (1ull << es) - 1, we = S == 63 ? ~0ull : (1ull << (S + 1)) - 1, d = (S - R) & l, te = d == 63 ? ~0ull : (1ull << (d + 1)) - 1; we = ror(we, R, es) & m; if (R == 0) we &= m;
  u64 a = 0, b = 0; for (int i = 0; i < 64; i += es) { a |= we << i; b |= te << i; } if (wm) *wm = reg == 32 ? (u32)a : a; if (tm) *tm = reg == 32 ? (u32)b : b; return 0; }
static inline int cond(cpu *p, int c) { int r; switch (c >> 1) { case 0: r = p->z; break; case 1: r = p->c; break; case 2: r = p->n; break; case 3: r = p->o; break; case 4: r = p->c && !p->z; break; case 5: r = p->n == p->o; break; case 6: r = p->n == p->o && !p->z; break; default: return 1; } return r ^ (c & 1); }
static inline u64 addf(cpu *p, u64 a, u64 b, int c, int sf) { if (sf) { u64 r = a + b + c; p->n = r >> 63; p->z = !r; p->c = ((u128)a + b + c) >> 64; p->o = (~(a ^ b) & (a ^ r)) >> 63; return r; } u32 x = a, y = b, r = x + y + c; p->n = r >> 31; p->z = !r; p->c = ((u64)x + y + c) >> 32; p->o = (~(x ^ y) & (x ^ r)) >> 31; return r; }
static inline u64 shft(u64 v, int t, int n, int sf) { if (!sf) { u32 x = v; switch (t) { case 0: return (u32)(x << n); case 1: return x >> n; case 2: return (u32)((i32)x >> n); default: return ror(x, n, 32); } } switch (t) { case 0: return v << n; case 1: return v >> n; case 2: return (u64)((i64)v >> n); default: return ror(v, n, 64); } }
static inline u64 extr(u64 v, int o, int s) { switch (o) { case 0: v = (u8)v; break; case 1: v = (u16)v; break; case 2: v = (u32)v; break; case 4: v = (i64)(i8)v; break; case 5: v = (i64)(i16)v; break; case 6: v = (i64)(i32)v; break; } return v << s; }
#define X(r) ((r) == 31 ? 0 : p->x[r])
#define W(r) ((r) == 31 ? 0 : (u32)p->x[r])
#define SX(r, v) do { u64 v_ = (v); if ((r) != 31) p->x[r] = v_; } while (0)
#define SW(r, v) do { u32 v_ = (u32)(v); if ((r) != 31) p->x[r] = v_; } while (0)
#define RS(r, v) do { if (sf) SX(r, v); else SW(r, v); } while (0)
#define R(r) (sf ? X(r) : (u64)W(r))
// ---- floating point helpers
static inline f32 bf(u32 v) { f32 f; memcpy(&f, &v, 4); return f; } static inline u32 fb(f32 f) { u32 v; memcpy(&v, &f, 4); return v; } static inline f64 bd(u64 v) { f64 f; memcpy(&f, &v, 8); return f; } static inline u64 db(f64 f) { u64 v; memcpy(&v, &f, 8); return v; }
static inline f16 bh(u16 v) { f16 f; memcpy(&f, &v, 2); return f; } static inline u16 hb(f16 f) { u16 v; memcpy(&v, &f, 2); return v; }
static f64 expimm(u32 i, int t) { int s = i >> 7, m = i & 15, e = (i >> 4 & 7); int x = (e & 4) ? (e & 3) - 3 : (e & 3) + 1; f64 v = ldexp(1 + m / 16., x); return s ? -v : v; }
static f64 rnd(f64 v, int m) { switch (m) { case 0: return nearbyint(v); case 1: return ceil(v); case 2: return floor(v); case 3: return trunc(v); default: return round(v); } }   // 0 even, 1 up, 2 down, 3 zero, 4 away
static u64 f2i(f64 v, int uns, int bits, int m) { if (v != v) return 0; v = rnd(v, m); if (uns) { if (v <= 0) return 0; f64 t = bits == 64 ? 18446744073709551616. : ldexp(1, bits); if (v >= t) return bits == 64 ? ~0ull : (1ull << bits) - 1; return (u64)v; }
  f64 t = ldexp(1, bits - 1); if (v >= t) return (1ull << (bits - 1)) - 1; if (v < -t) return bits == 64 ? 1ull << 63 : ((u64)-(i64)t) & ((bits == 64 ? 0 : 1ull << bits) - 1); u64 r = (u64)(i64)v; return bits == 64 ? r : r & ((1ull << bits) - 1); }
#define FMINMAX(T) static inline T max_##T(T a, T b) { return a != a ? a : b != b ? b : (a == 0 && b == 0) ? (signbit((f64)a) ? b : a) : a > b ? a : b; } static inline T min_##T(T a, T b) { return a != a ? a : b != b ? b : (a == 0 && b == 0) ? (signbit((f64)a) ? a : b) : a < b ? a : b; } \
  static inline T maxnm_##T(T a, T b) { return a != a ? b : b != b ? a : max_##T(a, b); } static inline T minnm_##T(T a, T b) { return a != a ? b : b != b ? a : min_##T(a, b); }
FMINMAX(f16) FMINMAX(f32) FMINMAX(f64)
static u32 recip8(u32 a) { a = a * 2 + 1; u32 b = (1u << 19) / a; return (b + 1) / 2; }                      // 256..511 -> 256..511
static u32 rsqrt8(u32 a) { if (a < 256) a = a * 2 + 1; else { a = (a >> 1) << 1; a = (a + 1) * 2; } u32 b = 512; while ((u64)a * (b + 1) * (b + 1) < (1ull << 28)) b++; return (b + 1) / 2; }
static f32 frecpe(f32 v) { u32 u = fb(v), s = u & 0x80000000u, m = u & 0x7fffff; int e = u >> 23 & 255; if (v != v) return v; if (e == 255) return bf(s); if (e == 0 && m == 0) return bf(s | 0x7f800000); if (fabsf(v) < ldexpf(1, -128)) return bf(s | 0x7f7fffff);
  u64 fr = (u64)m << 29; int ex = e; if (e == 0) { if (!(fr >> 51 & 1)) { ex = -1; fr = (fr << 2) & 0xfffffffffffffull; } else fr = (fr << 1) & 0xfffffffffffffull; } u32 sc = 256 | (u32)(fr >> 44); int re = 253 - ex; u64 est = recip8(sc); fr = (est & 255) << 44; if (re == 0) fr = 1ull << 51 | fr >> 1; else if (re == -1) { fr = 1ull << 50 | fr >> 2; re = 0; } return bf(s | (u32)re << 23 | (u32)(fr >> 29)); }
static f32 frsqrte(f32 v) { u32 u = fb(v), m = u & 0x7fffff; int e = u >> 23 & 255; if (v != v) return v; if (e == 0 && m == 0) return bf((u & 0x80000000u) | 0x7f800000); if (u >> 31) return NAN; if (e == 255) return 0;
  u64 fr = (u64)m << 29; if (e == 0) { while (!(fr >> 51 & 1)) { fr <<= 1; e--; } fr = (fr << 1) & 0xfffffffffffffull; } u32 sc = (e & 1) ? 128 | (u32)(fr >> 45) : 256 | (u32)(fr >> 44); int re = (380 - e) / 2; u32 est = rsqrt8(sc); return bf((u32)re << 23 | (est & 255) << 15); }
static f64 frecped(f64 v) { return (f64)frecpe((f32)v); }
static f16 frecpeh(f16 v) { f32 a = v; if (a == 0) return bh(hb(v) | 0x7c00); if (isinf(a)) return bh(hb(v) & 0x8000); int e; f32 m = frexpf(fabsf(a), &e); u32 sc = (u32)(m * 512); u32 est = recip8(sc); f32 r = ldexpf(est / 256.f, -e); return (f16)(a < 0 ? -r : r); }
static f16 frsqrteh(f16 v) { f32 a = v; if (a == 0) return bh(0x7c00); if (a < 0) return bh(0x7e00); if (isinf(a)) return 0; return (f16)frsqrte(a); }
static inline u64 satu(i128 v, int n, cpu *p) { if (v < 0) { p->fpsr |= 1 << 27; return 0; } i128 m = ((i128)1 << n) - 1; if (v > m) { p->fpsr |= 1 << 27; return (u64)m; } return (u64)v; }
static inline u64 sats(i128 v, int n, cpu *p) { i128 m = ((i128)1 << (n - 1)) - 1; if (v > m) { p->fpsr |= 1 << 27; v = m; } if (v < -m - 1) { p->fpsr |= 1 << 27; v = -m - 1; } return n == 64 ? (u64)(i64)v : (u64)v & ((1ull << n) - 1); }
static inline u64 gu(const V *v, int s, int i) { switch (s) { case 0: return v->b[i]; case 1: return v->h[i]; case 2: return v->s[i]; default: return v->d[i]; } }
static inline i64 gs(const V *v, int s, int i) { switch (s) { case 0: return v->sb[i]; case 1: return v->sh[i]; case 2: return v->ss[i]; default: return v->sd[i]; } }
static inline void pu(V *v, int s, int i, u64 x) { switch (s) { case 0: v->b[i] = x; break; case 1: v->h[i] = x; break; case 2: v->s[i] = x; break; default: v->d[i] = x; } }
static inline i64 rshift(i128 v, int n, int r) { if (n >= 128) return v < 0 && !r ? -1 : 0; return (i64)((v + (r && n ? (i128)1 << (n - 1) : 0)) >> n); }
static inline u64 rshiftu(u128 v, int n, int r) { if (n >= 128) return 0; return (u64)((v + (r && n ? (u128)1 << (n - 1) : 0)) >> n); }
// shift by a register, signed / unsigned, rounding, saturating
static u64 shl_reg(u64 uv, i64 sv, int sh, int U, int r, int q, int s, cpu *p) { int n = 8 << s; if (sh >= 0) { if (sh >= n) { if (!q) return 0; if (U) return uv ? satu((i128)1 << 100, n, p) : 0; return sv ? sats(sv > 0 ? (i128)1 << 100 : -((i128)1 << 100), n, p) : 0; }
    if (!q) return uv << sh; return U ? satu((i128)((u128)uv << sh), n, p) : sats((i128)sv << sh, n, p); }
  sh = -sh; if (U) { if (sh > n) return 0; return rshiftu(uv, sh, r); } if (sh > n) sh = n; if (sh == n && r) return (u64)rshift(sv, n, 1); return (u64)rshift(sv, sh > 63 ? 63 + (sh > 64) : sh, r); }
#define EACH(n) for (int i = 0; i < (n); i++)
#define TYP(U_, body) switch (sz) { case 0: { typedef u8 U; typedef i8 S; EACH(q ? 16 : 8) { body } } break; case 1: { typedef u16 U; typedef i16 S; EACH(q ? 8 : 4) { body } } break; case 2: { typedef u32 U; typedef i32 S; EACH(q ? 4 : 2) { body } } break; default: { typedef u64 U; typedef i64 S; EACH(q ? 2 : 1) { body } } }
#define UA (((U *)&a)[i])
#define UB (((U *)&b)[i])
#define SA (((S *)&a)[i])
#define SB (((S *)&b)[i])
#define UD (((U *)&d)[i])
#define UR (((U *)&r)[i])
static int simd(cpu *p, u32 w); static int fpsc(cpu *p, u32 w); static int ldst(cpu *p, u32 w);
static int step_dpi(cpu *p, u32 w) { int sf = b1(31), rd = w & 31, rn = B(9, 5); switch (B(25, 23)) {
  case 0: case 1: { i64 im = sx((u64)B(23, 5) << 2 | B(30, 29), 21); SX(rd, b1(31) ? (p->pc & ~0xfffull) + (im << 12) : p->pc + im); return 0; }
  case 2: case 3: { if (B(25, 23) == 3) FAIL("mte"); u64 im = B(21, 10); if (b1(22)) im <<= 12; u64 a = p->x[rn]; if (!sf) a = (u32)a; u64 r; if (b1(29)) { r = b1(30) ? addf(p, a, sf ? ~im : (u32)~im, 1, sf) : addf(p, a, im, 0, sf); RS(rd, r); } else { r = b1(30) ? a - im : a + im; p->x[rd] = sf ? r : (u32)r; } return 0; }
  case 4: { u64 m; if (bitmask(b1(22), B(21, 16), B(15, 10), sf ? 64 : 32, &m, 0)) FAIL("bitmask"); u64 a = R(rn), r; switch (B(30, 29)) { case 0: r = a & m; break; case 1: r = a | m; break; case 2: r = a ^ m; break; default: r = a & m; } if (B(30, 29) == 3) { p->n = r >> (sf ? 63 : 31) & 1; p->z = !(sf ? r : (u32)r); p->c = p->o = 0; RS(rd, r); } else p->x[rd] = sf ? r : (u32)r; return 0; }
  case 5: { int s = B(22, 21) * 16; u64 im = (u64)B(20, 5) << s; switch (B(30, 29)) { case 0: RS(rd, ~im); break; case 2: RS(rd, im); break; case 3: RS(rd, (R(rd) & ~(0xffffull << s)) | im); break; default: FAIL("movw"); } return 0; }
  case 6: { u64 wm, tm; int o = B(30, 29), r_ = B(21, 16), s_ = B(15, 10); if (bitmask(b1(22), r_, s_, sf ? 64 : 32, &wm, &tm)) FAIL("bfm"); u64 a = R(rn), bot = ror(a, r_, sf ? 64 : 32) & wm, r; if (o == 0) { u64 top = (a >> s_ & 1) ? ~0ull : 0; r = (top & ~tm) | (bot & tm); } else if (o == 1) { u64 d = R(rd); r = (d & ~tm) | (((d & ~wm) | bot) & tm); } else r = bot & tm; RS(rd, r); return 0; }
  default: { int l = B(15, 10); u64 a = R(rn), b = R(B(20, 16)); if (sf) SX(rd, l ? (b >> l) | (a << (64 - l)) : b); else SW(rd, l ? ((u32)b >> l) | ((u32)a << (32 - l)) : b); return 0; } } }
static int step_dpr(cpu *p, u32 w) { int sf = b1(31), rd = w & 31, rn = B(9, 5), rm = B(20, 16);
  if (!b1(28)) { if (!b1(24)) { u64 b = shft(R(rm), B(23, 22), B(15, 10), sf), a = R(rn), r; if (b1(21)) b = ~b; switch (B(30, 29)) { case 0: r = a & b; break; case 1: r = a | b; break; case 2: r = a ^ b; break; default: r = a & b; if (!sf) r = (u32)r; p->n = r >> (sf ? 63 : 31) & 1; p->z = !r; p->c = p->o = 0; } RS(rd, r); return 0; }
    if (!b1(21)) { u64 b = shft(R(rm), B(23, 22), B(15, 10), sf), a = R(rn); if (b1(29)) { u64 r = b1(30) ? addf(p, a, ~b, 1, sf) : addf(p, a, b, 0, sf); RS(rd, r); } else RS(rd, b1(30) ? a - b : a + b); return 0; }
    { u64 b = extr(X(rm), B(15, 13), B(12, 10)), a = sf ? p->x[rn] : (u32)p->x[rn]; if (b1(29)) { u64 r = b1(30) ? addf(p, a, ~b, 1, sf) : addf(p, a, b, 0, sf); RS(rd, r); } else { u64 r = b1(30) ? a - b : a + b; p->x[rd] = sf ? r : (u32)r; } return 0; } }
  int o = B(24, 21); if (o >= 8) { u64 a = R(rn), b = R(rm), c = R(B(14, 10)); int n = b1(15); switch (B(23, 21)) { case 0: RS(rd, n ? c - a * b : c + a * b); return 0; case 1: { i64 m = (i64)(i32)a * (i32)b; c = X(B(14, 10)); SX(rd, n ? c - m : c + m); return 0; } case 2: SX(rd, (u64)((i128)(i64)X(rn) * (i64)X(rm) >> 64)); return 0; case 5: { u64 m = (u64)(u32)a * (u32)b; c = X(B(14, 10)); SX(rd, n ? c - m : c + m); return 0; } case 6: SX(rd, (u64)((u128)X(rn) * X(rm) >> 64)); return 0; } FAIL("dp3"); }
  switch (o) { case 0: { u64 a = R(rn), b = R(rm); if (b1(30)) b = ~b; if (!sf) b = (u32)b; if (b1(29)) RS(rd, addf(p, a, b, p->c, sf)); else RS(rd, a + b + p->c); return 0; }
    case 2: { if (cond(p, B(15, 12))) { u64 a = R(rn), b = b1(11) ? (u64)rm : R(rm); if (b1(30)) addf(p, a, ~b, 1, sf); else addf(p, a, b, 0, sf); } else { p->n = b1(3); p->z = b1(2); p->c = b1(1); p->o = b1(0); } return 0; }
    case 4: { u64 r; if (cond(p, B(15, 12))) r = R(rn); else { r = R(rm); if (b1(30)) r = ~r; if (b1(10)) r++; } RS(rd, r); return 0; }
    case 6: { if (b1(30)) { u64 a = R(rn); int n = sf ? 64 : 32; u64 r = 0; switch (B(15, 10)) { case 0: EACH(n) if (a >> i & 1) r |= 1ull << (n - 1 - i); break; case 1: r = (a >> 8 & 0x00ff00ff00ff00ffull) | (a & 0x00ff00ff00ff00ffull) << 8; break; case 2: r = sf ? (u64)__builtin_bswap32(a >> 32) << 32 | __builtin_bswap32(a) : __builtin_bswap32(a); break; case 3: r = __builtin_bswap64(a); break;
          case 4: r = sf ? (a ? __builtin_clzll(a) : 64) : ((u32)a ? __builtin_clz(a) : 32); break; case 5: { i64 s = sf ? (i64)a : (i64)(i32)a; u64 t = s < 0 ? ~s : s; r = (t ? __builtin_clzll(t) : 64) - 1 - (64 - n); } break; default: FAIL("dp1"); } RS(rd, r); return 0; }
        u64 a = R(rn), b = R(rm); int m = sf ? 63 : 31; switch (B(15, 10)) { case 2: RS(rd, b ? a / b : 0); return 0; case 3: if (sf) SX(rd, b ? ((i64)a == INT64_MIN && (i64)b == -1 ? a : (u64)((i64)a / (i64)b)) : 0); else SW(rd, b ? ((i32)a == INT32_MIN && (i32)b == -1 ? (u32)a : (u32)((i32)a / (i32)b)) : 0); return 0; case 8: RS(rd, shft(a, 0, b & m, sf)); return 0; case 9: RS(rd, shft(a, 1, b & m, sf)); return 0; case 10: RS(rd, shft(a, 2, b & m, sf)); return 0; case 11: RS(rd, shft(a, 3, b & m, sf)); return 0;
          case 16: case 17: case 18: case 19: case 20: case 21: case 22: case 23: { u32 crc = (u32)a; int by = 1 << (B(11, 10)); u64 v = X(rm); u32 pol = b1(12) ? 0x82f63b78u : 0xedb88320u; EACH(by) { crc ^= (u8)(v >> (8 * i)); for (int k = 0; k < 8; k++) crc = crc >> 1 ^ (crc & 1 ? pol : 0); } SW(rd, crc); return 0; } } FAIL("dp2"); } } FAIL("dpr"); }
void (*a64_sys)(cpu *);                         // system calls of the guest
#ifdef PROF
void (*prof_call)(cpu *, u64), (*prof_ret)(cpu *, u64);
#define PCALL(p, a) do { if (prof_call) prof_call(p, a); } while (0)
#define PRET(p, a) do { if (prof_ret) prof_ret(p, a); } while (0)
#else
#define PCALL(p, a) (void)0
#define PRET(p, a) (void)0
#endif
static int step_br(cpu *p, u32 w) { u32 t = w >> 26; if (t == 0x05 || t == 0x25) { if (t == 0x25) { p->x[30] = p->pc + 4; PCALL(p, p->pc + sx((u64)B(25, 0) << 2, 28)); } p->pc += sx((u64)B(25, 0) << 2, 28) - 4; return 0; }
  if ((w & 0x7e000000) == 0x34000000) { u64 v = b1(31) ? X(w & 31) : W(w & 31); if ((v != 0) == b1(24)) p->pc += sx((u64)B(23, 5) << 2, 21) - 4; return 0; }
  if ((w & 0x7e000000) == 0x36000000) { int n = b1(31) << 5 | B(23, 19); if ((X(w & 31) >> n & 1) == b1(24)) p->pc += sx((u64)B(18, 5) << 2, 16) - 4; return 0; }
  if ((w & 0xff000010) == 0x54000000) { if (cond(p, w & 15)) p->pc += sx((u64)B(23, 5) << 2, 21) - 4; return 0; }
  if ((w & 0xfe000000) == 0xd6000000) { int o = B(24, 21); u64 a = X(B(9, 5)); if (o == 1 || o == 9) { p->x[30] = p->pc + 4; PCALL(p, a); } if (o == 2 || o == 10) PRET(p, a); if (o == 2 && B(20, 16) == 31 && B(15, 10) != 0) a = p->x[30]; p->pc = a - 4; return 0; }
  if ((w & 0xffc00000) == 0xd5000000) { if ((w & 0xfff00000) == 0xd5300000) { u32 r = B(20, 5); u64 v = 0; if (r == 0xde82) v = p->tls; else if (r == 0xda20) v = p->fpcr; else if (r == 0xda21) v = p->fpsr; else if (r == 0xdf02) v = p->steps; else if (r == 0xdf00) v = 1000000000; else if (r == 0xd801) v = 0x8444c004; else if (r == 0xd807) v = 4; else if (r == 0xda10) v = (u64)p->n << 31 | (u64)p->z << 30 | (u64)p->c << 29 | (u64)p->o << 28; SX(w & 31, v); return 0; }
    if ((w & 0xfff00000) == 0xd5100000) { u32 r = B(20, 5); u64 v = X(w & 31); if (r == 0xda20) p->fpcr = v; else if (r == 0xda21) p->fpsr = v; else if (r == 0xde82) p->tls = v; else if (r == 0xda10) { p->n = v >> 31 & 1; p->z = v >> 30 & 1; p->c = v >> 29 & 1; p->o = v >> 28 & 1; } return 0; }
    if ((w & 0xffffffe0) == 0xd50b7420) { u64 a = X(w & 31) & ~63ull; memset((void *)a, 0, 64); return 0; } return 0; }
  if ((w & 0xffe0001f) == 0xd4200000) FAIL("brk"); if ((w & 0xffe0001f) == 0xd4000001) { if (a64_sys) { a64_sys(p); return 0; } FAIL("svc"); } FAIL("branch"); }
static int step(cpu *p, u32 w) { switch (B(28, 25)) { case 8: case 9: return step_dpi(p, w); case 10: case 11: return step_br(p, w); case 4: case 6: case 12: case 14: return ldst(p, w); case 5: case 13: return step_dpr(p, w); case 7: case 15: return simd(p, w); } FAIL("unknown class"); }
#ifdef TWIN
void (*a64_tick)(cpu *);                        // now and then: another photo's turn
#define TICK(p) do { if (!((p)->steps & 0x3ffff) && a64_tick) a64_tick(p); } while (0)
#else
#define TICK(p) (void)0
#endif
static int loop(cpu *p, u64 stop) { for (;;) { if (__builtin_expect(p->pc == stop, 0)) return 0; if (__builtin_expect(page[(p->pc >> 12) & 0xfffff], 0)) { hook f = find(p->pc); if (f) { u64 at = p->pc; f(p); if (a64_why) return 1; if (p->pc == at) { PRET(p, p->x[30]); p->pc = p->x[30]; } continue; } }
    u32 w = LD(u32, p->pc); if (__builtin_expect(step(p, w), 0)) return 1; p->pc += 4; p->steps++; TICK(p); } }
static u8 pinit; static void pages(void) { memset(page, 0, sizeof page); EACH(NH) if (H[i].a) page[(H[i].a >> 12) & 0xfffff] = 1; pinit = 1; }
int a64_run(cpu *p, u64 at) { pages(); a64_why = 0; p->x[30] = a64_ret; p->pc = at; return loop(p, a64_ret); }
u64 a64_call(cpu *p, u64 at) { u64 lr = p->x[30], pc = p->pc; static int depth; u64 r = a64_ret + 16 * ++depth; p->x[30] = r; p->pc = at; loop(p, r); depth--; p->x[30] = lr; p->pc = pc; return p->x[0]; }
// ---- loads and stores
#ifdef TRACE
u64 tr_lo, tr_hi; void (*tr_f)(cpu *, u64, int);
#define TR(a, n) do { if ((u64)(a) < tr_hi && (u64)(a) + (n) > tr_lo) tr_f(p, (u64)(a), (n)); } while (0)
#else
#define TR(a, n) do {} while (0)
#endif
#define LDM(T, a) ({ u64 q_ = (u64)(a); TR(q_, sizeof(T)); LD(T, q_); })
static inline void ldv(cpu *p, int r, int s, u64 a) { V v = {.d = {0, 0}}; TR(a, 1 << s); memcpy(&v, (void *)a, 1 << s); p->v[r] = v; } static inline void stv(cpu *p, int r, int s, u64 a) { memcpy((void *)a, &p->v[r], 1 << s); }
static int ldst(cpu *p, u32 w) { int rt = w & 31, rn = B(9, 5), rs = B(20, 16);
  if ((w & 0x3f000000) == 0x08000000) { int s = B(31, 30), rt2 = B(14, 10); u64 a = p->x[rn]; int L = b1(22), o2 = b1(23), o1 = b1(21), o0 = b1(15);
    if (o1 && o2) { if (rt2 != 31) FAIL("casp"); u64 e = X(rs), c = s == 3 ? LDM(u64, a) : s == 2 ? LDM(u32, a) : s == 1 ? LDM(u16, a) : LDM(u8, a); u64 m = s == 3 ? ~0ull : (1ull << (8 << s)) - 1; if (c == (e & m)) { u64 v = X(rt); if (s == 3) ST(u64, a, v); else if (s == 2) ST(u32, a, v); else if (s == 1) ST(u16, a, v); else ST(u8, a, v); } if (s == 3) SX(rs, c); else SW(rs, c); return 0; }
    if (o1) { if (L) { if (s == 3) { u64 t = LDM(u64, a), v = LDM(u64, a + 8); SX(rt, t); SX(rt2, v); } else { u32 t = LDM(u32, a), v = LDM(u32, a + 4); SX(rt, t); SX(rt2, v); } } else { if (s == 3) { ST(u64, a, X(rt)); ST(u64, a + 8, X(rt2)); } else { ST(u32, a, W(rt)); ST(u32, a + 4, W(rt2)); } SW(rs, 0); } return 0; } (void)o0;
    if (L) { switch (s) { case 0: SX(rt, LDM(u8, a)); break; case 1: SX(rt, LDM(u16, a)); break; case 2: SX(rt, LDM(u32, a)); break; default: SX(rt, LDM(u64, a)); } } else { u64 v = X(rt); switch (s) { case 0: ST(u8, a, v); break; case 1: ST(u16, a, v); break; case 2: ST(u32, a, v); break; default: ST(u64, a, v); } if (!o2) SW(rs, 0); } return 0; }
  if ((w & 0x3b000000) == 0x18000000) { u64 a = p->pc + sx((u64)B(23, 5) << 2, 21); int o = B(31, 30); if (b1(26)) { ldv(p, rt, 2 + o, a); return 0; } if (o == 0) SX(rt, LDM(u32, a)); else if (o == 1) SX(rt, LDM(u64, a)); else if (o == 2) SX(rt, (i64)LDM(i32, a)); return 0; }
  if ((w & 0x3a000000) == 0x28000000) { int o = B(31, 30), v = b1(26), L = b1(22), rt2 = B(14, 10), m = B(24, 23); int s = v ? 2 + o : (o & 2 ? 3 : 2); i64 im = sx(B(21, 15), 7) << s; u64 b = p->x[rn], a = m == 1 ? b : b + im;
    if (v) { if (L) { V x = {.d = {0, 0}}, y = x; TR(a, 2 << s); memcpy(&x, (void *)a, 1 << s); memcpy(&y, (void *)(a + (1 << s)), 1 << s); p->v[rt] = x; p->v[rt2] = y; } else { stv(p, rt, s, a); stv(p, rt2, s, a + (1 << s)); } }
    else if (L) { u64 x, y; if (o == 2) { x = LDM(u64, a); y = LDM(u64, a + 8); } else if (o == 1) { x = (i64)LDM(i32, a); y = (i64)LDM(i32, a + 4); } else { x = LDM(u32, a); y = LDM(u32, a + 4); } SX(rt, x); SX(rt2, y); }
    else { if (o == 2) { ST(u64, a, X(rt)); ST(u64, a + 8, X(rt2)); } else { ST(u32, a, W(rt)); ST(u32, a + 4, W(rt2)); } } if (m & 1) p->x[rn] = b + im; return 0; }
  if ((w & 0x3a000000) == 0x38000000) { int s = B(31, 30), v = b1(26), o = B(23, 22); u64 a, wb = 0; int wr = 0; if (v && (o & 2)) s = 4;
    if (b1(24)) a = p->x[rn] + ((u64)B(21, 10) << s); else if (b1(21)) { if (B(11, 10) == 2) a = p->x[rn] + extr(X(rs), B(15, 13), b1(12) ? s : 0); else if (B(11, 10) == 0 && !v) { u64 ad = p->x[rn], old, v_ = X(rs); int oc = B(14, 12), n = 8 << s; u64 m = s == 3 ? ~0ull : (1ull << n) - 1; old = s == 3 ? LDM(u64, ad) : s == 2 ? LDM(u32, ad) : s == 1 ? LDM(u16, ad) : LDM(u8, ad); if (b1(15)) { if (oc == 4) { SX(rt, old); return 0; } if (oc) FAIL("lse"); v_ &= m; }
          else { v_ &= m; switch (oc) { case 0: v_ = old + v_; break; case 1: v_ = old & ~v_; break; case 2: v_ = old ^ v_; break; case 3: v_ = old | v_; break; case 4: v_ = sx(old, n) > sx(v_, n) ? old : v_; break; case 5: v_ = sx(old, n) < sx(v_, n) ? old : v_; break; case 6: v_ = old > v_ ? old : v_; break; default: v_ = old < v_ ? old : v_; } } if (s == 3) ST(u64, ad, v_); else if (s == 2) ST(u32, ad, v_); else if (s == 1) ST(u16, ad, v_); else ST(u8, ad, v_); SX(rt, old); return 0; } else FAIL("ldst"); }
    else { i64 im = sx(B(20, 12), 9); int k = B(11, 10); a = p->x[rn]; if (k == 1) { wb = a + im; wr = 1; } else if (k == 3) { a += im; wb = a; wr = 1; } else a += im; }
    if (v) { if (o & 1) ldv(p, rt, s, a); else stv(p, rt, s, a); if (wr) p->x[rn] = wb; return 0; }
    if (o == 0) { u64 x = X(rt); switch (s) { case 0: ST(u8, a, x); break; case 1: ST(u16, a, x); break; case 2: ST(u32, a, x); break; default: ST(u64, a, x); } if (wr) p->x[rn] = wb; }
    else { u64 x; if (o == 1) { switch (s) { case 0: x = LDM(u8, a); break; case 1: x = LDM(u16, a); break; case 2: x = LDM(u32, a); break; default: x = LDM(u64, a); } } else { if (s == 3) return 0; switch (s) { case 0: x = (i64)LDM(i8, a); break; case 1: x = (i64)LDM(i16, a); break; default: x = (i64)LDM(i32, a); } if (o == 3) x = (u32)x; } if (wr) p->x[rn] = wb; SX(rt, x); } return 0; }
  if ((w & 0xbf200000) == 0x0c000000 || (w & 0xbf000000) == 0x0d000000) { int q = b1(30), L = b1(22); u64 a = p->x[rn], a0 = a; int sg = b1(24);
    if (!sg) { int o = B(15, 12), sz = B(11, 10), rp, se; switch (o) { case 0: rp = 1; se = 4; break; case 2: rp = 4; se = 1; break; case 4: rp = 1; se = 3; break; case 6: rp = 3; se = 1; break; case 7: rp = 1; se = 1; break; case 8: rp = 1; se = 2; break; case 10: rp = 2; se = 1; break; default: FAIL("ldn"); }
      int n = (q ? 16 : 8) >> sz, nr = rp * se; if (L) EACH(nr) p->v[(rt + i) & 31] = (V){.d = {0, 0}}; for (int r = 0; r < rp; r++) for (int e = 0; e < n; e++) for (int k = 0; k < se; k++) { V *x = &p->v[(rt + r + k) & 31]; if (L) memcpy(&x->b[e << sz], (void *)a, 1 << sz); else memcpy((void *)a, &x->b[e << sz], 1 << sz); a += 1 << sz; } }
    else { int o = B(15, 13), S = b1(12), sz = B(11, 10), se = ((o & 1) << 1 | b1(21)) + 1, sc = o >> 1, ix, rep = 0; switch (sc) { case 3: rep = 1; sc = sz; ix = 0; break; case 0: ix = q << 3 | S << 2 | sz; break; case 1: ix = q << 2 | S << 1 | sz >> 1; break; default: if (sz & 1) { sc = 3; ix = q; } else ix = q << 1 | S; }
      EACH(se) { V *x = &p->v[(rt + i) & 31]; if (rep) { V r = {.d = {0, 0}}; for (int e = 0; e < (q ? 16 : 8) >> sc; e++) memcpy(&r.b[e << sc], (void *)a, 1 << sc); *x = r; } else if (L) memcpy(&x->b[ix << sc], (void *)a, 1 << sc); else memcpy((void *)a, &x->b[ix << sc], 1 << sc); a += 1 << sc; } }
    if (b1(23)) p->x[rn] = rs == 31 ? a : a0 + X(rs); return 0; }
  FAIL("load/store"); }
#include "simd.inc"

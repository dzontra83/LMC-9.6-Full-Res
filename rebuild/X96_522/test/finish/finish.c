/* GCam's whole finish (ProcessRaw, from the merged RAW to the picture) as a program on this computer: GCam's own library, run by the ARM64 interpreter in a64.c. Own code but for the library, which comes out of the APK.
 *   GCAM=libgcastartup.so ./finish in.u16 W H out.rgb 8 [0xOFFSET value ..]        in.u16: three planes, linear, black 1024, white 16368 (what the merge gives); 0xOFFSET value: a number in ProcessRaw's settings
 * Settings (constructor 0x4dfed04): 0x10 channel gains, 0x270 white, 0x34c zoom, 0x390 colour matrix row by row, 0x3b8 lens shading, 0x44c log_scene_brightness, 0x4f4 HDR ratio, 0x530 bento ratio; all of them stand in the photo's report.
 * Environment: NOISE=read r,g,b,shot r,g,b as in the report; LOG=1 the lines that GCam writes into a photo's report; HALF=16368 the half float finish (GR3, HDR+ Enhanced) instead of the one with integers (GR1, SR); SHADE=0.9 lens shading; WORDS=address=word,.. other code
 *   built with -DOURS: ARM=libx96light521.so our library with it, OFF=1 loaded but switched off
 *   built with -DPEEK: PEEK=address,.. shows the pictures that a function gets and gives, DUMP=folder writes them;  with -DPROF: the tree of calls with their cost */
#define _GNU_SOURCE
#include <malloc.h>
#include <elf.h>
#include <strings.h>
#include "gc.h"
#include "sys.h"
#ifdef PROF
#include "prof.h"
#endif
extern u64 tr_lo, tr_hi; extern void (*tr_f)(cpu *, u64, int); static struct { u32 pc; u32 off; int n; } T[4096]; static int nT; static u64 tb;
static void tr(cpu *p, u64 a, int n) { u32 pc = (u32)(p->pc - BASE), off = (u32)(a - tb); for (int i = 0; i < nT; i++) if (T[i].pc == pc && T[i].off == off) return; if (nT < 4096) { T[nT].pc = pc; T[nT].off = off; T[nT++].n = n; } }
static void ctors(void) { u64 *ia = (u64 *)(BASE + 0x6132f08); quiet = 1; for (int i = 0; i < 547; i++) { if (!ia[i] || ia[i] == ~0ull) continue; P.x[31] = (u64)stk + (16 << 20) - 4096; a64_run(&P, ia[i]); } quiet = 0; }
typedef struct { buf b; dim d[4]; void *al, *rc; } hb;                     // Halide::Runtime::Buffer<T, 4>
static hb *mkhb(void *h, int code, int bits, int n, int a, int b, int c) { hb *r = aligned_alloc(64, 192); memset(r, 0, 192); r->b.host = h; r->b.code = code; r->b.bits = bits; r->b.lanes = 1; r->b.dims = n; r->b.d = r->d; int e[3] = {a, b, c}, s = 1; for (int i = 0; i < n; i++) { r->d[i] = (dim){0, e[i], s, 0}; s *= e[i]; } r->b.flags = 1; return r; }
static void boot(void) { sys_init(); sys_more(); sys_more2(); sys_more3(); sys_more4(); sys_more5(); sys_more6(); extern void (*bt_more)(void); bt_more = whereami; gc_init(); ctors(); sys_more7(); }
static hb *mkrgb(void *h, int code, int bits, int W_, int H_) { hb *r = mkhb(h, code, bits, 3, W_, H_, 3); r->d[0].stride = 3; r->d[1].stride = 3 * W_; r->d[2].stride = 1; return r; }
static void tron(void *par) { tb = (u64)par; tr_lo = tb; tr_hi = tb + 0x900; tr_f = tr; }
#ifdef PEEK
extern u64 a64_skip; static int ok_buf(u64 a) { if (a < 0x10000 || (a & 7) || a >> 47) return 0; int fd[2]; static int pfd = -1; if (pfd < 0) { extern int memfd_create(const char *, unsigned); pfd = memfd_create("p", 0); } if (pwrite(pfd, (void *)a, 56, 0) != 56) return 0; buf *b = (buf *)a; if (b->dims < 1 || b->dims > 4 || (b->bits != 8 && b->bits != 16 && b->bits != 32) || b->code > 2 || b->lanes != 1 || !b->host) return 0; if (pwrite(pfd, b->d, 16 * b->dims, 0) != 16 * b->dims) return 0; for (int i = 0; i < b->dims; i++) if (b->d[i].extent < 0 || b->d[i].extent > 100000) return 0; return 1; }
static double at(buf *b, int x, int y, int c) { int i[4] = {x, y, c, 0}; i64 o = 0; if (b->dims == 1) i[0] = x; for (int k = 0; k < b->dims; k++) { int e = b->d[k].extent, v = i[k]; if (v >= e) v = e - 1; o += (i64)v * b->d[k].stride; } u8 *h = (u8 *)b->host + o * (b->bits / 8); switch (b->code << 8 | b->bits) { case 0x008: return *(i8 *)h; case 0x010: return *(i16 *)h; case 0x020: return *(i32 *)h; case 0x108: return *h; case 0x110: return *(u16 *)h; case 0x120: return *(u32 *)h; case 0x210: return *(_Float16 *)h; case 0x220: return *(float *)h; } return -1; }
static void show(const char *n, u64 a) { if (!ok_buf(a)) return; buf *b = (buf *)a; printf("  %s %llx: %s%d", n, (unsigned long long)a, b->code == 0 ? "i" : b->code == 1 ? "u" : "f", b->bits); for (int i = 0; i < b->dims; i++) printf(" [%d+%d s%d]", b->d[i].min, b->d[i].extent, b->d[i].stride); if (b->dims >= 2) { int W_ = b->d[0].extent, H_ = b->d[1].extent, C = b->dims > 2 ? b->d[2].extent : 1; if (W_ > 8 && H_ > 8) for (int k = 0; k < (C > 9 ? 9 : C); k++) { printf("\n      c%d:", k); for (int i = 0; i <= 10; i++) printf(" %.5g", at(b, W_ / 2 + i * W_ * 28 / 1024, H_ * 42 / 100, k)); } else { printf(":"); for (int k = 0; k < (C > 4 ? 4 : C); k++) for (int y = 0; y < (H_ > 4 ? 4 : H_); y++) for (int x = 0; x < (W_ > 9 ? 9 : W_); x++) printf(" %.5g", at(b, x, y, k)); } } else { printf(":"); for (int x = 0; x < (b->d[0].extent > 12 ? 12 : b->d[0].extent); x++) printf(" %.5g", at(b, x * (b->d[0].extent > 12 ? b->d[0].extent / 12 : 1), 0, 0)); } printf("\n"); }
static void dump(const char *n, u64 a) { if (!ok_buf(a)) return; buf *b = (buf *)a; char s[200]; int e[4] = {1, 1, 1, 1}; for (int i = 0; i < b->dims; i++) e[i] = b->d[i].extent; sprintf(s, "%s/%s_%s%d_%dx%dx%dx%d.raw", getenv("DUMP"), n, b->code == 0 ? "i" : b->code == 1 ? "u" : "f", b->bits, e[3], e[2], e[1], e[0]); FILE *o = fopen(s, "wb"); for (int t = 0; t < e[3]; t++) for (int k = 0; k < e[2]; k++) for (int y = 0; y < e[1]; y++) for (int x = 0; x < e[0]; x++) { i64 q = 0; int ix[4] = {x, y, k, t}; for (int i = 0; i < b->dims; i++) q += (i64)ix[i] * b->d[i].stride; fwrite((u8 *)b->host + q * (b->bits / 8), b->bits / 8, 1, o); } fclose(o); }
static void h_dump(cpu *p) { static int no; int k = no++; u64 a = p->pc, x[8], sp = p->x[31], st[24]; char n[64]; float fs[8]; memcpy(x, p->x, 64); memcpy(st, (void *)sp, sizeof st); char *t = getenv("SARG"); if (t) { t = strdup(t); for (char *q = strtok(t, ","); q; q = strtok(0, ",")) p->v[q[0] - '0'].fs[0] = atof(q + 2); } for (int i = 0; i < 8; i++) fs[i] = p->v[i].fs[0]; fprintf(stderr, "dump %d: %llx s", k, (unsigned long long)(a - BASE)); for (int i = 0; i < 8; i++) fprintf(stderr, " %.9g", fs[i]); fprintf(stderr, "\n"); for (int i = 0; i < 8; i++) { sprintf(n, "%d_in_x%d", k, i); dump(n, x[i]); } for (int i = 0; i < 24; i++) { sprintf(n, "%d_in_s%02x", k, i * 8); dump(n, st[i]); } a64_skip = a; a64_call(p, a); for (int i = 0; i < 8; i++) { sprintf(n, "%d_out_x%d", k, i); dump(n, x[i]); } for (int i = 0; i < 24; i++) { sprintf(n, "%d_out_s%02x", k, i * 8); dump(n, st[i]); } }
static void h_peek(cpu *p) { u64 a = p->pc, x[8], sp = p->x[31], st[24]; memcpy(x, p->x, 64); memcpy(st, (void *)sp, sizeof st); printf("== %llx from %llx  s0-7 %g %g %g %g %g %g %g %g  x4-7 %llx %llx %llx %llx\n", (unsigned long long)(a - BASE), (unsigned long long)(p->x[30] - BASE), p->v[0].fs[0], p->v[1].fs[0], p->v[2].fs[0], p->v[3].fs[0], p->v[4].fs[0], p->v[5].fs[0], p->v[6].fs[0], p->v[7].fs[0], (unsigned long long)x[4], (unsigned long long)x[5], (unsigned long long)x[6], (unsigned long long)x[7]); char n[16];
  printf(" stack:"); for (int i = 0; i < 16; i++) printf(" %llx", (unsigned long long)st[i]); printf("\n"); for (int i = 0; i < 8; i++) { sprintf(n, "x%d", i); show(n, x[i]); } for (int i = 0; i < 24; i++) { sprintf(n, "sp%x", i * 8); show(n, st[i]); } a64_skip = a; a64_call(p, a); printf(" -- after (gave %d)\n", (int)p->x[0]); for (int i = 0; i < 8; i++) { sprintf(n, "x%d", i); show(n, x[i]); } for (int i = 0; i < 24; i++) { sprintf(n, "sp%x", i * 8); show(n, st[i]); } fflush(stdout); }
#endif
#ifdef PEEK
static void h_test(cpu *p) { u64 a = p->pc; buf *b = (buf *)p->x[1]; i16 *q = (i16 *)b->host; int sx = b->d[0].stride, sy = b->d[1].stride, sc = b->d[2].stride; static const float C[8][3] = {{1, 1, 1}, {1, .8f, .5f}, {1, .65f, .15f}, {.5f, .8f, 1}, {1, .5f, .5f}, {.5f, 1, .5f}, {1, 0, 0}, {0, 0, 1}}; for (int k = 0; k < 8; k++) for (int x = 0; x < 256 && x < b->d[0].extent; x++) for (int c = 0; c < 3; c++) q[x * sx + k * sy + c * sc] = (i16)(4095 * C[k][c] * x / 255.f); a64_skip = a; a64_call(p, a); for (int k = 0; k < 8; k++) { printf("%g %g %g:", C[k][0], C[k][1], C[k][2]); for (int x = 0; x < 256; x += 17) printf("  %.3f %.3f %.3f", q[x * sx + k * sy] / 4095., q[x * sx + k * sy + sc] / 4095., q[x * sx + k * sy + 2 * sc] / 4095.); printf("\n"); } }
#endif
extern u64 a64_skip; static void h_text(cpu *p) { u64 a = p->pc, o = p->x[8]; a64_skip = a; a64_call(p, a); u8 *t = (u8 *)o; int far = t[0] & 1; fprintf(stderr, "log: %.*s\n", far ? (int)*(u64 *)(t + 8) : t[0] >> 1, far ? *(char **)(t + 16) : (char *)t + 1); }      /* GCam's text formatter: every line it makes for the photo's report */
#ifdef OURS
#define BASE2 0x510000000000ull
u8 *elf_load(const char *, u64); extern void (*a64_sys)(cpu *); static u64 sym2(const char *n) { u8 *b = (u8 *)BASE2; Elf64_Ehdr *e = (void *)b; Elf64_Phdr *ph = (void *)(b + e->e_phoff); Elf64_Dyn *d = 0; for (int i = 0; i < e->e_phnum; i++) if (ph[i].p_type == PT_DYNAMIC) d = (void *)(b + ph[i].p_vaddr); u64 st = 0, sr = 0, ha = 0; for (; d && d->d_tag; d++) { if (d->d_tag == DT_SYMTAB) st = d->d_un.d_val; if (d->d_tag == DT_STRTAB) sr = d->d_un.d_val; if (d->d_tag == DT_HASH) ha = d->d_un.d_val; } u32 k = ((u32 *)(b + ha))[1]; for (u32 i = 0; i < k; i++) { Elf64_Sym *y = (Elf64_Sym *)(b + st) + i; if (!strcmp((char *)b + sr + y->st_name, n)) return y->st_value; } return 0; }
static i64 mapped; static void sysc(cpu *p) { switch (p->x[8]) { case 222: { void *q = mmap(0, p->x[1], (int)p->x[2], MAP_PRIVATE | MAP_ANONYMOUS, -1, 0); mapped += p->x[1]; p->x[0] = q == MAP_FAILED ? (u64)-12 : (u64)q; } break; case 215: mapped -= p->x[1]; p->x[0] = munmap((void *)p->x[0], p->x[1]) ? (u64)-22 : 0; break; case 226: p->x[0] = mprotect((void *)p->x[0], p->x[1], PROT_READ | PROT_WRITE) ? (u64)-22 : 0; break; default: fprintf(stderr, "system call %d\n", (int)p->x[8]); p->x[0] = (u64)-38; } }
static u64 S_on, S_said; static int arm_call(u64 f, u64 *x, int n) { u64 sp = (u64)stk + (16 << 20) - 4096; for (int i = 0; i < n; i++) P.x[i] = x[i]; P.x[31] = sp; int e = a64_run(&P, BASE2 + f); if (e) { fprintf(stderr, "our library stopped: %s at %llx\n", a64_why, (unsigned long long)(a64_where - BASE2)); exit(5); } return (int)P.x[0]; }
static void arm_load(void) { a64_sys = sysc; if (!elf_load(getenv("ARM"), BASE2)) { fprintf(stderr, "ARM: no library of ours\n"); exit(5); } S_on = sym2("Java_X96Light521_on"); S_said = sym2("Java_X96Light521_said"); u64 x[4] = {0, 0, BASE, getenv("OFF") ? 0 : getenv("YES") ? atoi(getenv("YES")) : 1}; int r = arm_call(S_on, x, 4); fprintf(stderr, "521: on() gave %d\n", r); x[2] = BASE; x[3] = getenv("OFF") ? 0 : getenv("YES") ? atoi(getenv("YES")) : 1; r = arm_call(S_on, x, 4); fprintf(stderr, "521: again %d\n", r); }
static void arm_said(void) { fprintf(stderr, "521: said"); for (int i = 0; i < 16; i++) { u64 x[3] = {0, 0, (u64)i}; fprintf(stderr, " %d", arm_call(S_said, x, 3)); } fprintf(stderr, ", memory left mapped %lld\n", (long long)mapped); }
#endif
#ifndef LIBONLY
int main(int c, char **v) { int W_ = atoi(v[2]), H_ = atoi(v[3]), bits = atoi(v[5]); boot(); static u8 par[0x1000] __attribute__((aligned(64))), misc[4096], ctx[4096]; u64 x0[1] = {(u64)par}; gc_call(0x4dfed04, x0, 1, 0, 0, 0, 0); float *f = (float *)par; int *iv = (int *)par;
  size_t n = (size_t)W_ * H_ * 3; u16 *in = aligned_alloc(64, n * 2 + 64); u8 *out = aligned_alloc(64, n * 2 + 64); memset(out, 0, n * 2); FILE *q_ = fopen(v[1], "rb"); if (!q_ || fread(in, 2, n, q_) != n) { fprintf(stderr, "input\n"); return 2; } fclose(q_); hb *hi = mkhb(in, 1, 16, 3, W_, H_, 3), *ho = mkrgb(out, 1, bits, W_, H_);
  float bl[4] = {1024, 1024, 1024, -1}, cg[4] = {1.40714f, .909091f, 2.36328f, 1}, m[9] = {1.54324329, -.465317041, -.0430248976, -.172452986, 1.16515577, .00491316617, .0956881344, -1.08468902, 1.96460903}; memcpy(par, bl, 16); memcpy(par + 0x10, cg, 16); for (int i = 0; i < 9; i++) f[0x390 / 4 + i] = m[i];
  static float gm[17 * 13 * 3]; for (int i = 0; i < 17 * 13 * 3; i++) { float x_ = (i / 3 % 17 - 8) / 8.f, y_ = (i / 51 - 6) / 6.f; gm[i] = 1 + (getenv("SHADE") ? atof(getenv("SHADE")) : 0) * (x_ * x_ * .64f + y_ * y_ * .36f); } u64 *q = (u64 *)par; q[0x3b8 / 8] = (u64)gm; q[0x3c8 / 8] = 17; q[0x3d0 / 8] = 3; q[0x3e0 / 8] = 13; q[0x3e8 / 8] = 51; q[0x3f8 / 8] = 3; q[0x400 / 8] = 1; iv[0x4f8 / 4] = 0; iv[0x270 / 4] = 16368; iv[0x274 / 4] = 9; f[0x4f4 / 4] = 9.88f; f[0x44c / 4] = -.017f;
  for (int i = 6; i + 1 < c; i += 2) { int o = strtol(v[i], 0, 16); if (strchr(v[i + 1], 'i')) iv[o / 4] = atoi(v[i + 1]); else f[o / 4] = atof(v[i + 1]); }
#ifdef PEEK
  if (getenv("PEEK")) { char *t = strdup(getenv("PEEK")); for (char *q2 = strtok(t, ","); q2; q2 = strtok(0, ",")) a64_hook(BASE + strtoull(q2, 0, 16), getenv("TEST") ? h_test : getenv("DUMP") ? h_dump : h_peek); }
#endif
  { u64 *z = (u64 *)(par + 0x20); if (getenv("SHOW")) fprintf(stderr, "noise lists: %d and %d values\n", (int)((z[1] - z[0]) / 4), (int)((z[4] - z[3]) / 4)); }
  if (getenv("NOISE")) { static float nr[4], ns[4]; float w = iv[0x270 / 4] - (getenv("HALF") ? 0 : f[0]); sscanf(getenv("NOISE"), "%f,%f,%f,%f,%f,%f", nr, nr + 1, nr + 2, ns, ns + 1, ns + 2); for (int i = 0; i < 3; i++) { nr[i] *= w * w; ns[i] *= w; } u64 *z = (u64 *)(par + 0x20); z[0] = (u64)nr; z[1] = z[2] = (u64)(nr + 4); z[3] = (u64)ns; z[4] = z[5] = (u64)(ns + 4); }      /* read and shot noise as in the report: in the RAW's own units */
  if (getenv("LOG")) a64_hook(BASE + 0x5f5c5c0, h_text);
  if (getenv("WORDS")) { char *t = strdup(getenv("WORDS")); for (char *q2 = strtok(t, ","); q2; q2 = strtok(0, ",")) { u64 a_; unsigned v_; sscanf(q2, "%llx=%x", (unsigned long long *)&a_, &v_); mprotect((void *)((BASE + a_) & ~0xfffull), 8192, 3); *(u32 *)(BASE + a_) = v_; } }
  
#ifdef OURS
  arm_load();
#endif
  static int on = 1; { float *z = (float *)(misc + 1024); for (int i = 0; i < 6; i++) z[i] = -1; if (getenv("SCALES")) sscanf(getenv("SCALES"), "%f,%f,%f,%f,%f,%f", z, z + 1, z + 2, z + 3, z + 4, z + 5); }      /* highlight scale and two haze points of the tone mapped (ltm1) and of the linear picture (ltm0): less than 0: GCam's haze step measures them; or those of a photo's own report */
  u64 x[8] = {(u64)ctx, (u64)hi, (u64)par, (u64)ho, (u64)&on, 0, (u64)misc, (u64)misc + 1024}, st[6] = {0}; 
#ifdef PROF
  prof_on();
#endif
  int half = !!getenv("HALF"); if (half) { _Float16 *hf = (_Float16 *)in; float k_ = atof(getenv("HALF")); for (size_t i = 0; i < n; i++) hf[i] = (in[i] - 1024) / 15344.f * k_; hi->b.code = 2; float b0[4] = {0, 0, 0, -1}; memcpy(par, b0, 16); if (getenv("HWHITE")) iv[0x270 / 4] = atoi(getenv("HWHITE")); }
  int r = gc_call(half ? 0x467530c : 0x4667b08, x, 8, 0, 0, st, 6);
#ifdef PROF
  prof_print(stdout, getenv("PMIN") ? atof(getenv("PMIN")) : .5);
#endif
#ifdef OURS
  arm_said();
#endif
  if (r != 1) { fprintf(stderr, "r %d\n", r); return 1; } q_ = fopen(v[4], "wb"); fwrite(out, bits / 8, n, q_); fclose(q_); return 0; }
#endif

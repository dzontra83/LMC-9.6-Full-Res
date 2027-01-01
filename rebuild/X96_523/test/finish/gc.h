// GCam's own steps, run by the interpreter
#include "a64.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <sys/mman.h>
#define BASE 0x500000000000ull
typedef struct { i32 min, extent, stride; u32 flags; } dim; typedef struct { u64 dev, iface; void *host; u64 flags; u8 code, bits; u16 lanes; i32 dims; dim *d; void *pad; } buf;
static cpu P; static u8 *stk; static int quiet;
static void h_par(cpu *p) { u64 ctx = p->x[0], fn = p->x[1], cl = p->x[4]; int mn = (int)p->x[2], n = (int)p->x[3]; for (int i = mn; i < mn + n; i++) { p->x[0] = ctx; p->x[1] = (u32)i; p->x[2] = cl; u64 r = a64_call(p, fn); if (a64_why) return; if ((u32)r) { fprintf(stderr, "par job %d gave %d\n", i, (int)r); p->x[0] = r; return; } } p->x[0] = 0; }
static void h_zero(cpu *p) { p->x[0] = 0; } static void h_tls(cpu *p) { p->x[0] = ((u64 *)p->x[0])[1] + 4096; }
static void h_malloc(cpu *p) { p->x[0] = (u64)aligned_alloc(64, (p->x[0] + 127) & ~63ull); } static void h_hmalloc(cpu *p) { p->x[0] = (u64)aligned_alloc(64, (p->x[1] + 255) & ~63ull); } static void h_free(cpu *p) { free((void *)p->x[0]); } static void h_hfree(cpu *p) { free((void *)p->x[1]); }
static void h_memcpy(cpu *p) { memcpy((void *)p->x[0], (void *)p->x[1], p->x[2]); } static void h_memmove(cpu *p) { memmove((void *)p->x[0], (void *)p->x[1], p->x[2]); } static void h_memset(cpu *p) { memset((void *)p->x[0], (int)p->x[1], p->x[2]); } static void h_strlen(cpu *p) { p->x[0] = strlen((char *)p->x[0]); }
static void h_powf(cpu *p) { p->v[0].fs[0] = powf(p->v[0].fs[0], p->v[1].fs[0]); } static void h_expf(cpu *p) { p->v[0].fs[0] = expf(p->v[0].fs[0]); } static void h_logf(cpu *p) { p->v[0].fs[0] = logf(p->v[0].fs[0]); }
static void h_pow(cpu *p) { p->v[0].fd[0] = pow(p->v[0].fd[0], p->v[1].fd[0]); } static void h_exp(cpu *p) { p->v[0].fd[0] = exp(p->v[0].fd[0]); } static void h_log(cpu *p) { p->v[0].fd[0] = log(p->v[0].fd[0]); } static void h_log2f(cpu *p) { p->v[0].fs[0] = log2f(p->v[0].fs[0]); } static void h_exp2f(cpu *p) { p->v[0].fs[0] = exp2f(p->v[0].fs[0]); }
static void gc_init(void) { mmap((void *)0x100000000ull, 1 << 20, 3, 0x32 | 0x10, -1, 0); elf_import("tlsdesc", h_tls); elf_import("malloc", h_malloc); elf_import("free", h_free); elf_import("memcpy", h_memcpy); elf_import("memmove", h_memmove); elf_import("memset", h_memset); elf_import("strlen", h_strlen); elf_import("powf", h_powf); elf_import("expf", h_expf); elf_import("logf", h_logf); elf_import("pow", h_pow); elf_import("exp", h_exp); elf_import("log", h_log); elf_import("log2f", h_log2f); elf_import("exp2f", h_exp2f);
  if (!elf_load(getenv("GCAM") ? getenv("GCAM") : "libgcastartup.so", BASE)) { fprintf(stderr, "no library\n"); exit(1); } stk = aligned_alloc(4096, 16 << 20); static u8 tls[1 << 20]; P.tls = (u64)tls + 65536; memcpy(tls + 65536 + 4096, (void *)(BASE + 0x5fbc000), 0x78); a64_hook(BASE + 0x5a7fef0, h_par); a64_hook(BASE + 0x5ef54bc, h_zero); }
static buf mk(void *h, int code, int bits, int n, int a, int b, int c, int d) { buf r = {0}; r.host = h; r.code = code; r.bits = bits; r.lanes = 1; r.dims = n; r.d = calloc(4, sizeof(dim)); int e[4] = {a, b, c, d}, s = 1; for (int i = 0; i < n; i++) { r.d[i] = (dim){0, e[i], s, 0}; s *= e[i]; } return r; }
static int gc_call(u64 at, u64 *xa, int nx, float *sa, int ns, u64 *st, int nst) { memset(P.v, 0, sizeof P.v); for (int i = 0; i < nx && i < 8; i++) P.x[i] = xa[i]; for (int i = 0; i < ns; i++) { P.v[i].d[0] = P.v[i].d[1] = 0; P.v[i].fs[0] = sa[i]; } u64 sp = (u64)stk + (16 << 20) - 4096; for (int i = 0; i < nst; i++) ((u64 *)sp)[i] = st[i]; P.x[31] = sp; u64 s0 = P.steps; int e = a64_run(&P, BASE + at); if (e) fprintf(stderr, "stopped: %s at %llx (%08x), called from %llx\n", a64_why, (unsigned long long)(a64_where - BASE), 0u, (unsigned long long)(P.x[30] - BASE)); else if (!quiet) fprintf(stderr, "%llx: gave %d, %.1f M instructions\n", (unsigned long long)at, (int)P.x[0], (P.steps - s0) / 1e6); return e ? -999 : (int)P.x[0]; }

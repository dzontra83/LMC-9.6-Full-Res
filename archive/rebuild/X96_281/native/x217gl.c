/* X96_217 (Xenius GR1): quad geometry for GCam's Sabre (merge 1) GL merge. Original code; idea credit MSL.
 *
 * GCam's Sabre already has a quad-Bayer path (#define QUAD_BAYER): its extraction shader packs every 2x2 output cell
 * from four neighbouring quads, so virtual pixel v of the merge sits at physical v - {0,2,1,1}[v & 3] (checked by
 * running GCam's own extraction GLSL on Mesa). The guide (structure tensor) and merge (3x3 RBF) shaders then treat
 * that grid as a regular Bayer: wrong positions, wrong edge directions.
 *
 * This file hooks GCam's glShaderSource / glCompileShader imports (libgcastartup.so GOT, BIND_NOW -> RELRO, so
 * mprotect around the write). A shader source that defines QUAD_BAYER (and not SABRE_RGB) and holds Sabre's merge or
 * guide function gets that function renamed and our quad-aware version (x217_merge.glsl / x217_guide.glsl, in
 * x217_glsl.h) inserted before main(); it falls back to the native function at borders. Bayer programs (ER, SR, other
 * lenses) never define QUAD_BAYER and pass unchanged. If a rewritten shader fails to compile, the original source is
 * put back and compiled again (counted, info log kept for the Java log).
 * Optional (marker): force '#define QUAD_BAYER' into Sabre programs that GCam built without it (GR1 only).
 * Freestanding: svc openat / read / close / mmap / munmap / mprotect, no libc. */
typedef unsigned long long u64x;
typedef unsigned int GLuint; typedef int GLint; typedef int GLsizei; typedef unsigned int GLenum; typedef char GLchar;
typedef void (*PFN_SS)(GLuint, GLsizei, const GLchar *const *, const GLint *);
typedef void (*PFN_CS)(GLuint);
typedef void (*PFN_GSIV)(GLuint, GLenum, GLint *);
typedef void (*PFN_GSIL)(GLuint, GLsizei, GLsizei *, GLchar *);

#include "x217_glsl.h"

int x217_st[32];          /* 0 install rc, 1 glShaderSource calls, 2 QUAD_BAYER sources, 3 merge rewritten,
                             4 guide rewritten, 5 compile failures put back, 6 forced QUAD_BAYER, 7 enabled,
                             8 Sabre merge sources seen, 9 Sabre guide sources seen, 10 compiled OK after rewrite,
                             11 table full (not rewritten), 12 force flag; 16-23 X96_235; 26-31 X96_239; 24 X96_236 merge main()
                             edits of the last merge program (1 rejection, 2 flow, 4 covariance, 8 frame weight), 25 236 flags */
char x217_log[400];
static PFN_SS x217_ss; static PFN_CS x217_cs; static PFN_GSIV x217_giv; static PFN_GSIL x217_gil;

#ifdef X96_HOSTTEST
#include <stdlib.h>
static void *x217_alloc(u64x n) { return calloc(1, n); }
static void x217_free(void *p, u64x n) { (void)n; free(p); }
#else
static long x217_sc(long nr, long a0, long a1, long a2, long a3, long a4, long a5) {
    register long x8 __asm__("x8") = nr, x0 __asm__("x0") = a0, x1 __asm__("x1") = a1, x2 __asm__("x2") = a2;
    register long x3 __asm__("x3") = a3, x4 __asm__("x4") = a4, x5 __asm__("x5") = a5;
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc");
    return x0;
}
static void *x217_alloc(u64x n) { long r = x217_sc(222, 0, (long)n, 3, 0x22, -1, 0); return (r < 0 && r > -4096) ? 0 : (void *)r; }
static void x217_free(void *p, u64x n) { x217_sc(215, (long)p, (long)n, 0, 0, 0, 0); }
#endif

static u64x x217_len(const char *s) { u64x n = 0; while (s[n]) n++; return n; }
static long x217_find(const char *s, u64x n, const char *pat) {
    u64x m = x217_len(pat);
    if (!m || m > n) return -1;
    for (u64x i = 0; i + m <= n; i++) {
        if (s[i] != pat[0]) continue;
        u64x k = 1; while (k < m && s[i + k] == pat[k]) k++;
        if (k == m) return (long)i;
    }
    return -1;
}
static void x217_cpy(char *d, const char *s, u64x n) { for (u64x i = 0; i < n; i++) d[i] = s[i]; }

/* Rewrites src (n bytes) into out (capacity cap). Returns new length (0 = no rewrite), *what |= 1 merge, 2 guide,
 * 4 forced QUAD_BAYER. Pure function, used by the host test against the Python reference. */
/* X96_236: Sabre merge main() under quad geometry (idea credit MSL). GCam's rejection / flow / kernel covariance maps
 * are built per extracted 2x2 cell, and a quad cell's true centre sits half a cell before its nominal one, so those
 * maps are read half a cell texel later (flags bit 1 off). The frame's rejection weight is handed to our merge kernel,
 * which uses the 219 green-plane colour fit only for frames GCam trusts (weight >= 0.95; flags bit 0 off), else the
 * plain weighted mean at the true photosite positions. */
int x236_flags;
static const char x236_pre_on[] = "float x96_fw = 1.0;\n#define X96_FWMIN 0.95\n", x236_pre_off[] = "float x96_fw = 1.0;\n#define X96_FWMIN -1.0\n";
static const char x236_sh_on[] = "#define x96_sh (vec2(0.5) * tex_size.zw)\n", x236_sh_off[] = "#define x96_sh vec2(0.0)\n";
static long x236_sub(char *out, long o, u64x cap, long from, const char *pat, const char *rp) {
    long k = x217_find(out + from, (u64x)(o - from), pat);
    if (k < 0) return -1;
    k += from;
    u64x lp = x217_len(pat), lr = x217_len(rp);
    if ((u64x)o + lr - lp + 1 > cap) return -1;
    if (lr != lp) { if (lr > lp) for (long i = o; i >= k + (long)lp; i--) out[i + lr - lp] = out[i];
                    else for (long i = k + (long)lp; i <= o; i++) out[i - (lp - lr)] = out[i]; }
    x217_cpy(out + k, rp, lr);
    return o + (long)lr - (long)lp;
}
static long x236_main(char *out, long o, u64x cap) {
    long pm = -1, f = 0;
    for (;;) { long k = x217_find(out + f, (u64x)(o - f), "void main()"); if (k < 0) break; pm = f + k; f = pm + 1; }
    if (pm < 0) return o;
    static const char *const pat[4] = { "texture(rejection_texture, zoomed_tc)", "vec2 flow_tc = zoomed_tc *",
                                        "texture(kernel_covariance_texture, sampl_uv)", "SampleNeighborhoodRBF(sampl_uv, covariance," };
    static const char *const rp[4] = { "texture(rejection_texture, zoomed_tc + x96_sh)", "vec2 flow_tc = (zoomed_tc + x96_sh) *",
                                       "texture(kernel_covariance_texture, sampl_uv + x96_sh)", "x96_fw = frame_weight; SampleNeighborhoodRBF(sampl_uv, covariance," };
    int ed = 0;
    for (int i = 0; i < 4; i++) { long r = x236_sub(out, o, cap, pm, pat[i], rp[i]); if (r >= 0) { o = r; ed |= 1 << i; } }
    x217_st[24] = ed;
    return o;
}

/* X96_240 (GR1 diagnosis): component switches for the GR1 rewrite and a record of what GCam really runs.
 * x240_flags (s() mode bits 4-9): 1 guide rewrite off, 2 merge rewrite off, 4 edge stretch off (X96_ALONG 1.0),
 * 8 colour / green plane fit off (X96_GLIN / X96_CLIN 0), 16 save the Sabre extraction / guide / merge sources
 * GCam compiles to Download/x96_sabre240_<kind>.glsl (once per kind per app start; they are GCam's code: keep
 * them local), 32 merge support 3x3 (X96_R 1). Source records (any Sabre program, before our rewrite): kind,
 * #define mask, length, FNV-1a hash. Original code. */
int x240_flags;
#define X240_NDEF 14
static const char *const x240_defs[X240_NDEF] = { "QUAD_BAYER", "COPY_16BIT_EXTRACTED_BAYER_TEX", "ZEROCOPY_TEXTURE",
    "PACKED_RAW12", "SQRT_COLOR_SPACE", "ANDROID", "SABRE_RGB", "BAYER_RGGB", "BAYER_BGGR", "BAYER_GRBG", "BAYER_GBRG",
    "DEBUG_VERSION", "REJECTION_ONLY", "COMPUTE_GUIDE_COLOR" };
int x240_src_def[3], x240_src_len[3], x240_src_n[3], x240_src_dumped[3]; unsigned x240_src_hash[3];
static int x240_kind(const char *s, u64x n) {
    if (x217_find(s, n, "vec4 GetFourPixelsFromPacked1") >= 0) return 0;
    if (x217_find(s, n, "vec4 ComputeStructureTensorFromGreen(") >= 0) return 1;
    if (x217_find(s, n, "void SampleNeighborhoodRBF(") >= 0) return 2;
    return -1;
}
static int x240_defmask(const char *s, u64x n) {
    int m = 0; char pat[64];
    for (int i = 0; i < X240_NDEF; i++) {
        static const char d[] = "#define "; u64x k = 0;
        for (; d[k]; k++) pat[k] = d[k];
        for (u64x j = 0; x240_defs[i][j] && k < sizeof(pat) - 1; j++) pat[k++] = x240_defs[i][j];
        pat[k] = 0;
        long p = x217_find(s, n, pat);
        if (p >= 0 && ((u64x)p + k >= n || s[p + k] == '\n' || s[p + k] == ' ' || s[p + k] == '\r' || s[p + k] == '\t')) m |= 1 << i;
    }
    return m;
}
static unsigned x240_fnv(const char *s, u64x n) { unsigned h = 2166136261u; for (u64x i = 0; i < n; i++) { h ^= (unsigned char)s[i]; h *= 16777619u; } return h; }
static void x240_dump(int kind, const char *s, u64x n) {
#ifndef X96_HOSTTEST
    static const char *const nm[3] = { "/storage/emulated/0/Download/x96_sabre240_extract.glsl",
                                       "/storage/emulated/0/Download/x96_sabre240_guide.glsl",
                                       "/storage/emulated/0/Download/x96_sabre240_merge.glsl" };
    long fd = x217_sc(56, -100, (long)nm[kind], 0x241, 0644, 0, 0);        /* O_WRONLY | O_CREAT | O_TRUNC */
    if (fd < 0) { x240_src_dumped[kind] = (int)fd; return; }
    u64x o = 0;
    while (o < n) { long w = x217_sc(64, fd, (long)(s + o), (long)(n - o), 0, 0, 0); if (w <= 0) break; o += (u64x)w; }
    x217_sc(57, fd, 0, 0, 0, 0, 0);
    x240_src_dumped[kind] = o == n ? 1 : -1;
#else
    (void)s; (void)n; x240_src_dumped[kind] = 1;
#endif
}
static void x240_record(const char *s, u64x n) {
    int k = x240_kind(s, n);
    if (k < 0) return;
    x240_src_def[k] = x240_defmask(s, n); x240_src_len[k] = (int)n; x240_src_hash[k] = x240_fnv(s, n); x240_src_n[k]++;
    if ((x240_flags & 16) && x240_src_dumped[k] != 1) x240_dump(k, s, n);
}

long x217_rewrite(const char *src, u64x n, char *out, u64x cap, int force, int *what) {
    *what = 0;
    int rgb = x217_find(src, n, "#define SABRE_RGB") >= 0;
    long pm = x217_find(src, n, "void SampleNeighborhoodRBF(");
    long pg = x217_find(src, n, "vec4 ComputeStructureTensorFromGreen(");
    if (x240_flags & 2) pm = -1;                        /* X96_240: GCam's own merge kernel */
    if (x240_flags & 1) pg = -1;                        /* X96_240: GCam's own guide tensor */
    int quad = x217_find(src, n, "#define QUAD_BAYER") >= 0;
    int ext = x217_find(src, n, "vec4 GetFourPixelsFromPacked1") >= 0;     /* Sabre extraction (10 / 12 / 16 bit) */
    if (rgb || (pm < 0 && pg < 0 && !ext)) return 0;
    long pv = -1;                                       /* end of the #version line, for a forced define */
    if (!quad) {
        if (!force || x217_find(src, n, "#define BAYER_") < 0) return 0;
        long v = x217_find(src, n, "#version");
        if (v < 0) return 0;
        while ((u64x)v < n && src[v] != '\n') v++;
        if ((u64x)v >= n) return 0;
        pv = v + 1; *what |= 4;
    }
    long pmain = x217_find(src, n, "void main()");
    if (pmain < 0) { if (pm >= 0 || pg >= 0) return 0; pmain = -2; }
    static const char dq[] = "#define QUAD_BAYER\n";
    static const char rm[] = "void X96NatSampleNeighborhoodRBF(", rg[] = "vec4 X96NatStructureTensor(";
    u64x need = n + sizeof(dq) + (pm >= 0 ? sizeof(x217_merge_glsl) + sizeof(rm) + 512 : 0) + (pg >= 0 ? sizeof(x217_guide_glsl) + sizeof(rg) : 0) + 8;
    if (need > cap) return -1;
    u64x o = 0;
    const char *kmerge = "void SampleNeighborhoodRBF(", *kguide = "vec4 ComputeStructureTensorFromGreen(";
    u64x lm = x217_len(kmerge), lg = x217_len(kguide);
    for (u64x i = 0; i < n;) {
        if ((long)i == pv) { x217_cpy(out + o, dq, sizeof(dq) - 1); o += sizeof(dq) - 1; }
        if ((long)i == pm) { x217_cpy(out + o, rm, sizeof(rm) - 1); o += sizeof(rm) - 1; i += lm; *what |= 1; continue; }
        if ((long)i == pg) { x217_cpy(out + o, rg, sizeof(rg) - 1); o += sizeof(rg) - 1; i += lg; *what |= 2; continue; }
        if ((long)i == pmain) {
            if (pm >= 0) {
                const char *a = (x236_flags & 1) ? x236_pre_off : x236_pre_on, *b = (x236_flags & 2) ? x236_sh_off : x236_sh_on;
                u64x la = x217_len(a), lb = x217_len(b);
                x217_cpy(out + o, a, la); o += la; x217_cpy(out + o, b, lb); o += lb;
                static const char e0[] = "#define X96_ALONG 1.0\n", f0[] = "#define X96_GLIN 0.0\n#define X96_CLIN 0.0\n", r1[] = "#define X96_R 1\n";
                if (x240_flags & 4) { x217_cpy(out + o, e0, sizeof(e0) - 1); o += sizeof(e0) - 1; }   /* X96_240 */
                if (x240_flags & 8) { x217_cpy(out + o, f0, sizeof(f0) - 1); o += sizeof(f0) - 1; }
                if (x240_flags & 32) { x217_cpy(out + o, r1, sizeof(r1) - 1); o += sizeof(r1) - 1; }
                x217_cpy(out + o, x217_merge_glsl, sizeof(x217_merge_glsl) - 1); o += sizeof(x217_merge_glsl) - 1; out[o++] = '\n';
            }
            if (pg >= 0) { x217_cpy(out + o, x217_guide_glsl, sizeof(x217_guide_glsl) - 1); o += sizeof(x217_guide_glsl) - 1; out[o++] = '\n'; }
            pmain = -2;
        }
        out[o++] = src[i++];
    }
    out[o] = 0;
    if (*what & 1) o = (u64x)x236_main(out, (long)o, cap);
    return (long)o;
}

/* shader id -> original source, for the compile-failure fallback */
#define X217_NT 32
static GLuint x217_tid[X217_NT]; static char *x217_tsrc[X217_NT]; static u64x x217_tlen[X217_NT], x217_tcap[X217_NT];
static int x217_lock;
static void x217_lk(void) { while (__atomic_exchange_n(&x217_lock, 1, __ATOMIC_ACQUIRE)) { } }
static void x217_ul(void) { __atomic_store_n(&x217_lock, 0, __ATOMIC_RELEASE); }
int x217_on, x217_force;

static void x217_hShaderSource(GLuint sh, GLsizei count, const GLchar *const *str, const GLint *len) {
    x217_st[1]++;
    if (!x217_on || count <= 0 || !str || !x217_ss) { if (x217_ss) x217_ss(sh, count, str, len); return; }
    u64x n = 0;
    for (int i = 0; i < count; i++) n += (len && len[i] >= 0) ? (u64x)len[i] : (str[i] ? x217_len(str[i]) : 0);
    u64x cap0 = n + 1;
    char *src = (char *)x217_alloc(cap0);
    if (!src) { x217_ss(sh, count, str, len); return; }
    u64x o = 0;
    for (int i = 0; i < count; i++) {
        if (!str[i]) continue;
        u64x l = (len && len[i] >= 0) ? (u64x)len[i] : x217_len(str[i]);
        x217_cpy(src + o, str[i], l); o += l;
    }
    src[o] = 0;
    x240_record(src, n);   /* X96_240 */
    if (x217_find(src, n, "void SampleNeighborhoodRBF(") >= 0) x217_st[8]++;
    if (x217_find(src, n, "vec4 ComputeStructureTensorFromGreen(") >= 0) x217_st[9]++;
    if (x217_find(src, n, "#define QUAD_BAYER") >= 0) x217_st[2]++;
    u64x cap = n + sizeof(x217_merge_glsl) + sizeof(x217_guide_glsl) + 256;
    char *out = (char *)x217_alloc(cap);
    int what = 0; long m = out ? x217_rewrite(src, n, out, cap, x217_force, &what) : 0;
    int slot = -1;
    if (m > 0) {
        x217_lk();
        for (int i = 0; i < X217_NT; i++) if (!x217_tsrc[i] || x217_tid[i] == sh) { slot = i; break; }
        if (slot >= 0) {
            if (x217_tsrc[slot]) x217_free(x217_tsrc[slot], x217_tcap[slot]);
            x217_tid[slot] = sh; x217_tsrc[slot] = src; x217_tlen[slot] = n; x217_tcap[slot] = cap0;
        }
        x217_ul();
        if (slot < 0) { x217_st[11]++; m = 0; }
    }
    if (m > 0) {
        if (what & 1) x217_st[3]++;
        if (what & 2) x217_st[4]++;
        if (what & 4) x217_st[6]++;
        const GLchar *p = out; GLint l = (GLint)m;
        x217_ss(sh, 1, &p, &l);
    } else {
        x217_ss(sh, count, str, len);
        x217_free(src, cap0);
    }
    if (out) x217_free(out, cap);
}

static void x217_hCompileShader(GLuint sh) {
    if (!x217_cs) return;
    x217_cs(sh);
    char *src = 0; u64x n = 0, cap = 0;
    x217_lk();
    for (int i = 0; i < X217_NT; i++) if (x217_tsrc[i] && x217_tid[i] == sh) { src = x217_tsrc[i]; n = x217_tlen[i]; cap = x217_tcap[i]; x217_tsrc[i] = 0; break; }
    x217_ul();
    if (!src) return;
    GLint ok = 1;
    if (x217_giv) x217_giv(sh, 0x8B81 /* GL_COMPILE_STATUS */, &ok);
    if (!ok) {
        x217_st[5]++;
        if (x217_gil) { GLsizei got = 0; x217_gil(sh, (GLsizei)sizeof(x217_log) - 1, &got, x217_log); }
        const GLchar *p = src; GLint l = (GLint)n;
        x217_ss(sh, 1, &p, &l);
        x217_cs(sh);
    } else x217_st[10]++;
    x217_free(src, cap);
}

#ifndef X96_HOSTTEST
/* ---- GOT hook on libgcastartup.so ---- */
typedef struct { unsigned char e_ident[16]; unsigned short e_type, e_machine; unsigned e_version; u64x e_entry, e_phoff, e_shoff;
                 unsigned e_flags; unsigned short e_ehsize, e_phentsize, e_phnum, e_shentsize, e_shnum, e_shstrndx; } X217Ehdr;
typedef struct { unsigned p_type, p_flags; u64x p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align; } X217Phdr;
typedef struct { long long d_tag; u64x d_val; } X217Dyn;
typedef struct { unsigned st_name; unsigned char st_info, st_other; unsigned short st_shndx; u64x st_value, st_size; } X217Sym;
typedef struct { u64x r_offset, r_info; long long r_addend; } X217Rela;

static u64x x217_hex(const char *s, int *i) { u64x v = 0; for (;;) { char c = s[*i]; int d = c >= '0' && c <= '9' ? c - '0' : c >= 'a' && c <= 'f' ? c - 'a' + 10 : -1; if (d < 0) break; v = v * 16 + (u64x)d; (*i)++; } return v; }

/* lowest mapping of a file whose path ends in libgcastartup.so */
static u64x x217_base(void) {
    long fd = x217_sc(56, -100, (long)"/proc/self/maps", 0, 0, 0, 0);
    if (fd < 0) return 0;
    static char buf[8192]; static char line[1024];
    int ll = 0; u64x best = 0;
    for (;;) {
        long r = x217_sc(63, fd, (long)buf, sizeof(buf), 0, 0, 0);
        if (r <= 0) break;
        for (long i = 0; i < r; i++) {
            char c = buf[i];
            if (c != '\n') { if (ll < (int)sizeof(line) - 1) line[ll++] = c; continue; }
            line[ll] = 0;
            if (x217_find(line, (u64x)ll, "libgcastartup.so") >= 0) {
                int k = 0; u64x a = x217_hex(line, &k);
                if (!best || a < best) best = a;
            }
            ll = 0;
        }
    }
    x217_sc(57, fd, 0, 0, 0, 0, 0);
    return best;
}
static int x217_mprot(u64x addr, int prot) {
    u64x pg[2] = {4096, 16384};
    for (int k = 0; k < 2; k++) {
        u64x a = addr & ~(pg[k] - 1), e = (addr + 8 + pg[k] - 1) & ~(pg[k] - 1);
        if (x217_sc(226, (long)a, (long)(e - a), prot, 0, 0, 0) == 0) return 0;
    }
    return -1;
}
static int x217_streq(const char *a, const char *b) { while (*a && *a == *b) { a++; b++; } return *a == *b; }

int x217_install(void) {
    if (x217_st[0] == 1) return 1;
    u64x base = x217_base();
    if (!base) return x217_st[0] = -2;
    X217Ehdr *eh = (X217Ehdr *)base;
    if (eh->e_ident[0] != 0x7f || eh->e_ident[1] != 'E' || eh->e_ident[4] != 2 || eh->e_type != 3) return x217_st[0] = -3;
    X217Phdr *ph = (X217Phdr *)(base + eh->e_phoff);
    X217Dyn *dyn = 0;
    for (int i = 0; i < eh->e_phnum; i++) if (ph[i].p_type == 2) dyn = (X217Dyn *)(base + ph[i].p_vaddr);
    if (!dyn) return x217_st[0] = -4;
    u64x jmprel = 0, pltsz = 0, symtab = 0, strtab = 0;
    for (int i = 0; dyn[i].d_tag; i++) {
        long long t = dyn[i].d_tag; u64x v = dyn[i].d_val;
        if (v && v < base) v += base;
        if (t == 23) jmprel = v; else if (t == 2) pltsz = dyn[i].d_val; else if (t == 6) symtab = v; else if (t == 5) strtab = v;
    }
    if (!jmprel || !pltsz || !symtab || !strtab) return x217_st[0] = -5;
    u64x *gss = 0, *gcs = 0, *giv = 0, *gil = 0;
    X217Rela *r = (X217Rela *)jmprel;
    for (u64x i = 0; i < pltsz / sizeof(X217Rela); i++) {
        if ((r[i].r_info & 0xffffffffu) != 1026) continue;           /* R_AARCH64_JUMP_SLOT */
        X217Sym *s = (X217Sym *)(symtab + (r[i].r_info >> 32) * sizeof(X217Sym));
        const char *nm = (const char *)(strtab + s->st_name);
        u64x *slot = (u64x *)(base + r[i].r_offset);
        if (x217_streq(nm, "glShaderSource")) gss = slot;
        else if (x217_streq(nm, "glCompileShader")) gcs = slot;
        else if (x217_streq(nm, "glGetShaderiv")) giv = slot;
        else if (x217_streq(nm, "glGetShaderInfoLog")) gil = slot;
    }
    if (!gss || !gcs) return x217_st[0] = -6;
    if (*gss == (u64x)(void *)x217_hShaderSource) return x217_st[0] = 1;
    x217_ss = (PFN_SS)(void *)*gss; x217_cs = (PFN_CS)(void *)*gcs;
    x217_giv = giv ? (PFN_GSIV)(void *)*giv : 0; x217_gil = gil ? (PFN_GSIL)(void *)*gil : 0;
    if (!x217_ss || !x217_cs) return x217_st[0] = -7;
    if (x217_mprot((u64x)gss, 3) || x217_mprot((u64x)gcs, 3)) return x217_st[0] = -8;
    __atomic_store_n(gcs, (u64x)(void *)x217_hCompileShader, __ATOMIC_RELEASE);
    __atomic_store_n(gss, (u64x)(void *)x217_hShaderSource, __ATOMIC_RELEASE);
    x217_mprot((u64x)gss, 1); x217_mprot((u64x)gcs, 1);
    return x217_st[0] = 1;
}
#endif

/* X96_235: GR1 viewfinder stutter while a shot processes. GCam's Sabre merge (merge 1) on 50 MP frames keeps the GPU
 * busy in 60-160 ms submissions; its GL context has the same (default MEDIUM) priority as the app's UI renderer, so
 * the viewfinder waits behind it. GCam's eglCreateContext import (libgcastartup.so GOT) gets
 * EGL_CONTEXT_PRIORITY_LEVEL_IMG = LOW appended when the display lists EGL_IMG_context_priority, so the driver can
 * schedule the UI ahead of the merge. A context whose config was chosen with an explicit EGL_WINDOW_BIT (an on-screen
 * renderer) and one that already asks for a priority keep their attributes. If creation fails with the extra
 * attribute, the original call is repeated. Original code. */
typedef void *X235D; typedef void *X235C; typedef int X235I;
typedef X235C (*PFN_ECC)(X235D, X235C, X235C, const X235I *);
typedef unsigned (*PFN_ECH)(X235D, const X235I *, X235C *, X235I, X235I *);
typedef const char *(*PFN_EQS)(X235D, X235I);
typedef unsigned (*PFN_EQC)(X235D, X235C, X235I, X235I *);
static PFN_ECC x235_ecc; static PFN_ECH x235_ech; static PFN_EQS x235_eqs; static PFN_EQC x235_eqc;
int x235_on;                 /* x217_st: 16 eglCreateContext calls, 17 lowered, 18 window configs kept, 19 retried
                                without priority, 20 extension (1 / 0), 21 install rc, 22 last granted priority,
                                23 already had a priority */
#define X235_NW 32
static X235C x235_wcfg[X235_NW]; static int x235_nw;

static unsigned x235_hChooseConfig(X235D d, const X235I *at, X235C *cf, X235I n, X235I *num) {
    unsigned r = x235_ech ? x235_ech(d, at, cf, n, num) : 0;
    if (!r || !at || !cf || !num) return r;
    int win = 0;
    for (int i = 0; i < 256 && at[i] != 0x3038; i += 2) if (at[i] == 0x3033 && (at[i + 1] & 4)) win = 1;  /* EGL_SURFACE_TYPE & EGL_WINDOW_BIT */
    if (!win) return r;
    x217_lk();
    for (int k = 0; k < *num && k < n; k++) {
        int seen = 0;
        for (int j = 0; j < x235_nw; j++) if (x235_wcfg[j] == cf[k]) seen = 1;
        if (!seen && x235_nw < X235_NW) x235_wcfg[x235_nw++] = cf[k];
    }
    x217_ul();
    return r;
}

static X235C x235_hCreateContext(X235D d, X235C cfg, X235C share, const X235I *at) {
    x217_st[16]++;
    if (!x235_ecc) return 0;
    if (!x235_on) return x235_ecc(d, cfg, share, at);
    int win = 0;
    x217_lk(); for (int j = 0; j < x235_nw; j++) if (cfg && x235_wcfg[j] == cfg) win = 1; x217_ul();
    if (win) { x217_st[18]++; return x235_ecc(d, cfg, share, at); }
    const char *ex = x235_eqs ? x235_eqs(d, 0x3055) : 0;                                  /* EGL_EXTENSIONS */
    int has = ex && x217_find(ex, x217_len(ex), "EGL_IMG_context_priority") >= 0;
    x217_st[20] = has;
    if (!has) return x235_ecc(d, cfg, share, at);
    X235I a2[132]; int n = 0;
    if (at) {
        for (; n < 128 && at[n] != 0x3038; n += 2) {
            if (at[n] == 0x3100) { x217_st[23]++; return x235_ecc(d, cfg, share, at); }   /* GCam chose a priority */
            a2[n] = at[n]; a2[n + 1] = at[n + 1];
        }
        if (n >= 128) return x235_ecc(d, cfg, share, at);
    }
    a2[n] = 0x3100; a2[n + 1] = 0x3103; a2[n + 2] = 0x3038;                                /* PRIORITY_LEVEL = LOW */
    X235C c = x235_ecc(d, cfg, share, a2);
    if (!c) { x217_st[19]++; return x235_ecc(d, cfg, share, at); }
    x217_st[17]++;
    X235I v = 0;
    if (x235_eqc && x235_eqc(d, c, 0x3100, &v)) x217_st[22] = v;
    return c;
}

#ifndef X96_HOSTTEST
int x235_install(void) {
    u64x base = x217_base();
    if (!base) return -2;
    X217Ehdr *eh = (X217Ehdr *)base;
    if (eh->e_ident[0] != 0x7f || eh->e_ident[1] != 'E' || eh->e_ident[4] != 2 || eh->e_type != 3) return -3;
    X217Phdr *ph = (X217Phdr *)(base + eh->e_phoff);
    X217Dyn *dyn = 0;
    for (int i = 0; i < eh->e_phnum; i++) if (ph[i].p_type == 2) dyn = (X217Dyn *)(base + ph[i].p_vaddr);
    if (!dyn) return -4;
    u64x jmprel = 0, pltsz = 0, symtab = 0, strtab = 0;
    for (int i = 0; dyn[i].d_tag; i++) {
        long long t = dyn[i].d_tag; u64x v = dyn[i].d_val;
        if (v && v < base) v += base;
        if (t == 23) jmprel = v; else if (t == 2) pltsz = dyn[i].d_val; else if (t == 6) symtab = v; else if (t == 5) strtab = v;
    }
    if (!jmprel || !pltsz || !symtab || !strtab) return -5;
    u64x *gcc = 0, *gch = 0, *gqs = 0, *gqc = 0;
    X217Rela *r = (X217Rela *)jmprel;
    for (u64x i = 0; i < pltsz / sizeof(X217Rela); i++) {
        if ((r[i].r_info & 0xffffffffu) != 1026) continue;
        X217Sym *s = (X217Sym *)(symtab + (r[i].r_info >> 32) * sizeof(X217Sym));
        const char *nm = (const char *)(strtab + s->st_name);
        u64x *slot = (u64x *)(base + r[i].r_offset);
        if (x217_streq(nm, "eglCreateContext")) gcc = slot;
        else if (x217_streq(nm, "eglChooseConfig")) gch = slot;
        else if (x217_streq(nm, "eglQueryString")) gqs = slot;
        else if (x217_streq(nm, "eglQueryContext")) gqc = slot;
    }
    if (!gcc || !gqs) return -6;
    if (*gcc == (u64x)(void *)x235_hCreateContext) return 1;
    x235_eqs = (PFN_EQS)(void *)*gqs; x235_eqc = gqc ? (PFN_EQC)(void *)*gqc : 0;
    PFN_ECC occ = (PFN_ECC)(void *)*gcc; PFN_ECH och = gch ? (PFN_ECH)(void *)*gch : 0;
    if (!occ || !x235_eqs) return -7;
    x235_ecc = occ; x235_ech = och;
    if (x217_mprot((u64x)gcc, 3) || (gch && och && x217_mprot((u64x)gch, 3))) return -8;
    if (gch && och) __atomic_store_n(gch, (u64x)(void *)x235_hChooseConfig, __ATOMIC_RELEASE);
    __atomic_store_n(gcc, (u64x)(void *)x235_hCreateContext, __ATOMIC_RELEASE);
    x217_mprot((u64x)gcc, 1); if (gch && och) x217_mprot((u64x)gch, 1);
    return 1;
}
#else
int x235_install(void) { return 0; }
void x235_test_set(PFN_ECC ecc, PFN_ECH ech, PFN_EQS eqs, PFN_EQC eqc) { x235_ecc = ecc; x235_ech = ech; x235_eqs = eqs; x235_eqc = eqc; }
X235C x235_test_cc(X235D d, X235C cfg, X235C share, const X235I *at) { return x235_hCreateContext(d, cfg, share, at); }
unsigned x235_test_ch(X235D d, const X235I *at, X235C *cf, X235I n, X235I *num) { return x235_hChooseConfig(d, at, cf, n, num); }
#endif

/* X96_239: GR1 viewfinder still choppy with 235 (owner 13:50). GCam's large processing draws (Sabre merge / guide on
 * 50 MP render targets) are single GPU jobs of 60-160 ms; a LOW context priority only helps at job boundaries, so
 * the viewfinder still waits for the running job. GCam's draw imports (libgcastartup.so GOT) are hooked: a draw into
 * an off-screen framebuffer whose viewport (cut by an enabled scissor) covers at least two strips is issued as
 * horizontal strips (scissor, x239_px pixels each, default 2 Mpx) with glFlush between them, so each strip is its own
 * short GPU job and the viewfinder's frames can run in between. Every pixel is still drawn exactly once by the same
 * draw, so the result is identical. Skipped: the default framebuffer (window / viewfinder), active transform
 * feedback, small targets. Scissor enable / box are put back after the strips. Compute dispatches are only counted.
 * Original code. */
typedef void (*PFN_DA)(GLenum, GLint, GLsizei);
typedef void (*PFN_DE)(GLenum, GLsizei, GLenum, const void *);
typedef void (*PFN_DAI)(GLenum, GLint, GLsizei, GLsizei);
typedef void (*PFN_DEI)(GLenum, GLsizei, GLenum, const void *, GLsizei);
typedef void (*PFN_GIV)(GLenum, GLint *);
typedef unsigned char (*PFN_ISE)(GLenum);
typedef void (*PFN_EN)(GLenum);
typedef void (*PFN_SCI)(GLint, GLint, GLsizei, GLsizei);
typedef void (*PFN_FL)(void);
typedef void (*PFN_DC)(GLuint, GLuint, GLuint);
typedef void *(*PFN_GPA)(const char *);
static PFN_DA x239_da; static PFN_DE x239_de; static PFN_DAI x239_dai; static PFN_DEI x239_dei; static PFN_DC x239_dc;
static PFN_GIV x239_giv; static PFN_ISE x239_ise; static PFN_EN x239_en, x239_dis; static PFN_SCI x239_sci; static PFN_FL x239_fl;
int x239_on;                 /* x217_st: 26 draws into large off-screen targets, 27 draws split, 28 strips issued,
                                29 compute dispatches, 30 largest draw area (kpx), 31 install rc */
long x239_px = 2097152;      /* pixels per strip */

/* Strip plan for the current draw: 0 = draw normally; else n strips of rows over r[] (x, y, w, h); sc = scissor was on,
 * sb = its box. */
static int x239_plan(GLint *r, int *rows, int *sc, GLint *sb) {
    if (!x239_on || !x239_giv || !x239_ise || !x239_en || !x239_dis || !x239_sci || !x239_fl) return 0;
    GLint v = 0; x239_giv(0x8CA6, &v);                                   /* GL_DRAW_FRAMEBUFFER_BINDING */
    if (!v) return 0;
    v = 0; x239_giv(0x8E24, &v);                                         /* GL_TRANSFORM_FEEDBACK_ACTIVE */
    if (v) return 0;
    x239_giv(0x0BA2, r);                                                 /* GL_VIEWPORT */
    *sc = x239_ise(0x0C11) ? 1 : 0;                                      /* GL_SCISSOR_TEST */
    x239_giv(0x0C10, sb);                                                /* GL_SCISSOR_BOX */
    long x0 = r[0], y0 = r[1], x1 = (long)r[0] + r[2], y1 = (long)r[1] + r[3];
    if (*sc) {
        if (sb[0] > x0) x0 = sb[0];
        if (sb[1] > y0) y0 = sb[1];
        if ((long)sb[0] + sb[2] < x1) x1 = (long)sb[0] + sb[2];
        if ((long)sb[1] + sb[3] < y1) y1 = (long)sb[1] + sb[3];
    }
    if (x1 <= x0 || y1 <= y0) return 0;
    long area = (x1 - x0) * (y1 - y0), px = x239_px > 65536 ? x239_px : 65536;
    if (area < 2 * px) return 0;
    x217_st[26]++;
    if (area / 1024 > x217_st[30]) x217_st[30] = (int)(area / 1024);
    long n = (area + px - 1) / px;
    if (n > 256) n = 256;
    long h = (y1 - y0 + n - 1) / n;
    if (h < 16) h = 16;
    r[0] = (GLint)x0; r[1] = (GLint)y0; r[2] = (GLint)(x1 - x0); r[3] = (GLint)(y1 - y0); *rows = (int)h;
    x217_st[27]++;
    if (!*sc) x239_en(0x0C11);
    return 1;
}
static void x239_end(int sc, const GLint *sb) {
    x239_sci(sb[0], sb[1], sb[2], sb[3]);
    if (!sc) x239_dis(0x0C11);
}
/* X96_240 capture: at GCam's large draws (hooked since 239), the current program is classified by its uniforms
 * (crop_offset -> extraction, covariance_parameters1 -> guide, kernel_covariance_texture -> merge) and its uniform
 * values, viewport, target framebuffer and the textures behind its samplers (size, internal format, filters) are
 * kept (latest draw per kind; draws counted). Java reads them as text (u(999) formats, u(1000 + i) = chars). */
typedef GLint (*PFN_GUL)(GLuint, const GLchar *);
typedef void (*PFN_GUF)(GLuint, GLint, float *);
typedef void (*PFN_GUI)(GLuint, GLint, GLint *);
typedef void (*PFN_AT)(GLenum);
typedef void (*PFN_GTP)(GLenum, GLenum, GLint *);
typedef void (*PFN_GTLP)(GLenum, GLint, GLenum, GLint *);
typedef void (*PFN_GSP)(GLuint, GLenum, GLint *);
static PFN_GUL x240_gul; static PFN_GUF x240_guf; static PFN_GUI x240_gui; static PFN_AT x240_at; static PFN_GTP x240_gtp;
static PFN_GTLP x240_gtlp; static PFN_GSP x240_gsp;
int x240_cap_on;
#define X240_NU 12
#define X240_NS 4
static const char *const x240_un[3][X240_NU] = {
    { "tex_size", "full_packed_bayer_input_size", 0 },
    { "tex_size", "covariance_parameters1", "covariance_parameters2", "cov_range_rg_factors", "cov_range_b_factor",
      "noise_texture_scale_bias", "frame_border_padded", "gains", "black_levels_times_gains", "green_clipping_point",
      "force_reference_color_rgb", 0 },
    { "tex_size", "frame_info", "flow_scale_offset", "cov_range_rg", "cov_range_b", "frame_border_padded", "gains",
      "black_levels_times_gains", 0 } };
static const char *const x240_sn[3][X240_NS] = { { "bayer_texture", 0 }, { "bayer_texture", "noise_estimates_texture", 0 },
    { "bayer_texture", "kernel_covariance_texture", "flow_texture", "rejection_texture" } };
typedef struct { int draws, prog, crop[2], vp[4], fbo, have[X240_NU]; float u[X240_NU][4];
                 int tex[X240_NS][8]; /* unit, id, w, h, ifmt, min, mag, sampler */ } X240K;
X240K x240_k[3];
#define X240_NP 16
static GLuint x240_pid[X240_NP]; static int x240_pk[X240_NP], x240_np;
static int x240_classify(GLuint p) {
    for (int i = 0; i < x240_np; i++) if (x240_pid[i] == p) return x240_pk[i];
    int k = -1;
    if (x240_gul(p, "kernel_covariance_texture") >= 0) k = 2;
    else if (x240_gul(p, "covariance_parameters1") >= 0) k = 1;
    else if (x240_gul(p, "crop_offset") >= 0) k = 0;
    if (x240_np < X240_NP) { x240_pid[x240_np] = p; x240_pk[x240_np] = k; x240_np++; }
    return k;
}
static void x240_cap(void) {
    if (!x240_cap_on || !x239_giv || !x240_gul || !x240_guf || !x240_gui) return;
    GLint p = 0; x239_giv(0x8B8D, &p);                                   /* GL_CURRENT_PROGRAM */
    if (p <= 0) return;
    int k = x240_classify((GLuint)p);
    if (k < 0) return;
    X240K *c = &x240_k[k]; int first = c->draws == 0;
    c->draws++; c->prog = p; x239_giv(0x0BA2, c->vp); c->fbo = 0; x239_giv(0x8CA6, &c->fbo);
    for (int i = 0; i < X240_NU && x240_un[k][i]; i++) {
        GLint l = x240_gul((GLuint)p, x240_un[k][i]); c->have[i] = l >= 0;
        c->u[i][0] = c->u[i][1] = c->u[i][2] = c->u[i][3] = 0.0f;
        if (l >= 0) x240_guf((GLuint)p, l, c->u[i]);
    }
    if (k == 0) { GLint l = x240_gul((GLuint)p, "crop_offset"); c->crop[0] = c->crop[1] = -999; if (l >= 0) x240_gui((GLuint)p, l, c->crop); }
    if (!first || !x240_at || !x240_gtp) return;                          /* textures: first draw of the kind since the last report */
    GLint act = 0x84C0; x239_giv(0x84E0, &act);                           /* GL_ACTIVE_TEXTURE */
    for (int s = 0; s < X240_NS && x240_sn[k][s]; s++) {
        int *t = c->tex[s]; for (int j = 0; j < 8; j++) t[j] = -1;
        GLint l = x240_gul((GLuint)p, x240_sn[k][s]);
        if (l < 0) continue;
        GLint unit = 0; x240_gui((GLuint)p, l, &unit); t[0] = unit;
        if (unit < 0 || unit > 31) continue;
        x240_at(0x84C0 + (GLenum)unit);
        GLint id = 0, smp = 0; x239_giv(0x8069, &id); x239_giv(0x8919, &smp); t[1] = id; t[7] = smp;   /* TEXTURE_BINDING_2D, SAMPLER_BINDING */
        if (x240_gtlp) { x240_gtlp(0x0DE1, 0, 0x1000, &t[2]); x240_gtlp(0x0DE1, 0, 0x1001, &t[3]); x240_gtlp(0x0DE1, 0, 0x1003, &t[4]); }
        if (smp && x240_gsp) { x240_gsp((GLuint)smp, 0x2801, &t[5]); x240_gsp((GLuint)smp, 0x2800, &t[6]); }
        else { x240_gtp(0x0DE1, 0x2801, &t[5]); x240_gtp(0x0DE1, 0x2800, &t[6]); }
    }
    x240_at((GLenum)act);
}
/* text */
char x240_txt[4000]; int x240_tn;
static void x240_s(const char *s) { while (*s && x240_tn < (int)sizeof(x240_txt) - 1) x240_txt[x240_tn++] = *s++; x240_txt[x240_tn] = 0; }
static void x240_i(long v) {
    char b[24]; int n = 0; unsigned long u = v < 0 ? (unsigned long)(-v) : (unsigned long)v;
    do { b[n++] = (char)('0' + u % 10); u /= 10; } while (u && n < 22);
    if (v < 0) b[n++] = '-';
    char o[24]; for (int i = 0; i < n; i++) o[i] = b[n - 1 - i]; o[n] = 0; x240_s(o);
}
static void x240_x(unsigned v) { char o[11]; o[0] = '0'; o[1] = 'x'; for (int i = 0; i < 8; i++) { int d = (v >> (28 - 4 * i)) & 15; o[2 + i] = (char)(d < 10 ? '0' + d : 'a' + d - 10); } o[10] = 0; x240_s(o); }
static void x240_f(float f) {                                         /* 6 significant digits, plain or e-notation */
    if (f != f) { x240_s("nan"); return; }
    if (f < 0) { x240_s("-"); f = -f; }
    if (f == 0.0f) { x240_s("0"); return; }
    if (f > 1e9f) { x240_s("inf"); return; }
    int e = 0; double d = f;
    if (d < 1e-3) { while (d < 1.0) { d *= 10.0; e--; } }
    long ip = (long)d; double fr = d - (double)ip;
    int dig = 0; long t = ip; while (t) { dig++; t /= 10; }
    int dec = 6 - dig; if (dec < 0) dec = 0;
    long sc = 1; for (int i = 0; i < dec; i++) sc *= 10;
    long fp = (long)(fr * (double)sc + 0.5);
    if (fp >= sc) { ip++; fp -= sc; }
    x240_i(ip);
    if (dec > 0 && fp) { char o[12]; int n = dec; while (n > 0 && fp % 10 == 0) { fp /= 10; n--; } o[n] = 0; for (int i = n - 1; i >= 0; i--) { o[i] = (char)('0' + fp % 10); fp /= 10; } x240_s("."); x240_s(o); }
    if (e) { x240_s("e"); x240_i(e); }
}
int x240_format(void) {
    static const char *const kn[3] = { "EXT", "GUIDE", "MERGE" };
    x240_tn = 0; x240_txt[0] = 0;
    x240_s("flags="); x240_i(x240_flags);
    for (int k = 0; k < 3; k++) {
        x240_s(" | "); x240_s(kn[k]); x240_s(" src n="); x240_i(x240_src_n[k]); x240_s(" len="); x240_i(x240_src_len[k]);
        x240_s(" fnv="); x240_x(x240_src_hash[k]); x240_s(" def="); x240_x((unsigned)x240_src_def[k]);
        if (x240_flags & 16) { x240_s(" dump="); x240_i(x240_src_dumped[k]); }
        X240K *c = &x240_k[k];
        x240_s(" draws="); x240_i(c->draws);
        if (!c->draws) continue;
        x240_s(" prog="); x240_i(c->prog); x240_s(" vp="); for (int j = 0; j < 4; j++) { if (j) x240_s(","); x240_i(c->vp[j]); }
        x240_s(" fbo="); x240_i(c->fbo);
        if (k == 0) { x240_s(" crop_offset="); x240_i(c->crop[0]); x240_s(","); x240_i(c->crop[1]); }
        for (int i = 0; i < X240_NU && x240_un[k][i]; i++) {
            x240_s(" "); x240_s(x240_un[k][i]); x240_s("=");
            if (!c->have[i]) { x240_s("-"); continue; }
            for (int j = 0; j < 4; j++) { if (j) x240_s(","); x240_f(c->u[i][j]); }
        }
        for (int s = 0; s < X240_NS && x240_sn[k][s]; s++) {
            int *t = c->tex[s]; if (t[0] < 0) continue;
            x240_s(" "); x240_s(x240_sn[k][s]); x240_s("[u"); x240_i(t[0]); x240_s(" id"); x240_i(t[1]); x240_s(" ");
            x240_i(t[2]); x240_s("x"); x240_i(t[3]); x240_s(" fmt"); x240_x((unsigned)t[4]); x240_s(" min"); x240_x((unsigned)t[5]);
            x240_s(" mag"); x240_x((unsigned)t[6]); x240_s(" smp"); x240_i(t[7]); x240_s("]");
        }
        c->draws = 0;                                                     /* next report: the next shot's draws */
    }
    return x240_tn;
}

#define X239_SPLIT(CALL) do { \
        GLint r[4], sb[4]; int rows = 0, sc = 0; \
        x240_cap(); \
        if (!x239_plan(r, &rows, &sc, sb)) { CALL; return; } \
        for (long y = r[1]; y < (long)r[1] + r[3]; y += rows) { \
            long hh = (long)r[1] + r[3] - y; if (hh > rows) hh = rows; \
            if (y != r[1]) x239_fl(); \
            x239_sci(r[0], (GLint)y, r[2], (GLsizei)hh); CALL; x217_st[28]++; \
        } \
        x239_end(sc, sb); \
    } while (0)
static void x239_hDA(GLenum m, GLint f, GLsizei c) { X239_SPLIT(x239_da(m, f, c)); }
static void x239_hDE(GLenum m, GLsizei c, GLenum t, const void *i) { X239_SPLIT(x239_de(m, c, t, i)); }
static void x239_hDAI(GLenum m, GLint f, GLsizei c, GLsizei n) { X239_SPLIT(x239_dai(m, f, c, n)); }
static void x239_hDEI(GLenum m, GLsizei c, GLenum t, const void *i, GLsizei n) { X239_SPLIT(x239_dei(m, c, t, i, n)); }
static void x239_hDC(GLuint a, GLuint b, GLuint c) { if (x239_on) x217_st[29]++; x239_dc(a, b, c); }

#ifndef X96_HOSTTEST
/* GOT slot of an import of libgcastartup.so (0 if not imported) */
static u64x *x239_slot(u64x base, const char *want) {
    X217Ehdr *eh = (X217Ehdr *)base;
    if (eh->e_ident[0] != 0x7f || eh->e_ident[1] != 'E' || eh->e_ident[4] != 2 || eh->e_type != 3) return 0;
    X217Phdr *ph = (X217Phdr *)(base + eh->e_phoff);
    X217Dyn *dyn = 0;
    for (int i = 0; i < eh->e_phnum; i++) if (ph[i].p_type == 2) dyn = (X217Dyn *)(base + ph[i].p_vaddr);
    if (!dyn) return 0;
    u64x jmprel = 0, pltsz = 0, symtab = 0, strtab = 0;
    for (int i = 0; dyn[i].d_tag; i++) {
        long long t = dyn[i].d_tag; u64x v = dyn[i].d_val;
        if (v && v < base) v += base;
        if (t == 23) jmprel = v; else if (t == 2) pltsz = dyn[i].d_val; else if (t == 6) symtab = v; else if (t == 5) strtab = v;
    }
    if (!jmprel || !pltsz || !symtab || !strtab) return 0;
    X217Rela *r = (X217Rela *)jmprel;
    for (u64x i = 0; i < pltsz / sizeof(X217Rela); i++) {
        if ((r[i].r_info & 0xffffffffu) != 1026) continue;
        X217Sym *s = (X217Sym *)(symtab + (r[i].r_info >> 32) * sizeof(X217Sym));
        if (x217_streq((const char *)(strtab + s->st_name), want)) return (u64x *)(base + r[i].r_offset);
    }
    return 0;
}
static PFN_GPA x239_gpa;
static void *x239_fn(u64x base, const char *nm) {
    u64x *s = x239_slot(base, nm);
    if (s && *s) return (void *)*s;
    return x239_gpa ? x239_gpa(nm) : 0;
}
static int x239_hook(u64x *slot, void *fn, void **orig) {
    if (!slot || !*slot) return 0;
    if (*slot == (u64x)fn) return 1;
    *orig = (void *)*slot;
    if (x217_mprot((u64x)slot, 3)) return -1;
    __atomic_store_n(slot, (u64x)fn, __ATOMIC_RELEASE);
    x217_mprot((u64x)slot, 1);
    return 1;
}
int x239_install(void) {
    u64x base = x217_base();
    if (!base) return -2;
    u64x *g = x239_slot(base, "eglGetProcAddress"); x239_gpa = g && *g ? (PFN_GPA)(void *)*g : 0;
    x239_giv = (PFN_GIV)x239_fn(base, "glGetIntegerv"); x239_ise = (PFN_ISE)x239_fn(base, "glIsEnabled");
    x239_en = (PFN_EN)x239_fn(base, "glEnable"); x239_dis = (PFN_EN)x239_fn(base, "glDisable");
    x239_sci = (PFN_SCI)x239_fn(base, "glScissor"); x239_fl = (PFN_FL)x239_fn(base, "glFlush");
    x240_gul = (PFN_GUL)x239_fn(base, "glGetUniformLocation"); x240_guf = (PFN_GUF)x239_fn(base, "glGetUniformfv");   /* X96_240 */
    x240_gui = (PFN_GUI)x239_fn(base, "glGetUniformiv"); x240_at = (PFN_AT)x239_fn(base, "glActiveTexture");
    x240_gtp = (PFN_GTP)x239_fn(base, "glGetTexParameteriv"); x240_gtlp = (PFN_GTLP)x239_fn(base, "glGetTexLevelParameteriv");
    x240_gsp = (PFN_GSP)x239_fn(base, "glGetSamplerParameteriv");
    int miss = (!x239_giv) | (!x239_ise) << 1 | (!x239_en) << 2 | (!x239_dis) << 3 | (!x239_sci) << 4 | (!x239_fl) << 5;
    if (miss) return -100 - miss;                                          /* -101..-163: helper(s) not found */
    int h = 0, rc;
    if ((rc = x239_hook(x239_slot(base, "glDrawArrays"), (void *)x239_hDA, (void **)&x239_da)) < 0) return -8; h |= rc;
    if ((rc = x239_hook(x239_slot(base, "glDrawElements"), (void *)x239_hDE, (void **)&x239_de)) < 0) return -8; h |= rc << 1;
    if ((rc = x239_hook(x239_slot(base, "glDrawArraysInstanced"), (void *)x239_hDAI, (void **)&x239_dai)) < 0) return -8; h |= rc << 2;
    if ((rc = x239_hook(x239_slot(base, "glDrawElementsInstanced"), (void *)x239_hDEI, (void **)&x239_dei)) < 0) return -8; h |= rc << 3;
    if ((rc = x239_hook(x239_slot(base, "glDispatchCompute"), (void *)x239_hDC, (void **)&x239_dc)) < 0) return -8; h |= rc << 4;
    return h & 15 ? 1000 + h : -6;                                         /* 1000 + bits: 1 DA, 2 DE, 4 DAI, 8 DEI, 16 DC */
}
#else
int x239_install(void) { return 0; }
void x239_test_set(void *da, void *de, void *giv, void *ise, void *en, void *dis, void *sci, void *fl) {
    x239_da = (PFN_DA)da; x239_de = (PFN_DE)de; x239_giv = (PFN_GIV)giv; x239_ise = (PFN_ISE)ise;
    x239_en = (PFN_EN)en; x239_dis = (PFN_EN)dis; x239_sci = (PFN_SCI)sci; x239_fl = (PFN_FL)fl;
}
void x239_test_da(GLenum m, GLint f, GLsizei c) { x239_hDA(m, f, c); }
void x240_test_set(void *gul, void *guf, void *gui, void *at, void *gtp, void *gtlp, void *gsp) { x240_gul = (PFN_GUL)gul; x240_guf = (PFN_GUF)guf; x240_gui = (PFN_GUI)gui; x240_at = (PFN_AT)at; x240_gtp = (PFN_GTP)gtp; x240_gtlp = (PFN_GTLP)gtlp; x240_gsp = (PFN_GSP)gsp; }
void x239_test_de(GLenum m, GLsizei c, GLenum t, const void *i) { x239_hDE(m, c, t, i); }
#endif

#ifdef X96_HOSTTEST
int x217_install(void) { return 0; }
void x217_test_set(PFN_SS ss, PFN_CS cs, PFN_GSIV giv, PFN_GSIL gil) { x217_ss = ss; x217_cs = cs; x217_giv = giv; x217_gil = gil; }
void x217_test_ss(GLuint sh, GLsizei count, const GLchar *const *str, const GLint *len) { x217_hShaderSource(sh, count, str, len); }
void x217_test_cs(GLuint sh) { x217_hCompileShader(sh); }
#endif

/* X96_217 GR1 Sabre sharpness x1.15 (owner 09:20: GR1 only; ER / SR / GR3 unchanged). LMC's "Sabre Sharp Tuning"
 * table in libgcastartup.so: 54 floats (L / Radius / Details for levels 1..18; in the LMC build at 0xbc680c = the
 * RamPatcher$1 adr_Sabre_Sharp_Tuning_* addresses, contiguous; stock L1 2.5 / 0.006 / 0.02). LMC's own "Use multiplier" scales all
 * 54 by the multiplier; GR1 does the same in memory, at every GR1 open / fire: a value that is not ours (stock, or a
 * per-lens value LMC patched in since) becomes the original and is written x milli/1000; outside GR1 our values are
 * put back to their originals. Original code. */
static float x217_orig[54], x217_wr[54]; static int x217_have;
static unsigned x217_fb(float f) { union { float f; unsigned u; } c; c.f = f; return c.u; }
int x217_sharp_tab(float *t, int on, int milli) {
    for (int i = 0; i < 54; i++) { unsigned e = (x217_fb(t[i]) >> 23) & 0xff; if (e == 0xff || t[i] < -1000.0f || t[i] > 1000.0f) return -10; }
    int n = 0;
    if (on) {
        for (int i = 0; i < 54; i++) {
            if (!x217_have || x217_fb(t[i]) != x217_fb(x217_wr[i])) x217_orig[i] = t[i];       /* not ours: new original */
            float v = x217_orig[i] > 0.0f ? x217_orig[i] * (float)milli / 1000.0f : x217_orig[i]; /* <= 0: a level switched off, kept */
            if (x217_fb(t[i]) != x217_fb(v)) n++;
            x217_wr[i] = v; t[i] = v;                     /* X96_219: a new factor (per-ISO option) rescales from the original */
        }
        x217_have = 1;
    } else if (x217_have) {
        for (int i = 0; i < 54; i++) if (x217_fb(t[i]) == x217_fb(x217_wr[i])) { t[i] = x217_orig[i]; n++; }
        x217_have = 0;
    }
    return n;
}
/* The table is found by its shape, not a fixed address: the 217 rev 2 log (09:31) gave -10 at 0xbc680c - the loaded
 * libgcastartup.so is not the LMC build the RamPatcher$1 address belongs to (owner: J0qZ custom lib on main). Shape:
 * 18 consecutive (L, Radius, Details) float triples, every Details 0.02 (stock in all three libs seen), -10 < L < 100,
 * 0 <= Radius < 1,
 * at least 9 different L values. Searched once in the first (read / execute) LOAD segment, address cached. */
int x217_findtab(const unsigned char *m, u64x len) {
    const unsigned d02 = 0x3ca3d70au;                         /* 0.02f */
    for (u64x o = 0; o + 216 <= len; o += 4) {
        const unsigned *u = (const unsigned *)(m + o);
        if (u[2] != d02) continue;
        int ok = 1;
        for (int k = 0; k < 18 && ok; k++) {
            if (u[3 * k + 2] != d02) ok = 0;
            float L = ((const float *)u)[3 * k], R = ((const float *)u)[3 * k + 1];
            if (!(L > -10.0f && L < 100.0f && R >= 0.0f && R < 1.0f)) ok = 0;   /* MSL's lib has L -1 / 0 (levels off) */
        }
        if (!ok) continue;
        int diff = 0;
        for (int k = 1; k < 18; k++) if (u[3 * k] != u[0]) diff++;
        if (diff >= 8) return (int)o;
    }
    return -1;
}
#ifndef X96_HOSTTEST
static u64x x217_libbase, x217_tabaddr;
int x217_sharp(int on, int milli) {
    if (!x217_libbase) x217_libbase = x217_base();
    if (!x217_libbase) return -2;
    if (!on && !x217_have) return 0;
    if (!x217_tabaddr) {
        X217Ehdr *eh = (X217Ehdr *)x217_libbase; X217Phdr *ph = (X217Phdr *)(x217_libbase + eh->e_phoff); u64x seg = 0;
        for (int i = 0; i < eh->e_phnum; i++) if (ph[i].p_type == 1) { seg = ph[i].p_vaddr + ph[i].p_filesz; break; }
        if (!seg) return -4;
        int o = x217_findtab((const unsigned char *)x217_libbase, seg);
        x217_st[15] = o;
        if (o < 0) return -5;
        x217_tabaddr = x217_libbase + (u64x)o;
    }
    u64x a = x217_tabaddr;
    float *t = (float *)a;
    u64x pg = 4096, lo = a & ~(pg - 1), hi = (a + 54 * 4 + pg - 1) & ~(pg - 1);
    if (x217_sc(226, (long)lo, (long)(hi - lo), 3, 0, 0, 0) != 0) {            /* RW (the table page holds rodata only) */
        pg = 16384; lo = a & ~(pg - 1); hi = (a + 54 * 4 + pg - 1) & ~(pg - 1);
        if (x217_sc(226, (long)lo, (long)(hi - lo), 3, 0, 0, 0) != 0) return -3;
    }
    int n = x217_sharp_tab(t, on, milli);
    x217_sc(226, (long)lo, (long)(hi - lo), 1, 0, 0, 0);                      /* back to read-only */
    x217_st[13] = on; x217_st[14] = n;
    return n;
}
#else
int x217_sharp(int on, int milli) { (void)on; (void)milli; return 0; }
#endif
__attribute__((visibility("default"))) int Java_X96Cfa187_t(void *env, void *cls, int on, int milli) {
    (void)env; (void)cls; return x217_sharp(on, milli);
}

/* JNI: s(I mode) mode bit 0 = enable, bit 1 = force QUAD_BAYER; bits 2-3 X96_236; bits 4-9 X96_240 (x240_flags); installs once when enabled; returns install rc.
 *      u(I i) -> counter i (0..23), 100.. -> chars of the compile-failure log (0 at the end). */
__attribute__((visibility("default"))) int Java_X96Cfa187_s(void *env, void *cls, int mode) {
    (void)env; (void)cls;
    x217_force = (mode & 2) ? 1 : 0; x217_st[12] = x217_force;
    x236_flags = (mode >> 2) & 3; x217_st[25] = x236_flags;   /* X96_236: 4 fit gate off, 8 half-cell shift off */
    x240_flags = (mode >> 4) & 63;   /* X96_240: 16 guide off, 32 merge off, 64 stretch off, 128 fit off, 256 dump, 512 3x3 */
    if (!(mode & 1)) { x217_on = 0; x217_st[7] = 0; return x217_st[0]; }
    int rc = x217_install();
    x217_on = rc == 1; x217_st[7] = x217_on;
    return rc;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_u(void *env, void *cls, int i) {
    (void)env; (void)cls;
    if (i >= 0 && i < 32) return x217_st[i];
    if (i >= 100 && i < 100 + (int)sizeof(x217_log)) return (unsigned char)x217_log[i - 100];
    if (i == 999) return x240_format();                                   /* X96_240 */
    if (i >= 1000 && i < 1000 + (int)sizeof(x240_txt)) return (unsigned char)x240_txt[i - 1000];
    return 0;
}
/* X96_235 JNI: w(I mode) bit 0 = lower GCam's new GL contexts to LOW priority; X96_239: bit 1 = split large
 *      off-screen draws into strips, bits 8-15 = strip size in 256 Kpx (0: 2 Mpx); installs the hook once (retried while
 *      libgcastartup.so is not mapped yet); returns the install rc (1 installed, 0 off and never installed). */
__attribute__((visibility("default"))) int Java_X96Cfa187_w(void *env, void *cls, int mode) {
    (void)env; (void)cls;
    x235_on = mode & 1;
    if (x235_on && x217_st[21] != 1) x217_st[21] = x235_install();
    x239_px = ((mode >> 8) & 255) ? (long)((mode >> 8) & 255) * 262144 : 2097152;   /* X96_239: strip size, 256 Kpx units */
    x239_on = (mode >> 1) & 1;
    x240_cap_on = (mode >> 2) & 1;                                        /* X96_240: GR1 draw capture */
    if ((x239_on || x240_cap_on) && x217_st[31] < 1000) x217_st[31] = x239_install();
    return x217_st[21];
}

#include "x242gpu.inc"   /* X96_242 GPU night denoise */
#include "x251er.inc"    /* X96_251 ER remosaic on the GPU (called by libtbin) */

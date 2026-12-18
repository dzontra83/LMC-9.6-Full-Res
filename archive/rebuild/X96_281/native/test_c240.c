/* Host test for X96_240: number formatting, Sabre source records (kind / defines / hash / dump flag), draw capture with
 * a fake GL (program classification by uniforms, uniform values, crop_offset, sampler texture info, active-texture
 * restore, per-report draw reset). Build: cc -DX96_HOSTTEST test_c240.c x217gl.c */
#include <stdio.h>
#include <string.h>
typedef unsigned GLenum; typedef int GLint; typedef int GLsizei; typedef unsigned GLuint; typedef char GLchar;
extern char x240_txt[]; extern int x240_flags, x240_cap_on, x239_on, x240_src_def[3], x240_src_n[3], x240_src_dumped[3];
int x240_format(void);
void x239_test_set(void *da, void *de, void *giv, void *ise, void *en, void *dis, void *sci, void *fl);
void x239_test_da(GLenum m, GLint f, GLsizei c);
void x240_test_set(void *gul, void *guf, void *gui, void *at, void *gtp, void *gtlp, void *gsp);
void x217_test_set(void *ss, void *cs, void *giv, void *gil);
void x217_test_ss(GLuint sh, GLsizei count, const GLchar *const *str, const GLint *len);
extern int x217_on;
static int prog = 7, active = 0x84C3, draws;
static void giv(GLenum p, GLint *v) {
    if (p == 0x8B8D) *v = prog; else if (p == 0x0BA2) { v[0] = 0; v[1] = 0; v[2] = 8192; v[3] = 6144; }
    else if (p == 0x8CA6) *v = 5; else if (p == 0x84E0) *v = active; else if (p == 0x8069) *v = 40 + (active - 0x84C0); else if (p == 0x8919) *v = 0; else *v = 0;
}
static GLint gul(GLuint p, const GLchar *n) {
    if (p == 7) { if (!strcmp(n, "kernel_covariance_texture")) return 11; if (!strcmp(n, "tex_size")) return 1; if (!strcmp(n, "frame_info")) return 2;
                  if (!strcmp(n, "bayer_texture")) return 10;
                  if (!strcmp(n, "cov_range_b")) return 3;
                  return -1; }
    if (p == 8) { if (!strcmp(n, "crop_offset")) return 4; if (!strcmp(n, "tex_size")) return 1; if (!strcmp(n, "bayer_texture")) return 10; return -1; }
    return -1;
}
static void guf(GLuint p, GLint l, float *v) { (void)p; if (l == 1) { v[0] = 4096; v[1] = 3072; v[2] = 1.0f / 4096; v[3] = 1.0f / 3072; } else if (l == 2) { v[0] = 3; v[1] = 0; v[2] = 12; v[3] = 1; } else if (l == 3) { v[0] = -0.25f; v[1] = 0.5f; } }
static void gui(GLuint p, GLint l, GLint *v) { (void)p; if (l == 4) { v[0] = 2; v[1] = 0; } else if (l == 10) v[0] = 1; else if (l == 11) v[0] = 2; }
static void at(GLenum u) { active = (int)u; }
static void gtp(GLenum t, GLenum p, GLint *v) { (void)t; *v = p == 0x2801 ? 0x2601 : 0x2600; }
static void gtlp(GLenum t, GLint lv, GLenum p, GLint *v) { (void)t; (void)lv; *v = p == 0x1000 ? 4096 : p == 0x1001 ? 3072 : 0x8D7C; }
static void da(GLenum m, GLint f, GLsizei c) { (void)m; (void)f; (void)c; draws++; }
static GLuint last_sh; static char last_src[200000];
static void ss(GLuint sh, GLsizei c, const GLchar *const *s, const GLint *l) { (void)c; last_sh = sh; memcpy(last_src, s[0], l ? (size_t)l[0] : strlen(s[0])); last_src[l ? l[0] : (int)strlen(s[0])] = 0; }
static void cs(GLuint sh) { (void)sh; }
int main(void) {
    int fails = 0;
#define CHECK(c, m) do { if (!(c)) { printf("FAIL %s\n", m); fails++; } else printf("PASS %s\n", m); } while (0)
    x239_test_set((void *)da, 0, (void *)giv, 0, 0, 0, 0, 0);
    x240_test_set((void *)gul, (void *)guf, (void *)gui, (void *)at, (void *)gtp, (void *)gtlp, 0);
    x239_on = 0; x240_cap_on = 1;
    x239_test_da(4, 0, 3); prog = 8; x239_test_da(4, 0, 3); prog = 99; x239_test_da(4, 0, 3);
    CHECK(draws == 3, "draws pass through (split off)");
    CHECK(active == 0x84C3, "active texture restored");
    int n = x240_format();
    printf("%s\n", x240_txt);
    CHECK(n > 0 && strstr(x240_txt, "MERGE src n=0") && strstr(x240_txt, "draws=1 prog=7 vp=0,0,8192,6144 fbo=5"), "merge draw captured");
    CHECK(strstr(x240_txt, "tex_size=4096,3072,2.44141e-4,3.25521e-4") != 0, "tex_size formatted (6 significant digits)");
    CHECK(strstr(x240_txt, "frame_info=3,0,12,1") && strstr(x240_txt, "cov_range_b=-0.25,0.5,0,0"), "frame_info / cov_range_b");
    CHECK(strstr(x240_txt, "kernel_covariance_texture[u2 id42 4096x3072 fmt0x00008d7c min0x00002601 mag0x00002600 smp0]") != 0, "sampler texture info");
    CHECK(strstr(x240_txt, "EXT src n=0 len=0") && strstr(x240_txt, "crop_offset=2,0"), "extraction crop_offset");
    CHECK(strstr(x240_txt, "GUIDE src n=0 len=0 fnv=0x00000000 def=0x00000000 draws=0") != 0, "no guide draws");
    x240_format(); CHECK(strstr(x240_txt, "MERGE src n=0 len=0 fnv=0x00000000 def=0x00000000 draws=0") != 0, "draws reset after a report");
    /* source records + dump flag */
    x217_test_set((void *)ss, (void *)cs, 0, 0); x217_on = 1; x240_flags = 16;
    const char *src = "#version 320 es\n#define ANDROID\n#define QUAD_BAYER\n#define BAYER_RGGB\n#define COPY_16BIT_EXTRACTED_BAYER_TEX\nvec4 GetFourPixelsFromPacked16(in vec2 pos){return vec4(0.0);}\nvoid main(){}\n";
    x217_test_ss(3, 1, &src, 0);
    CHECK(x240_src_n[0] == 1 && x240_src_def[0] == (1 | 2 | 32 | 128) && x240_src_dumped[0] == 1, "extraction source: kind, defines, dumped");
    x240_format(); printf("%s\n", x240_txt);
    CHECK(strstr(x240_txt, "EXT src n=1 len=") && strstr(x240_txt, "def=0x000000a3 dump=1") != 0, "source record in text");
    printf(fails ? "%d FAILED\n" : "test_c240 OK\n", fails);
    return fails != 0;
}

/* Old and new quad kernel on a real GLES driver (Mesa, surfaceless): the same random photosites, places, kernels and frame weights; both outputs read back as 32-bit floats.
 * cc -O2 kernel474.c -lEGL -lGLESv2 -lm -o k && ./k native.glsl old.glsl new.glsl      native.glsl = GCam's GetKernelWeight + 3x3 kernel, taken from its library (not in this repo) */
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl31.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
enum { TW = 256, TH = 192, OW = 512, OH = 384 };
static char *rd(const char *f) { FILE *h = fopen(f, "rb"); if (!h) { perror(f); exit(2); } fseek(h, 0, 2); long n = ftell(h); rewind(h); char *b = calloc(n + 1, 1); fread(b, 1, n, h); fclose(h); return b; }
static char *sub(const char *s, const char *a, const char *b) { const char *p = strstr(s, a); if (!p) { fprintf(stderr, "no %s\n", a); exit(2); } char *o = malloc(strlen(s) + strlen(b) + 1); sprintf(o, "%.*s%s%s", (int)(p - s), s, b, p + strlen(a)); return o; }
static GLuint sh(GLenum t, const char *s) { GLuint x = glCreateShader(t); glShaderSource(x, 1, &s, 0); glCompileShader(x); GLint ok; glGetShaderiv(x, GL_COMPILE_STATUS, &ok); if (!ok) { char l[4000]; glGetShaderInfoLog(x, 4000, 0, l); fprintf(stderr, "%s\n", l); exit(3); } return x; }
static GLuint prog(const char *defs, const char *nat, const char *ours) {
    static const char *head = "precision highp float; precision highp int; precision highp sampler2D;\nuniform sampler2D bayer_texture; uniform sampler2D par; uniform vec4 tex_size; uniform vec4 gains; uniform vec4 black_levels_times_gains;\n"
        "layout(location = 0) out vec4 o0; layout(location = 1) out vec4 o1; float x96_fw = 1.0;\n#define X96_FWMIN 0.95\n";
    static const char *mainf = "\nvoid main() { ivec2 i = ivec2(gl_FragCoord.xy); vec4 a = texelFetch(par, i, 0), b = texelFetch(par, i + ivec2(512, 0), 0); vec3 v, w; x96_fw = a.w;\n"
        "SampleNeighborhoodRBF(b.xy, a.xyz, v, w); v *= a.w; w *= a.w; o0 = vec4(v, w.r); o1 = vec4(w.gb, 0.0, 0.0); }\n";
    char *n = sub(nat, "void SampleNeighborhoodRBF(", "void X96NatSampleNeighborhoodRBF("), *s = malloc(strlen(n) + strlen(ours) + 9000);
    sprintf(s, "#version 310 es\n%s\n#define ANDROID\n#define QUAD_BAYER\n%s%s\n%s%s", defs, head, n, ours, mainf);
    GLuint p = glCreateProgram(); glAttachShader(p, sh(GL_VERTEX_SHADER, "#version 310 es\nvoid main() { vec2 p = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 4.0 - 1.0; gl_Position = vec4(p, 0.0, 1.0); }")); glAttachShader(p, sh(GL_FRAGMENT_SHADER, s)); glLinkProgram(p);
    GLint ok; glGetProgramiv(p, GL_LINK_STATUS, &ok); if (!ok) { char l[4000]; glGetProgramInfoLog(p, 4000, 0, l); fprintf(stderr, "link %s\n", l); exit(3); } free(s); return p;
}
static float u(void) { return rand() / (RAND_MAX + 1.0f); }
static GLuint tex(int w, int h, GLenum f, const float *d, int unit) { GLuint t; glGenTextures(1, &t); glActiveTexture(GL_TEXTURE0 + unit); glBindTexture(GL_TEXTURE_2D, t); glTexStorage2D(GL_TEXTURE_2D, 1, f, w, h); if (d) glTexSubImage2D(GL_TEXTURE_2D, 0, 0, 0, w, h, GL_RGBA, GL_FLOAT, d); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST); return t; }
/* the same formula in double precision (RGGB): colour per channel, or 0 when it is not defined there */
static int exact(const float *ra, const float *q, const float *p, double al, double lin, double out[3]) {
    const double G[4] = {.001403f, .001043f, .001043f, .002984f}, K[4] = {-.089807f, -.066736f, -.066736f, -.190954f};
    double c0 = p[0], c1 = p[1], c2 = p[2], h = .5 * (c0 + c1), qq = sqrt(fmax(.25 * (c0 - c1) * (c0 - c1) + c2 * c2, 0)), l1 = h + qq, l2 = fmax(h - qq, 0), ux, uy;
    if (fabs(c2) > 1e-6) { ux = l1 - c1; uy = c2; double z = hypot(ux, uy); ux /= z; uy /= z; } else { ux = c0 >= c1; uy = !ux; }
    double b = l2 * (1 + (al - 1) * (l1 - l2) / fmax(l1 + l2, 1e-6)), kx = l1 * ux * ux + b * uy * uy, ky = l1 * uy * uy + b * ux * ux, kz = (l1 - b) * ux * uy;
    double tx = q[0] * (TW * 2.0) - 1, ty = q[1] * (TH * 2.0) - 1, w[3] = {0}, s[3] = {0}, X[3] = {0}, Y[3] = {0}, xx = 0, yy = 0, xy = 0, lo[3] = {1e30, 1e30, 1e30}, hi[3] = {-1e30, -1e30, -1e30}, wt[25], v[25], ddx[25], ddy[25]; int n = 0, cx = floor(tx), cy = floor(ty), ch[25];
    for (int y = -2; y <= 2; y++) for (int x = -2; x <= 2; x++) { int px = cx + x, py = cy + y, vx = px + ((px & 3) + 1) / 2, vy = py + ((py & 3) + 1) / 2; if (vx < 2 || vy < 2 || vx >= 2 * TW || vy >= 2 * TH) continue;
        int i = (vy & 1) << 1 | (vx & 1), o = (i + 1) / 2; double dx = px + .5 - tx, dy = py + .5 - ty, k = exp2(-.5 * (dx * dx * kx + dy * dy * ky + 2 * dx * dy * kz)) + .00005, a = ra[((vy >> 1) * TW + (vx >> 1)) * 4 + i] * G[i] + K[i];
        w[o] += k; s[o] += k * a; X[o] += k * dx; Y[o] += k * dy; lo[o] = fmin(lo[o], a); hi[o] = fmax(hi[o], a); if (o == 1) { wt[n] = k; v[n] = a; ddx[n] = dx; ddy[n++] = dy; } }
    if (!(w[0] > 0 && w[1] > 0 && w[2] > 0)) return 0;
    double m = s[1] / w[1], mx = X[1] / w[1], my = Y[1] / w[1], xv = 0, yv = 0, vv = 0; for (int i = 0; i < n; i++) { double x = ddx[i] - mx, y = ddy[i] - my, a = v[i] - m; xx += wt[i] * x * x; yy += wt[i] * y * y; xy += wt[i] * x * y; xv += wt[i] * x * a; yv += wt[i] * y * a; vv += wt[i] * a * a; }
    double d = xx * yy - xy * xy, gx = 0, gy = 0; if (fabs(d / (1e-4 * w[1] * w[1]) - 1) < 1e-3) return 0;      /* on the edge of the rule itself */
    if (d > 1e-4 * w[1] * w[1] && p[3] >= .95f) { gx = (yy * xv - xy * yv) / d; gy = (xx * yv - xy * xv) / d; double f = fmin(1, fmax(0, (gx * xv + gy * yv) / fmax(vv, 1e-12))); gx *= f * lin; gy *= f * lin; }
    for (int o = 0; o < 3; o++) out[o] = fmin(hi[o], fmax(lo[o], s[o] / w[o] - gx * X[o] / w[o] - gy * Y[o] / w[o])); return 1;
}
static double run(GLuint p, float *a, float *b, int reps) {
    glUseProgram(p); glUniform1i(glGetUniformLocation(p, "bayer_texture"), 0); glUniform1i(glGetUniformLocation(p, "par"), 1); glUniform4f(glGetUniformLocation(p, "tex_size"), TW, TH, 1.f / TW, 1.f / TH);
    glUniform4f(glGetUniformLocation(p, "gains"), .001403f, .001043f, .001043f, .002984f); glUniform4f(glGetUniformLocation(p, "black_levels_times_gains"), -.089807f, -.066736f, -.066736f, -.190954f);
    struct timespec s, e; clock_gettime(CLOCK_MONOTONIC, &s); for (int i = 0; i < reps; i++) { glDrawArrays(GL_TRIANGLES, 0, 3); glFinish(); } clock_gettime(CLOCK_MONOTONIC, &e);
    if (a) { glReadBuffer(GL_COLOR_ATTACHMENT0); glReadPixels(0, 0, OW, OH, GL_RGBA, GL_FLOAT, a); glReadBuffer(GL_COLOR_ATTACHMENT1); glReadPixels(0, 0, OW, OH, GL_RGBA, GL_FLOAT, b); } if (glGetError()) { fprintf(stderr, "GL error\n"); exit(4); }
    return ((e.tv_sec - s.tv_sec) * 1e3 + (e.tv_nsec - s.tv_nsec) / 1e6) / reps;
}
int main(int c, char **v) {
    EGLDisplay d = eglGetPlatformDisplay(EGL_PLATFORM_SURFACELESS_MESA, EGL_DEFAULT_DISPLAY, 0); eglInitialize(d, 0, 0); eglBindAPI(EGL_OPENGL_ES_API); EGLint ca[] = {EGL_CONTEXT_MAJOR_VERSION, 3, EGL_CONTEXT_MINOR_VERSION, 1, EGL_NONE};
    EGLContext x = eglCreateContext(d, EGL_NO_CONFIG_KHR, 0, ca); if (!eglMakeCurrent(d, EGL_NO_SURFACE, EGL_NO_SURFACE, x)) return 5; printf("%s\n", glGetString(GL_RENDERER));
    char *nat = rd(v[1]), *old = rd(v[2]), *neu = rd(v[3]); static float ra[TW * TH * 4], pa[OW * 2 * OH * 4], A[OW * OH * 4], B[OW * OH * 4], C[OW * OH * 4], D[OW * OH * 4]; GLuint fb; glGenFramebuffers(1, &fb); glBindFramebuffer(GL_FRAMEBUFFER, fb);
    for (int k = 0; k < 2; k++) glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0 + k, GL_TEXTURE_2D, tex(OW, OH, GL_RGBA32F, 0, 2 + k), 0); GLenum db[] = {GL_COLOR_ATTACHMENT0, GL_COLOR_ATTACHMENT1}; glDrawBuffers(2, db);
    if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE) return 6; glViewport(0, 0, OW, OH); GLuint vao; glGenVertexArrays(1, &vao); glBindVertexArray(vao); int bad = 0;
    const char *by[] = {"BAYER_RGGB", "BAYER_BGGR", "BAYER_GRBG", "BAYER_GBRG"}, *opt[] = {"", "#define X96_ALONG 1.0\n", "#define X96_GLIN 0.0\n#define X96_CLIN 0.0\n", "#define X96_O 1\n"}; double t0 = 0, t1 = 0;
    for (int b = 0; b < 4; b++) for (int o = 0; o < 4; o++) for (int s = 0; s < 3; s++) {
        srand(1000 * b + 10 * o + s);
        for (int y = 0; y < TH; y++) for (int xx = 0; xx < TW; xx++) for (int k = 0; k < 4; k++) ra[(y * TW + xx) * 4 + k] = floorf(s == 0 ? 64 + 959 * u() : s == 1 ? 300 + 200 * sinf(xx * .7f + y * .4f) + 20 * u() : 64 + (xx / 16 + y / 16) % 2 * 900 + 8 * u());
        for (int y = 0; y < OH; y++) for (int xx = 0; xx < OW; xx++) { float *p = pa + (y * OW * 2 + xx) * 4, *q = p + OW * 4, l1 = expf(5 * u() - 1.5f), l2 = l1 * (u() < .2f ? 1 : u()), a = 6.2832f * u(), cs = cosf(a), sn = sinf(a);
            p[0] = l1 * cs * cs + l2 * sn * sn; p[1] = l1 * sn * sn + l2 * cs * cs; p[2] = (l1 - l2) * cs * sn; float r = u(); p[3] = r < .1f ? 0 : r < .3f ? u() : 1; q[0] = u() < .02f ? u() * .02f + (u() < .5f) * .98f : (xx + .5f + 4 * u() - 2) / OW; q[1] = (y + .5f + 4 * u() - 2) / OH; q[2] = q[3] = 0; }
        GLuint t[2] = {tex(TW, TH, GL_RGBA16F, ra, 0), tex(OW * 2, OH, GL_RGBA32F, pa, 1)}; char df[200]; sprintf(df, "#define %s\n%s", by[b], opt[o]); glFinish();
        GLuint p0 = prog(df, nat, old), p1 = prog(df, nat, neu); double a = run(p0, A, B, o ? 1 : 6), e = run(p1, C, D, o ? 1 : 6); if (!o) t0 += a, t1 += e;
        double mw = 0, se[2] = {0}, me[2] = {0}; long n = 0, wrong = 0, big[2] = {0}, same = 0;
        for (int i = 0; i < OW * OH; i++) { double w[3] = {A[i * 4 + 3], B[i * 4], B[i * 4 + 1]}, z[3] = {C[i * 4 + 3], D[i * 4], D[i * 4 + 1]}, x[3]; const float *p = pa + ((i / OW) * OW * 2 + i % OW) * 4; int ok = b == 0 && exact(ra, p + OW * 4, p, o == 1 ? 1 : .5, o != 2, x);
            for (int k = 0; k < 3; k++) { same += A[i * 4 + k] == C[i * 4 + k] && w[k] == z[k]; if (w[k] <= 0 || z[k] <= 0) { if (w[k] != z[k] || A[i * 4 + k] != C[i * 4 + k]) wrong++; continue; } mw = fmax(mw, fabs(w[k] - z[k]) / w[k]); if (b) x[k] = A[i * 4 + k] / w[k]; else if (!ok) continue;
                double e[2] = {fabs(A[i * 4 + k] / w[k] - x[k]) * 1023, fabs(C[i * 4 + k] / z[k] - x[k]) * 1023}; n++; for (int u = 0; u < 2; u++) { if (!(e[u] < 1e9)) wrong++; se[u] += e[u] * e[u]; me[u] = fmax(me[u], e[u]); big[u] += e[u] > .05; } } }
        int f = wrong || mw > 1e-3 || (b == 0 && (sqrt(se[1] / n) > sqrt(se[0] / n) + 1e-4 || big[1] > big[0] + 5)) || (b && big[1] > n / 20) || (o == 3 && same != OW * OH * 3L); bad += f;
        if (f || b == 0) printf("%s %s%s opt %d scene %d: %s; weights within %.0e; error against exact maths, in 1/1023 of white: old rms %.4f max %.2f, more than 0.05: %ld; new rms %.4f max %.2f, %ld (of %ld)\n", f ? "WRONG" : "ok   ", by[b], "", o, s, same == OW * OH * 3L ? "bit for bit the old one" : "", mw, sqrt(se[0] / n), me[0], big[0], sqrt(se[1] / n), me[1], big[1], n);
        glDeleteTextures(2, t); glDeleteProgram(p0); glDeleteProgram(p1);
    }
    printf("%s; time per draw %.1f -> %.1f ms (x%.2f)\n", bad ? "WRONG" : "ALL OK", t0 / 12, t1 / 12, t0 / t1); return bad != 0;
}

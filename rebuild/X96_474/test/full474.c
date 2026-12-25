/* two complete merge programs (files), the same frame: photosites, flow, rejection and kernel textures as in the capture of his phone (X96_240); both render targets compared. Used by full474.py */
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl32.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
enum { TW = 320, TH = 240, OW = 640, OH = 480 };
static char *rd(const char *f) { FILE *h = fopen(f, "rb"); if (!h) { perror(f); exit(2); } fseek(h, 0, 2); long n = ftell(h); rewind(h); char *b = calloc(n + 1, 1); fread(b, 1, n, h); fclose(h); return b; }
static GLuint sh(GLenum t, const char *s) { GLuint x = glCreateShader(t); glShaderSource(x, 1, &s, 0); glCompileShader(x); GLint ok; glGetShaderiv(x, GL_COMPILE_STATUS, &ok); if (!ok) { char l[900]; glGetShaderInfoLog(x, 900, 0, l); printf("%s\n", l); exit(3); } return x; }
static float u(void) { return rand() / (RAND_MAX + 1.0f); }
static void tex(int unit, int w, int h, GLenum f, const float *d, GLenum fl) { GLuint t; glGenTextures(1, &t); glActiveTexture(GL_TEXTURE0 + unit); glBindTexture(GL_TEXTURE_2D, t); glTexStorage2D(GL_TEXTURE_2D, 1, f, w, h);
    if (f == GL_RGB10_A2) { unsigned *q = malloc(w * h * 4); for (int i = 0; i < w * h; i++) q[i] = (unsigned)(d[i * 4] * 1023) | (unsigned)(d[i * 4 + 1] * 1023) << 10 | (unsigned)(d[i * 4 + 2] * 1023) << 20; glTexSubImage2D(GL_TEXTURE_2D, 0, 0, 0, w, h, GL_RGBA, GL_UNSIGNED_INT_2_10_10_10_REV, q); free(q); }
    else if (d) glTexSubImage2D(GL_TEXTURE_2D, 0, 0, 0, w, h, GL_RGBA, GL_FLOAT, d); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, fl); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, fl); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE); }
int main(int c, char **v) {
    EGLDisplay d = eglGetPlatformDisplay(EGL_PLATFORM_SURFACELESS_MESA, EGL_DEFAULT_DISPLAY, 0); eglInitialize(d, 0, 0); eglBindAPI(EGL_OPENGL_ES_API); EGLint ca[] = {EGL_CONTEXT_MAJOR_VERSION, 3, EGL_CONTEXT_MINOR_VERSION, 2, EGL_NONE};
    if (!eglMakeCurrent(d, EGL_NO_SURFACE, EGL_NO_SURFACE, eglCreateContext(d, EGL_NO_CONFIG_KHR, 0, ca))) return 5; srand(7);
    float *ba = malloc(TW * TH * 16), *co = malloc(TW * TH * 16), fl[64] = {0}, re[16 * 12 * 4]; static float P[2][2][OW * OH * 4];
    for (int y = 0; y < TH; y++) for (int x = 0; x < TW; x++) for (int k = 0; k < 4; k++) { ba[(y * TW + x) * 4 + k] = floorf(64 + (x < TW / 3 ? 400 + 300 * sinf(x * .9f + y * .3f) : x < 2 * TW / 3 ? 120 : (x / 12 + y / 9) % 2 * 700) + 25 * u()); co[(y * TW + x) * 4 + k] = k < 2 ? .02f + .7f * u() * u() : .33f + .3f * (u() - .5f); }
    for (int i = 0; i < 16; i++) { fl[i * 4] = (u() - .5f) * 6 / OW; fl[i * 4 + 1] = (u() - .5f) * 6 / OH; } for (int i = 0; i < 16 * 12; i++) { float r = u(); re[i * 4] = r < .2f ? 0 : r < .5f ? u() : 1; re[i * 4 + 1] = re[i * 4 + 2] = re[i * 4 + 3] = 0; }
    tex(0, TW, TH, GL_RGBA16F, ba, GL_NEAREST); tex(1, 4, 4, GL_RGBA16F, fl, GL_LINEAR); tex(2, TW, TH, GL_RGB10_A2, co, GL_LINEAR); tex(3, 16, 12, GL_RGBA16F, re, GL_LINEAR);
    GLuint fb, va; glGenFramebuffers(1, &fb); glBindFramebuffer(GL_FRAMEBUFFER, fb); for (int k = 0; k < 2; k++) { tex(6 + k, OW, OH, GL_RGBA32F, 0, GL_NEAREST); GLint t; glGetIntegerv(GL_TEXTURE_BINDING_2D, &t); glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0 + k, GL_TEXTURE_2D, t, 0); }
    GLenum db[] = {GL_COLOR_ATTACHMENT0, GL_COLOR_ATTACHMENT1}; glDrawBuffers(2, db); if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE) return 6; glViewport(0, 0, OW, OH); glGenVertexArrays(1, &va); glBindVertexArray(va); double ms[2];
    for (int k = 0; k < 2; k++) {
        GLuint p = glCreateProgram(); glAttachShader(p, sh(GL_VERTEX_SHADER, "#version 320 es\nout highp vec2 tex_coord; void main() { vec2 p = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2.0; tex_coord = p; gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0); }")); glAttachShader(p, sh(GL_FRAGMENT_SHADER, rd(v[1 + k]))); glLinkProgram(p); GLint ok; glGetProgramiv(p, GL_LINK_STATUS, &ok); if (!ok) { char l[900]; glGetProgramInfoLog(p, 900, 0, l); printf("link %s\n", l); return 3; }
        glUseProgram(p);
#define U(n) glGetUniformLocation(p, n)
        glUniform1i(U("bayer_texture"), 0); glUniform1i(U("flow_texture"), 1); glUniform1i(U("kernel_covariance_texture"), 2); glUniform1i(U("rejection_texture"), 3); glUniform4f(U("tex_size"), TW, TH, 1.f / TW, 1.f / TH); glUniform4f(U("frame_info"), 19, 0, 20, 1); glUniform4f(U("flow_scale_offset"), 1, 1, 0, 0);
        glUniform4f(U("cov_range_rg"), .367188f, 24.4477f, .367188f, 25.6845f); glUniform2f(U("cov_range_b"), -6.97557f, 14.0021f); glUniform4f(U("frame_border_padded"), .75f / OW, .75f / OH, 1 - .75f / OW, 1 - .75f / OH); glUniform4f(U("gains"), .001403f, .001043f, .001043f, .002984f); glUniform4f(U("black_levels_times_gains"), -.089807f, -.066736f, -.066736f, -.190954f);
        glClearColor(9, 9, 9, 9); glClear(GL_COLOR_BUFFER_BIT); struct timespec s, e; clock_gettime(CLOCK_MONOTONIC, &s); for (int i = 0; i < 8; i++) { glDrawArrays(GL_TRIANGLES, 0, 3); glFinish(); } clock_gettime(CLOCK_MONOTONIC, &e); ms[k] = ((e.tv_sec - s.tv_sec) * 1e3 + (e.tv_nsec - s.tv_nsec) / 1e6) / 8;
        for (int a = 0; a < 2; a++) { glReadBuffer(GL_COLOR_ATTACHMENT0 + a); glReadPixels(0, 0, OW, OH, GL_RGBA, GL_FLOAT, P[k][a]); } if (glGetError()) return 4;
    }
    long n = 0, zero = 0, bad = 0, big = 0; double w = 0, se = 0, mx = 0; for (int i = 0; i < OW * OH; i++) for (int k = 0; k < 3; k++) { float wa = k ? P[0][1][i * 4 + k - 1] : P[0][0][i * 4 + 3], wb = k ? P[1][1][i * 4 + k - 1] : P[1][0][i * 4 + 3], a = P[0][0][i * 4 + k], b = P[1][0][i * 4 + k]; n++;
        if (wa == 0 || wb == 0) { zero++; bad += wa != wb || a != b; continue; } w = fmax(w, fabs(wa - wb) / wa); double q = fabs(a / wa - b / wb) * 1023; bad += !(q < 1e9); se += q * q; mx = fmax(mx, q); big += q > .5; }
    printf("weights within %.0e, colour rms %.4f, max %.2f of 1023, over 0.5: %ld of %ld (%ld nothing added); %.1f -> %.1f ms", w, sqrt(se / n), mx, big, n, zero, ms[0], ms[1]); return bad || w > 1e-3 || big > n / 500 || sqrt(se / n) > .1;
}

/* GCam's own first step of the merge on packed 10-bit frames, as in DB's log (texture GL_R8, 5120 bytes a row for 4096 pixels), compiled for 16 bits (as LMC's setting makes it) and for 10 bits. Used by depth022.py */
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl32.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char *rd(const char *f) { FILE *h = fopen(f, "rb"); if (!h) exit(2); fseek(h, 0, 2); long n = ftell(h); rewind(h); char *b = calloc(n + 1, 1); if (fread(b, 1, n, h) != (size_t)n) exit(2); fclose(h); return b; }
static GLuint sh(GLenum t, const char *s) { GLuint x = glCreateShader(t); glShaderSource(x, 1, &s, 0); glCompileShader(x); GLint ok; glGetShaderiv(x, GL_COMPILE_STATUS, &ok); if (!ok) { char l[2000]; glGetShaderInfoLog(x, 2000, 0, l); puts(l); exit(3); } return x; }
int main(int c, char **v) {      /* v[1] 16-bit program, v[2] 10-bit program, v[3] width, v[4] bytes a row */
    int W = atoi(v[3]), S = atoi(v[4]), H = 96; EGLDisplay d = eglGetPlatformDisplay(EGL_PLATFORM_SURFACELESS_MESA, EGL_DEFAULT_DISPLAY, 0); eglInitialize(d, 0, 0); eglBindAPI(EGL_OPENGL_ES_API);
    EGLint ca[] = {EGL_CONTEXT_MAJOR_VERSION, 3, EGL_CONTEXT_MINOR_VERSION, 2, EGL_NONE}; if (!eglMakeCurrent(d, EGL_NO_SURFACE, EGL_NO_SURFACE, eglCreateContext(d, EGL_NO_CONFIG_KHR, 0, ca))) return 5;
    unsigned short *q = malloc(W * H * 2); unsigned char *b = calloc(S * H, 1); srand(5); (void)c;
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { int g = 64 + (x * 700) / W + rand() % 200; q[y * W + x] = g > 1023 ? 1023 : g; }
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { int p = q[y * W + x]; b[y * S + x / 4 * 5 + x % 4] = p >> 2; b[y * S + x / 4 * 5 + 4] |= (p & 3) << (x % 4 * 2); }
    GLuint t, o, fb, va; glGenTextures(1, &t); glBindTexture(GL_TEXTURE_2D, t); glPixelStorei(GL_UNPACK_ALIGNMENT, 1); glTexImage2D(GL_TEXTURE_2D, 0, GL_R8, S, H, 0, GL_RED, GL_UNSIGNED_BYTE, b);
    for (int i = 0; i < 2; i++) glTexParameteri(GL_TEXTURE_2D, i ? GL_TEXTURE_MIN_FILTER : GL_TEXTURE_MAG_FILTER, GL_NEAREST); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
    glActiveTexture(GL_TEXTURE1); glGenTextures(1, &o); glBindTexture(GL_TEXTURE_2D, o); glTexStorage2D(GL_TEXTURE_2D, 1, GL_RGBA32F, W / 2, H / 2); glGenFramebuffers(1, &fb); glBindFramebuffer(GL_FRAMEBUFFER, fb); glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, o, 0);
    if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE) return 6; glViewport(0, 0, W / 2, H / 2); glGenVertexArrays(1, &va); glBindVertexArray(va); float *r = malloc(W * H * 4);
    for (int k = 0; k < 2; k++) {
        GLuint p = glCreateProgram(); glAttachShader(p, sh(GL_VERTEX_SHADER, "#version 320 es\nout highp vec2 tex_coord; void main() { vec2 p = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2.0; tex_coord = p; gl_Position = vec4(p * 2.0 - 1.0, 0, 1); }"));
        glAttachShader(p, sh(GL_FRAGMENT_SHADER, rd(v[1 + k]))); glLinkProgram(p); GLint ok; glGetProgramiv(p, GL_LINK_STATUS, &ok); if (!ok) return 7; glUseProgram(p);
        glUniform1i(glGetUniformLocation(p, "bayer_texture"), 0); glUniform4f(glGetUniformLocation(p, "tex_size"), W, H, 1.f / W, 1.f / H); int u = glGetUniformLocation(p, "full_packed_bayer_input_size"); glUniform4f(u, S, H, 1.f / S, 1.f / H); glUniform2i(glGetUniformLocation(p, "crop_offset"), 0, 0);
        glClearColor(-1, -1, -1, -1); glClear(GL_COLOR_BUFFER_BIT); while (glGetError()); glDrawArrays(GL_TRIANGLES, 0, 3); glFinish(); int e = glGetError(); glReadPixels(0, 0, W / 2, H / 2, GL_RGBA, GL_FLOAT, r);
        long bad = 0, white = 0; double lo = 1e30, hi = -1e30; for (int y = 0; y < H / 2; y++) for (int x = 0; x < W / 2; x++) for (int m = 0; m < 4; m++) { float g = r[(y * (W / 2) + x) * 4 + m]; bad += !(fabs(g - q[(y * 2 + (m >> 1)) * W + x * 2 + (m & 1)]) < .01); white += !(g < 1023); lo = fmin(lo, g); hi = fmax(hi, g); }
        printf("%s %d x %d, %d bytes a row: %ld of %d photosites wrong, %ld at or over white, from %.3g to %.3g%s, size of the packed frame %s\n", k ? "10 bits" : "16 bits", W, H, S, bad, W * H, white, lo, hi, e ? " (GL error)" : "", u < 0 ? "not used" : "used"); if (k && bad) return 1;
    } return 0;
}

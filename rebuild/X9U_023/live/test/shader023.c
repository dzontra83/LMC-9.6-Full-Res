/* one fragment shader over a picture: vs fs W H in.rgba w h out.rgba haze gain amount m0..m8. Used by shader023.py */
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl3.h>
#include <stdio.h>
#include <stdlib.h>
static char *rd(const char *f) { FILE *h = fopen(f, "rb"); if (!h) exit(2); fseek(h, 0, 2); long n = ftell(h); rewind(h); char *b = calloc(n + 1, 1); if (fread(b, 1, n, h) != (size_t)n) exit(2); fclose(h); return b; }
int main(int c, char **v) {
    int W = atoi(v[3]), H = atoi(v[4]), w = atoi(v[6]), h = atoi(v[7]); (void)c; EGLDisplay d = eglGetPlatformDisplay(EGL_PLATFORM_SURFACELESS_MESA, EGL_DEFAULT_DISPLAY, 0); eglInitialize(d, 0, 0); eglBindAPI(EGL_OPENGL_ES_API); EGLint a[] = {EGL_CONTEXT_CLIENT_VERSION, 3, EGL_NONE};
    if (!eglMakeCurrent(d, EGL_NO_SURFACE, EGL_NO_SURFACE, eglCreateContext(d, EGL_NO_CONFIG_KHR, 0, a))) return 5; GLuint p = glCreateProgram();
    for (int i = 0; i < 2; i++) { GLuint s = glCreateShader(i ? GL_FRAGMENT_SHADER : GL_VERTEX_SHADER); const char *t = rd(v[1 + i]); glShaderSource(s, 1, &t, 0); glCompileShader(s); GLint k; glGetShaderiv(s, GL_COMPILE_STATUS, &k); if (!k) { char l[2000]; glGetShaderInfoLog(s, 2000, 0, l); puts(l); return 3; } glAttachShader(p, s); }
    glLinkProgram(p); GLint k; glGetProgramiv(p, GL_LINK_STATUS, &k); if (!k) return 4; glUseProgram(p); GLuint t[2], f; glGenTextures(2, t);
    for (int i = 0; i < 2; i++) { glActiveTexture(GL_TEXTURE0 + 2 * i); glBindTexture(GL_TEXTURE_2D, t[i]); glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA8, i ? w : W, i ? h : H, 0, GL_RGBA, GL_UNSIGNED_BYTE, i ? 0 : rd(v[5])); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE); glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE); }
    glGenFramebuffers(1, &f); glBindFramebuffer(GL_FRAMEBUFFER, f); glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, t[1], 0); glViewport(0, 0, w, h); float m[9]; for (int i = 0; i < 9; i++) m[i] = atof(v[12 + i]);
    glUniform1i(glGetUniformLocation(p, "cam"), 0); glUniform1i(glGetUniformLocation(p, "lut"), 1); glUniform1f(glGetUniformLocation(p, "haze"), atof(v[9])); glUniform1f(glGetUniformLocation(p, "gain"), atof(v[10])); glUniform1f(glGetUniformLocation(p, "amount"), atof(v[11])); glUniformMatrix3fv(glGetUniformLocation(p, "mat"), 1, 1, m);
    glDrawArrays(GL_TRIANGLE_STRIP, 0, 4); unsigned char *o = malloc(w * h * 4); glReadPixels(0, 0, w, h, GL_RGBA, GL_UNSIGNED_BYTE, o); if (glGetError()) return 6; FILE *q = fopen(v[8], "wb"); fwrite(o, 1, w * h * 4, q); fclose(q); return 0;
}

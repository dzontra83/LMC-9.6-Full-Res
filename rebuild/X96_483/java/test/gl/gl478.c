/* android.opengl for the test of X96Merge478 on a computer: the same calls on its own EGL / GLES driver. Written by hand (EGL) and from the list of functions (GL).
 * FAULT=... changes the shader texts on their way to the driver, see fault() */
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl31.h>
#include <jni.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#define E(r, n, ...) JNIEXPORT r JNICALL Java_android_opengl_EGL14_##n(JNIEnv *env, jclass cls, ##__VA_ARGS__)
#define G(r, n, ...) JNIEXPORT r JNICALL Java_android_opengl_GLES30_##n(JNIEnv *env, jclass cls, ##__VA_ARGS__)
#define D(x) ((EGLDisplay) (x))
E(jlong, display) { return (jlong) eglGetPlatformDisplay(EGL_PLATFORM_SURFACELESS_MESA, EGL_DEFAULT_DISPLAY, 0); }
E(jboolean, init, jlong d) { return eglInitialize(D(d), 0, 0) && eglBindAPI(EGL_OPENGL_ES_API); }
E(jstring, query, jlong d, jint n) { return (*env)->NewStringUTF(env, eglQueryString(D(d), n)); }
E(jlong, config, jlong d, jintArray a) { jint *p = (*env)->GetIntArrayElements(env, a, 0); EGLConfig c = 0; EGLint n = 0; eglChooseConfig(D(d), p, &c, 1, &n); (*env)->ReleaseIntArrayElements(env, a, p, 0); return n ? (jlong) c : 0; }
E(jlong, context, jlong d, jlong c, jintArray a) { jint *p = (*env)->GetIntArrayElements(env, a, 0); jlong r = (jlong) eglCreateContext(D(d), (EGLConfig) c, 0, p); (*env)->ReleaseIntArrayElements(env, a, p, 0); return r; }
E(jlong, pbuffer, jlong d, jlong c, jintArray a) { jint *p = (*env)->GetIntArrayElements(env, a, 0); jlong r = (jlong) eglCreatePbufferSurface(D(d), (EGLConfig) c, p); (*env)->ReleaseIntArrayElements(env, a, p, 0); return r; }
E(jboolean, current, jlong d, jlong a, jlong b, jlong c) { return eglMakeCurrent(D(d), (EGLSurface) a, (EGLSurface) b, (EGLContext) c); }
E(jboolean, noSurface, jlong d, jlong s) { return eglDestroySurface(D(d), (EGLSurface) s); }
E(jboolean, noContext, jlong d, jlong c) { return eglDestroyContext(D(d), (EGLContext) c); }
E(jboolean, release) { return eglReleaseThread(); }
/* the fault of the phone's driver played: FAULT="old>new|old>new", replaced everywhere in a text that holds "x96_fw" */
static char *fault(const char *s) {
    char *t = strdup(s); const char *f = getenv("FAULT"); if (!f || !strstr(s, "x96_fw")) return t; char *l = strdup(f), *q;
    for (char *r = strtok_r(l, "|", &q); r; r = strtok_r(0, "|", &q)) { char *g = strchr(r, '>'); while (g && g[1] == '=') g = strchr(g + 1, '>'); if (!g) continue; *g++ = 0; size_t a = strlen(r), b = strlen(g);
        for (char *p = t; (p = strstr(p, r)); ) { size_t i = p - t; char *u = malloc(strlen(t) + b + 1); memcpy(u, t, i); memcpy(u + i, g, b); strcpy(u + i + b, p + a); free(t); t = u; p = t + i + b; } }
    free(l); return t;
}
G(void, glGenTextures, jint n, jintArray t, jint o) { jint *p = (*env)->GetIntArrayElements(env, t, 0); glGenTextures(n, (void *) (p + o)); (*env)->ReleaseIntArrayElements(env, t, p, 0); }
G(void, glBindTexture, jint a, jint b) { glBindTexture(a, b); }
G(void, glTexStorage2D, jint a, jint b, jint c, jint d, jint e) { glTexStorage2D(a, b, c, d, e); }
G(void, glPixelStorei, jint a, jint b) { glPixelStorei(a, b); }
G(void, glTexSubImage2D, jint a, jint b, jint c, jint d, jint e, jint f, jint g, jint h, jobject p) { glTexSubImage2D(a, b, c, d, e, f, g, h, p ? (*env)->GetDirectBufferAddress(env, p) : 0); }
G(void, glTexParameteri, jint a, jint b, jint c) { glTexParameteri(a, b, c); }
G(void, glGenFramebuffers, jint n, jintArray t, jint o) { jint *p = (*env)->GetIntArrayElements(env, t, 0); glGenFramebuffers(n, (void *) (p + o)); (*env)->ReleaseIntArrayElements(env, t, p, 0); }
G(void, glBindFramebuffer, jint a, jint b) { glBindFramebuffer(a, b); }
G(void, glFramebufferTexture2D, jint a, jint b, jint c, jint d, jint e) { glFramebufferTexture2D(a, b, c, d, e); }
G(void, glDrawBuffers, jint n, jintArray t, jint o) { jint *p = (*env)->GetIntArrayElements(env, t, 0); glDrawBuffers(n, (void *) (p + o)); (*env)->ReleaseIntArrayElements(env, t, p, 0); }
G(jint, glCheckFramebufferStatus, jint a) { return glCheckFramebufferStatus(a); }
G(void, glUseProgram, jint a) { glUseProgram(a); }
G(void, glActiveTexture, jint a) { glActiveTexture(a); }
G(void, glUniform1i, jint a, jint b) { glUniform1i(a, b); }
G(jint, glGetUniformLocation, jint a, jstring s) { const char *u = (*env)->GetStringUTFChars(env, s, 0); jint r = glGetUniformLocation(a, u); (*env)->ReleaseStringUTFChars(env, s, u); return r; }
G(void, glViewport, jint a, jint b, jint c, jint d) { glViewport(a, b, c, d); }
G(void, glDrawArrays, jint a, jint b, jint c) { glDrawArrays(a, b, c); }
G(void, glDeleteFramebuffers, jint n, jintArray t, jint o) { jint *p = (*env)->GetIntArrayElements(env, t, 0); glDeleteFramebuffers(n, (void *) (p + o)); (*env)->ReleaseIntArrayElements(env, t, p, 0); }
G(void, glDeleteTextures, jint n, jintArray t, jint o) { jint *p = (*env)->GetIntArrayElements(env, t, 0); glDeleteTextures(n, (void *) (p + o)); (*env)->ReleaseIntArrayElements(env, t, p, 0); }
G(void, glDeleteProgram, jint a) { glDeleteProgram(a); }
G(jint, glCreateProgram) { return glCreateProgram(); }
G(jint, glCreateShader, jint a) { return glCreateShader(a); }
G(void, glShaderSource, jint a, jstring s) { const char *u = (*env)->GetStringUTFChars(env, s, 0); char *t = fault(u); const char *c = t; glShaderSource(a, 1, &c, 0); free(t); (*env)->ReleaseStringUTFChars(env, s, u); }
G(void, glCompileShader, jint a) { glCompileShader(a); }
G(void, glGetShaderiv, jint a, jint b, jintArray t, jint o) { jint *p = (*env)->GetIntArrayElements(env, t, 0); glGetShaderiv(a, b, (void *) (p + o)); (*env)->ReleaseIntArrayElements(env, t, p, 0); }
G(jstring, glGetShaderInfoLog, jint a) { static char b[8192]; b[0] = 0; glGetShaderInfoLog(a, sizeof b, 0, b); return (*env)->NewStringUTF(env, b); }
G(void, glDeleteShader, jint a) { glDeleteShader(a); }
G(void, glAttachShader, jint a, jint b) { glAttachShader(a, b); }
G(void, glLinkProgram, jint a) { glLinkProgram(a); }
G(void, glGetProgramiv, jint a, jint b, jintArray t, jint o) { jint *p = (*env)->GetIntArrayElements(env, t, 0); glGetProgramiv(a, b, (void *) (p + o)); (*env)->ReleaseIntArrayElements(env, t, p, 0); }
G(jstring, glGetProgramInfoLog, jint a) { static char b[8192]; b[0] = 0; glGetProgramInfoLog(a, sizeof b, 0, b); return (*env)->NewStringUTF(env, b); }
G(void, glUniform4f, jint l, jfloat a, jfloat b, jfloat c, jfloat d) { glUniform4f(l, a, b, c, d); }
G(void, glUniform2f, jint l, jfloat a, jfloat b) { glUniform2f(l, a, b); }
G(void, glDisable, jint a) { glDisable(a); }
G(void, glEnable, jint a) { glEnable(a); }
G(void, glGenVertexArrays, jint n, jintArray t, jint o) { jint *p = (*env)->GetIntArrayElements(env, t, 0); glGenVertexArrays(n, (void *) (p + o)); (*env)->ReleaseIntArrayElements(env, t, p, 0); }
G(void, glBindVertexArray, jint a) { glBindVertexArray(a); }
G(jint, glGetError) { return glGetError(); }
G(jstring, glGetString, jint a) { return (*env)->NewStringUTF(env, (const char *) glGetString(a)); }
G(void, glClearColor, jfloat a, jfloat b, jfloat c, jfloat d) { glClearColor(a, b, c, d); }
G(void, glClear, jint a) { glClear(a); }
G(void, glBlendEquation, jint a) { glBlendEquation(a); }
G(void, glBlendFunc, jint a, jint b) { glBlendFunc(a, b); }
G(void, glScissor, jint a, jint b, jint c, jint d) { glScissor(a, b, c, d); }
G(void, glFlush) { glFlush(); }
G(void, glFinish) { glFinish(); }
G(void, glReadBuffer, jint a) { glReadBuffer(a); }
G(void, glReadPixels, jint a, jint b, jint c, jint d, jint e, jint f, jobject p) { glReadPixels(a, b, c, d, e, f, p ? (*env)->GetDirectBufferAddress(env, p) : 0); }

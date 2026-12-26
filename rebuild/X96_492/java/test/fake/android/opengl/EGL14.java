package android.opengl;
public class EGL14 { public static EGLContext EGL_NO_CONTEXT = new EGLContext(); public static EGLSurface EGL_NO_SURFACE = new EGLSurface(null); public static volatile int err = 0x3000, contexts, surfaces, slow, swapError; public static boolean noPriority, noContext; public static int[] attr; static EGLSurface cur;
    public static EGLDisplay eglGetDisplay(int d) { return new EGLDisplay(); } public static volatile int slowStart; public static boolean eglInitialize(EGLDisplay d, int[] a, int ao, int[] b, int bo) { if (slowStart > 0) try { Thread.sleep(slowStart); } catch (InterruptedException e) { } return true; } public static String eglQueryString(EGLDisplay d, int n) { return "EGL_KHR_x EGL_EXT_gl_colorspace_display_p3_passthrough EGL_y"; }
    public static boolean eglChooseConfig(EGLDisplay d, int[] a, int ao, EGLConfig[] c, int co, int n, int[] k, int ko) { c[co] = new EGLConfig(); k[ko] = 1; return true; }
    public static synchronized EGLContext eglCreateContext(EGLDisplay d, EGLConfig c, EGLContext s, int[] a, int ao) { if (noContext || noPriority && a.length > 3) return EGL_NO_CONTEXT; contexts++; return new EGLContext(); }
    public static synchronized EGLSurface eglCreatePbufferSurface(EGLDisplay d, EGLConfig c, int[] a, int ao) { surfaces++; return new EGLSurface(null); }
    public static boolean eglMakeCurrent(EGLDisplay d, EGLSurface a, EGLSurface b, EGLContext c) { return true; }
    public static synchronized boolean eglDestroySurface(EGLDisplay d, EGLSurface s) { if (s.dead) throw new IllegalStateException("twice"); s.dead = true; surfaces--; return true; }
    public static synchronized boolean eglDestroyContext(EGLDisplay d, EGLContext c) { contexts--; return true; } public static boolean eglReleaseThread() { return true; } public static int eglGetError() { return err; }
}

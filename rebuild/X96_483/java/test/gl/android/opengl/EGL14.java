package android.opengl;
public class EGL14 {
    static { System.loadLibrary("gl478"); }
    public static EGLContext EGL_NO_CONTEXT = new EGLContext(0); public static EGLSurface EGL_NO_SURFACE = new EGLSurface(0);
    static native long display(); static native boolean init(long d); static native String query(long d, int n); static native long config(long d, int[] a); static native long context(long d, long c, int[] a); static native long pbuffer(long d, long c, int[] a);
    static native boolean current(long d, long a, long b, long c); static native boolean noSurface(long d, long s); static native boolean noContext(long d, long c); static native boolean release();
    public static EGLDisplay eglGetDisplay(int d) { return new EGLDisplay(display()); }
    public static boolean eglInitialize(EGLDisplay d, int[] a, int ao, int[] b, int bo) { return init(d.h); }
    public static String eglQueryString(EGLDisplay d, int n) { return query(d.h, n); }
    public static boolean eglChooseConfig(EGLDisplay d, int[] a, int ao, EGLConfig[] c, int co, int n, int[] k, int ko) { long h = config(d.h, a); k[ko] = h != 0 ? 1 : 0; c[co] = new EGLConfig(h); return h != 0; }
    public static EGLContext eglCreateContext(EGLDisplay d, EGLConfig c, EGLContext s, int[] a, int ao) { return new EGLContext(context(d.h, c.h, a)); }
    public static EGLSurface eglCreatePbufferSurface(EGLDisplay d, EGLConfig c, int[] a, int ao) { return new EGLSurface(pbuffer(d.h, c.h, a)); }
    public static boolean eglMakeCurrent(EGLDisplay d, EGLSurface a, EGLSurface b, EGLContext c) { return current(d.h, a.h, b.h, c.h); }
    public static boolean eglDestroySurface(EGLDisplay d, EGLSurface s) { return noSurface(d.h, s.h); }
    public static boolean eglDestroyContext(EGLDisplay d, EGLContext c) { return noContext(d.h, c.h); }
    public static boolean eglReleaseThread() { return release(); }
}

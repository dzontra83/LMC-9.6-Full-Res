package android.opengl;
public class EGL14 {
    public static EGLContext EGL_NO_CONTEXT; public static EGLSurface EGL_NO_SURFACE;
    public static EGLDisplay eglGetDisplay(int d) { return null; }
    public static boolean eglInitialize(EGLDisplay d, int[] a, int ao, int[] b, int bo) { return false; }
    public static String eglQueryString(EGLDisplay d, int n) { return null; }
    public static boolean eglChooseConfig(EGLDisplay d, int[] a, int ao, EGLConfig[] c, int co, int n, int[] k, int ko) { return false; }
    public static EGLContext eglCreateContext(EGLDisplay d, EGLConfig c, EGLContext s, int[] a, int ao) { return null; }
    public static EGLSurface eglCreatePbufferSurface(EGLDisplay d, EGLConfig c, int[] a, int ao) { return null; }
    public static boolean eglMakeCurrent(EGLDisplay d, EGLSurface a, EGLSurface b, EGLContext c) { return false; }
    public static boolean eglDestroySurface(EGLDisplay d, EGLSurface s) { return false; }
    public static boolean eglDestroyContext(EGLDisplay d, EGLContext c) { return false; }
    public static boolean eglReleaseThread() { return false; }
    public static EGLSurface eglCreateWindowSurface(EGLDisplay d, EGLConfig c, Object w, int[] a, int ao) { return null; }
    public static boolean eglQuerySurface(EGLDisplay d, EGLSurface s, int n, int[] v, int o) { return false; }
    public static boolean eglSwapBuffers(EGLDisplay d, EGLSurface s) { return false; }
    public static int eglGetError() { return 0; }
}

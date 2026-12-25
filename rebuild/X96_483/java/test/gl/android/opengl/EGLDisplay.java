package android.opengl;
public class EGLDisplay { final long h; EGLDisplay(long h) { this.h = h; } @Override public boolean equals(Object o) { return o instanceof EGLDisplay && ((EGLDisplay) o).h == h; } @Override public int hashCode() { return (int) h; } }

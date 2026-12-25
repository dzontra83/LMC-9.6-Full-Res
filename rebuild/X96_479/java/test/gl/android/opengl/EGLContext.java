package android.opengl;
public class EGLContext { final long h; EGLContext(long h) { this.h = h; } @Override public boolean equals(Object o) { return o instanceof EGLContext && ((EGLContext) o).h == h; } @Override public int hashCode() { return (int) h; } }

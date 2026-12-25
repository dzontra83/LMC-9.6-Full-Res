package android.opengl;
public class EGLSurface { final long h; EGLSurface(long h) { this.h = h; } @Override public boolean equals(Object o) { return o instanceof EGLSurface && ((EGLSurface) o).h == h; } @Override public int hashCode() { return (int) h; } }

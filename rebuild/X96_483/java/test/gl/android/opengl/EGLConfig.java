package android.opengl;
public class EGLConfig { final long h; EGLConfig(long h) { this.h = h; } @Override public boolean equals(Object o) { return o instanceof EGLConfig && ((EGLConfig) o).h == h; } @Override public int hashCode() { return (int) h; } }

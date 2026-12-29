package com.google.android.libraries.oliveoil.gl; import android.hardware.HardwareBuffer;
public class EGLImage { public static final java.util.concurrent.atomic.AtomicInteger open = new java.util.concurrent.atomic.AtomicInteger(); static long n; static final java.util.Map<Long, HardwareBuffer> m = new java.util.concurrent.ConcurrentHashMap<>(); public final long b; boolean closed;
    public static HardwareBuffer in, rbo; public EGLImage(HardwareBuffer h) { if (h.closed) throw new IllegalStateException("picture already closed"); synchronized (m) { b = ++n; } m.put(b, h); open.incrementAndGet(); }
    public static void attachToRbo(long i) { android.opengl.GLES30.rbos.put(android.opengl.GLES30.rboNow, m.get(i)); } public static void attachToTexture(long i) { in = m.get(i); }
    public void close() { if (closed) throw new IllegalStateException("image closed twice"); closed = true; m.remove(b); open.decrementAndGet(); } }

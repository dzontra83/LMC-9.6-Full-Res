package android.hardware;
public final class HardwareBuffer { public static final java.util.concurrent.atomic.AtomicInteger open = new java.util.concurrent.atomic.AtomicInteger(); public final int w, h, f; public final long u; public volatile boolean closed, screen; public volatile int content = -1; public volatile float amount, haze, gain;
    public HardwareBuffer(int w, int h, int f, long u) { this.w = w; this.h = h; this.f = f; this.u = u; }
    public static HardwareBuffer create(int w, int h, int f, int l, long u) { open.incrementAndGet(); return new HardwareBuffer(w, h, f, u); } public static boolean isSupported(int w, int h, int f, int l, long u) { return true; }
    public int getWidth() { return w; } public int getHeight() { return h; } public int getFormat() { return f; } public synchronized void close() { if (closed) throw new IllegalStateException("closed twice"); closed = true; open.decrementAndGet(); } }

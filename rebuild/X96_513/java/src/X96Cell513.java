import android.os.SystemClock;
import java.nio.ByteBuffer;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * X96_513: raw frames for the 200 MP mode. Until 512 vivo's own software put the colours of the sensor's 4 x 4 cells in order, which took 3.7 s a frame on the 35 mm, and smoothed while it did. "See how RawR pulls unremosaiced 200mp dng from vivo hal" (29 Dec). His test app of the same day
 * found how: a session with a small YUV stream beside the 200 MP one, none of vivo's 200 MP keys on it, and forceSensorMode 0 on the still, nothing else. Then the frames come as the sensor gives them, 3 within a second of the press, on both lenses.
 * Here they are put in order, in native/cell513.c, in place, before anything looks at them. Off: x96_200raw513_off.txt, then vivo does it as before
 */
public final class X96Cell513 implements Runnable {
    static final String OFF = "x96_200raw513_off.txt", MODE = "vivo.control.forceSensorMode";
    private static final int THREADS = 6;
    private static int there;                           // libx96cell513.so: 0 not asked yet, 1 there, -1 not
    private final int what, parts, t; private final AtomicInteger next;
    private X96Cell513(int what, int parts, int t, AtomicInteger next) { this.what = what; this.parts = parts; this.t = t; this.next = next; }

    private static native int start(ByteBuffer frame, int rs, int w, int h, int threads, float red, float blue);
    private static native int step(int what, int k, int t);
    private static native void end();
    static boolean lib() { if (there == 0) try { there = -1; System.loadLibrary("x96cell513"); there = 1; } catch (Throwable t) { X96Big508.say("raw frames: " + t); } return there > 0; }
    public void run() { for (int k; (k = next.getAndIncrement()) < parts; ) step(what, k, t); }
    /** all parts, on all threads; comes back when every one is through, whatever happens */
    private static void all(int what, int parts) {
        AtomicInteger n = new AtomicInteger(); Thread[] l = new Thread[THREADS]; for (int i = 1; i < THREADS; i++) try { Thread x = new Thread(new X96Cell513(what, parts, i, n), "x96cell"); x.start(); l[i] = x; } catch (Throwable e) { /* fewer threads then */ }
        new X96Cell513(what, parts, 0, n).run(); boolean cut = false; for (Thread x : l) while (x != null) try { x.join(); x = null; } catch (InterruptedException e) { cut = true; } if (cut) Thread.currentThread().interrupt();
    }
    /** what was done, for the log. null: the frame cannot be used */
    static synchronized String sort(ByteBuffer b, int rs, int w, int h, double red, double blue) {
        long a = SystemClock.elapsedRealtime(); int r = -1;
        try {
            if (b.isReadOnly() || !lib()) return null; r = start(b, rs, w, h, THREADS, (float) red, (float) blue); if (r != 0) { X96Big508.say("raw frame: not known (" + r + ")"); return null; }
            int o = step(0, 0, 0); if (o == 1) return "in order already (R G / G B)"; all(1, 24); step(2, 0, 0); all(3, 96);
            return (o == 4 ? "raw cells of 4 x 4" : "too dark to see the order, taken as raw cells of 4 x 4") + ", put in order in " + (SystemClock.elapsedRealtime() - a) + " ms";
        } catch (Throwable t) { X96Big508.say("raw frame: " + t); return null; } finally { end(); }
    }
}

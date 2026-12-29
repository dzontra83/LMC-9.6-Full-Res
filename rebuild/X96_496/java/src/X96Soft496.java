import android.os.SystemClock;

/**
 * X96_496: the highlight stretch of the finished picture (X96_122) with a soft end. Until 495 everything over about 90 % became flat white in the photos it ran in, about 3 of 4: lamps, light on a wall, glints.
 * Up to the brightest 0.1 % of the picture nothing changes; what that is, defringe (DCG) and tint still come from libtbin, which leaves its own stretch out when it is told to (bit 9). The rest: native/soft496.c.
 * acquire.rg calls y and h in place of TemporalBinning.N.y and h; h: p99.9 * 1000 + its new level, as before.
 * Off: x96_soft496_off.txt, then all is done by libtbin as in 495, also when our library can't be loaded.
 */
public final class X96Soft496 {
    private X96Soft496() {}

    private static final int LEAVE = 0x200;
    private static int there;                           // libx96soft496.so: 0 not asked yet, 1 there, -1 not
    private static volatile int last = -1;              // for h; -1: libtbin's own

    /** p: first pixel; steps to the next pixel, row and colour; p99: level of the brightest 0.1 %. -> its new level; -1: nothing done */
    private static native int top(long p, int w, int h, int xs, int ys, int cs, int p99);

    private static synchronized boolean on() {
        if (acquire.flag154("x96_soft496_off.txt")) return false;
        if (there == 0) try { there = -1; System.loadLibrary("x96soft496"); there = 1; } catch (Throwable t) { acquire.lg("X96_496 highlights as in 495: " + t); }
        return there > 0;
    }

    public static int y(long p, int w, int h, int xs, int ys, int cs, int colours, int strength) {
        last = -1; if (!on()) return TemporalBinning.N.y(p, w, h, xs, ys, cs, colours, strength);
        int n = TemporalBinning.N.y(p, w, h, xs, ys, cs, colours, strength | LEAVE), q = TemporalBinning.N.h(), a = q / 1000;
        if (n < 0 || q % 1000 != 0 || a < 152 || a > 239) return n;                                   // nothing to lift, as ever
        long t = SystemClock.elapsedRealtime(); int b; try { b = top(p, w, h, xs, ys, cs, a); } catch (Throwable e) { b = -1; acquire.lg("X96_496 " + e); }
        if (b < 0) { TemporalBinning.N.y(p, w, h, xs, ys, cs, colours, 0); acquire.lg("X96_496 highlights as in 495, this kind of picture is not known: " + w + "x" + h + " steps " + xs + " " + ys + " " + cs); return n; }
        last = q + b; acquire.lg("X96_496 highlights with a soft end above " + a + " of 255, " + (SystemClock.elapsedRealtime() - t) + " ms"); return n;
    }

    public static int h() { int l = last; return l >= 0 ? l : TemporalBinning.N.h(); }
}

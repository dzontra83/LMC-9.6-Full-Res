/** X96_498: the 14 mm stripe fix (X96_289, columns and rows of the 50 MP RAW frames) in fast code, same result bit for bit: native/str498.c. acquire.stripe283 calls this in place of X96Cfa187.z.
 *  Off: x96_fast498_off.txt, or our library is not there: 289's own code, as in 497. */
public final class X96Str498 {
    private static int there;                           // libx96str498.so: 0 not asked yet, 1 there, -1 not
    private static native int z(long p, int w, int h, int rs);

    private static synchronized boolean lib() {
        if (there == 0) try { there = -1; System.loadLibrary("x96str498"); there = 1; } catch (Throwable t) { acquire.lg("X96_498 14 mm stripes as in 497: " + t); }
        return there > 0;
    }

    /** rs < 0: the full fix (columns and rows) is wanted; only the 14 mm frame has that size */
    public static int go(long p, int w, int h, int rs) {
        if (rs < 0 && w == 8192 && h == 6144 && !acquire.flag154("x96_fast498_off.txt") && lib()) { int r = z(p, w, h, -rs); if (r >= 0) return r; }
        return X96Cfa187.z(p, w, h, rs);
    }
}

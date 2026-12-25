import java.io.*;
import java.security.MessageDigest;
import java.util.Arrays;

/** X96_476: GR1 hands its frames to the graphics chip without copying them pixel by pixel.
 *
 * GCam's Sabre merge (GR1) copies every 16-bit raw frame into a buffer of its own before the upload, one pixel at a time with two function calls for each: 49 instructions a pixel, 2.5 thousand
 * million for a 50 MP frame, on one core. Measured with the timer of 475: that core is busy all through the merge, about 0.3 s a frame, 17 frames. For 10-bit raw GCam uploads straight from the
 * frame. Here that loop and the upload after it, 60 instructions, are replaced by test/input477.S (X96_477; 476: test/input476.S, loop only): straight from the frame too, with a fast copy for frames with gaps between the rows. The pixels are the same
 * (test/host477.py runs both).
 * Written once, right after GCam's library is loaded and before its first merge, with LMC's own writer, and only if every place the new code relies on is as in the library it was made for.
 * Called by sq217 (session start and first GR1 photo). Off: x96_fastinput476_off.txt, then close and open the app. */
public final class X96Fast476 {
    private X96Fast476() {}

    private static boolean decided;
    static final int SITE = 0x34a7a88;
    static final String CODE = "ff1300f9750640f976e241a9776643a91f0700f1200356fa60030054c07e179b00f87fd3961cac94e01300f9e10315aae20316aa1f0700f121010054438000f1eb0000542004c1ac220cc1ac000481ac020c81ace20303aaf9ffff17c20000b4240040792104188b04240078420400d1fbffff17b506198bf70600f18cfdff54f51340f9e00314aae10315aa555e0f947f0740f2410000545043ac94e01340f9801100b48a0000141f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d51f2003d5";
    /** what, place, length, first 8 bytes of its SHA-256 */
    private static final String[][] USED = {
{"the function", "34a78bc", "1288", "380a550305b5ecc5"},
        {"its caller", "34940d4", "1052", "1e660c9809e38d4f"},
        {"reading a pixel", "5da7a9c", "288", "152a82776a0a4792"},
        {"width, height", "5da808c", "224", "054593ab599ee0f8"},
        {"the upload", "387f468", "200", "aeeaea2d9fe5e325"},
        {"glFinish", "5fb8860", "16", "c9d86372ebb68a56"},
        {"glFinish", "499f50", "24", "8767eeaf083af9da"},
        {"glFinish", "8f8", "8", "ba24848dc81bf12f"},
        {"glFinish", "1736d", "9", "9c83891414df7d97"}
    };

    static synchronized void go() {
        if (decided) return;
        try {
            String[] l; try { l = X96Clean473.library(); } catch (IOException e) { return; }       // not loaded yet: the next call
            decided = true;
            if (acquire.flag154("x96_fastinput476_off.txt")) { acquire.lg("X96_476 GR1 input: off, GCam copies pixel by pixel"); return; }
            acquire.lg("X96_476 GR1 input: " + write(Long.parseLong(l[0], 16), l[1]));
        } catch (Throwable e) { acquire.lg("X96_476 GR1 input: left as it is, " + e); }
    }

    private static String write(long base, String file) throws Exception {
        long t = System.nanoTime(); byte[] code = X96Clean473.hex(CODE), own = new byte[code.length];
        try (RandomAccessFile f = new RandomAccessFile(file, "r")) {
            for (String[] u : USED) {
                byte[] b = new byte[Integer.parseInt(u[2])]; f.seek(Integer.parseInt(u[1], 16)); f.readFully(b); StringBuilder s = new StringBuilder();
                for (byte x : Arrays.copyOf(MessageDigest.getInstance("SHA-256").digest(b), 8)) s.append(String.format("%02x", x & 255));
                if (!s.toString().equals(u[3])) return "left as it is, " + u[0] + " is different in this library (" + s + ")";
            }
            f.seek(SITE); f.readFully(own);
        }
        String was = X96Clean473.print(own), now = X96Clean473.print(code);
        if (!was.equals(X96Clean473.memory(base + SITE, own.length))) return "left as it is, the library in memory is not the file";
        acquire.mem469(base + SITE, code);
        if (now.equals(X96Clean473.memory(base + SITE, own.length))) return "straight from the frame, no copy pixel by pixel, " + (System.nanoTime() - t) / 1000000 + " ms (off: x96_fastinput476_off.txt, then restart)";
        acquire.mem469(base + SITE, own);
        return "NOT written, " + (was.equals(X96Clean473.memory(base + SITE, own.length)) ? "as before" : "memory is WRONG");
    }
}

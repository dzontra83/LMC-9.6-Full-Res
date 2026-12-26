import android.graphics.Bitmap;
import android.os.SystemClock;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.util.Arrays;

/** X96_493. Reads a .cube file into LMC's lookup picture (512 x 512, 8 x 8 tiles of 64 x 64: red to the right, green down, blue from tile to tile).
 *  LMC's own reader (r2.a) takes value x (size - 2) as the place in the table, so white gets the colour of the node before white, and everything below it a little too;
 *  a colour above 1 or below 0 in the file runs over into the next channel or changes its sign. Here: value x (size - 1), and 0 to 1.
 *  r2.a.c asks here first; null = LMC reads the file as before. Used for the saved photo (LutHelper) and for the viewfinder (X96Lut492). */
public final class X96Cube493 {
    static final String OFF = "x96_lutwhite493_off.txt"; static final int N = 64;

    public static Bitmap c(String path) {
        try {
            if (acquire.flag154(OFF)) return null;
            long t = SystemClock.elapsedRealtime(); int[] size = new int[1]; float[] f = read(path, size); int[] px = table(f, size[0]);
            Bitmap b = Bitmap.createBitmap(512, 512, Bitmap.Config.ARGB_8888); b.setPixels(px, 0, 512, 0, 0, 512, 512);
            int n = size[0], w = px[511 * 512 + 511]; float[] old = at(f, n, n - 2, n - 2, n - 2);
            say("LUT '" + new File(path).getName() + "', size " + n + ", read in " + (SystemClock.elapsedRealtime() - t) + " ms, white " + (w >> 16 & 255) + " " + (w >> 8 & 255) + " " + (w & 255) + " (LMC's reader: " + byt(old[0]) + " " + byt(old[1]) + " " + byt(old[2]) + ")");
            return b;
        } catch (Throwable e) { say("LUT '" + path + "' left to LMC's reader: " + e); return null; }
    }

    static void say(String s) { try { acquire.lg("X96_493 " + s); } catch (Throwable t) { } }

    /** the numbers of the file, red fastest. Lines as in LMC: they count when they start with a digit, a dot or a minus and have three parts */
    static float[] read(String path, int[] size) throws java.io.IOException {
        BufferedReader r = new BufferedReader(new FileReader(path), 65536); try { return read(r, size); } finally { r.close(); }
    }

    private static float[] read(BufferedReader r, int[] size) throws java.io.IOException {
        float[] f = new float[0]; int n = 0, k = 0;
        for (String l = r.readLine(); l != null; l = r.readLine()) {
            l = l.trim(); if (l.isEmpty()) continue;
            if (l.startsWith("LUT_3D_SIZE")) { n = Integer.parseInt(l.split("\\s+")[1]); if (n < 2 || n > 256 || f.length > 0) throw wrong("size", n); f = new float[n * n * n * 3]; continue; }
            char c = l.charAt(0); if (c != '.' && c != '-' && (c < '0' || c > '9')) continue;
            String[] p = l.split("\\s+"); if (p.length != 3) continue;
            if (k + 3 > f.length) throw wrong(n == 0 ? "no LUT_3D_SIZE," : "more lines than size", n);
            for (int i = 0; i < 3; i++) { float v = Float.parseFloat(p[i]); if (v != v) throw wrong("not a number, line", k / 3); f[k++] = v; }
        }
        if (n == 0 || k != f.length) throw wrong("lines " + k / 3 + ", size", n);
        size[0] = n; return f;
    }

    private static RuntimeException wrong(String s, int n) { return new IllegalStateException(s + ' ' + n); }

    static int[] table(float[] f, int n) {
        int[] px = new int[512 * 512], lo = new int[N]; float[] part = new float[N];
        for (int i = 0; i < N; i++) { int m = i * (n - 1), q = Math.min(m / 63, n - 2); lo[i] = q; part[i] = (m - q * 63) / 63f; }        // last node: the one before it, part 1
        int g1 = n * 3, b1 = n * n * 3; float[] v = new float[3];
        for (int b = 0; b < N; b++) for (int g = 0; g < N; g++) for (int r = 0, to = ((b >> 3) * N + g) * 512 + (b & 7) * N; r < N; r++) {
            int q = ((lo[b] * n + lo[g]) * n + lo[r]) * 3; float x = part[r], y = part[g], z = part[b];
            for (int c = 0; c < 3; c++, q++) {
                float a = mix(mix(f[q], f[q + 3], x), mix(f[q + g1], f[q + g1 + 3], x), y), e = mix(mix(f[q + b1], f[q + b1 + 3], x), mix(f[q + b1 + g1], f[q + b1 + g1 + 3], x), y); v[c] = mix(a, e, z);
            }
            px[to + r] = 0xff000000 | byt(v[0]) << 16 | byt(v[1]) << 8 | byt(v[2]);
        }
        return px;
    }

    static float[] at(float[] f, int n, int r, int g, int b) { int q = ((b * n + g) * n + r) * 3; return Arrays.copyOfRange(f, q, q + 3); }
    static float mix(float a, float b, float t) { return a * (1 - t) + b * t; }
    static int byt(float v) { return v <= 0 ? 0 : v >= 1 ? 255 : Math.round(v * 255); }
}

package xenius.probe;

import java.nio.Buffer;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;

/** the pixels of a frame, 16 bits each or packed to 10; and how the colours lie in it */
final class Raw {
    final ByteBuffer b; final int w, h, stride, format;
    Raw(ByteBuffer b, int w, int h, int stride, int format) { this.b = b.duplicate(); this.b.order(ByteOrder.LITTLE_ENDIAN); this.w = w; this.h = h; this.stride = stride; this.format = format; }

    private byte[] line = new byte[0];
    /** n pixels of row y from x0 on; x0 and n are multiples of 8 */
    void row(int x0, int y, int n, short[] to, int at) {
        boolean ten = format == Way.RAW10; int from = ten ? x0 / 4 * 5 : 2 * x0, len = ten ? n / 4 * 5 : 2 * n; if (line.length < len) line = new byte[len];
        ((Buffer) b).position(y * stride + from); b.get(line, 0, len);
        if (ten) for (int i = 0, k = 0; k < n; i += 5, k += 4) { int low = line[i + 4]; for (int j = 0; j < 4; j++) to[at + k + j] = (short) ((line[i + j] & 255) << 2 | low >> 2 * j & 3); }
        else for (int k = 0; k < n; k++) to[at + k] = (short) (line[2 * k] & 255 | line[2 * k + 1] << 8);
    }
    short[] square(int x0, int y0, int s) { short[] a = new short[s * s]; for (int y = 0; y < s; y++) row(x0, y0 + y, s, a, y * s); return a; }

    /** something in it: 0 or one value all over is no picture */
    static boolean any(short[] a) { int v = a[0], n = 0; for (int i = 0; i < a.length; i += 97) if (a[i] != v) n++; return n > a.length / 97 / 20; }
    /** mean difference to the pixel 1, 2, 4, 8 beside (0-3) and below (4-7) in a square: in order (RGGB): much, little, little, little; cells of 2 x 2: some, much, little, little; cells of 4 x 4: little, some, much, little */
    static double[] beside(short[] a, int s) {
        double[] d = new double[8]; int m = 0;
        for (int y = 1; y < s - 8; y += 5) for (int x = y % 7; x < s - 8; x += 7, m++) { int i = y * s + x, v = a[i] & 0xffff; for (int j = 0; j < 4; j++) { d[j] += Math.abs(v - (a[i + (1 << j)] & 0xffff)); d[4 + j] += Math.abs(v - (a[i + (s << j)] & 0xffff)); } }
        for (int j = 0; j < 8; j++) d[j] /= m; return d;
    }
    /** pixels of one colour side by side: 1, 2 or 4 */
    static int cell(double[] d) { double a = d[0] + d[4], b = d[1] + d[5], c = d[2] + d[6], e = d[3] + d[7]; return c > 1.5 * e && c > b ? 4 : b > 1.5 * c && b > a ? 2 : 1; }
    /** mean of each place of an 8 x 8 cell in a square */
    static double[] means(short[] a, int s) { double[] m = new double[64]; for (int y = 0; y < s; y++) for (int x = 0; x < s; x++) m[(y & 7) * 8 + (x & 7)] += a[y * s + x] & 0xffff; for (int i = 0; i < 64; i++) m[i] /= (double) s * s / 64; return m; }
    /** noise: half the pixels differ from the next one of the same colour (8 further) by less than this / 1.05 */
    static double noise(short[] a, int s) { int[] n = new int[4096]; int m = 0; for (int y = 0; y < s; y += 3) for (int x = 0; x < s - 8; x += 3, m++) n[Math.min(4095, Math.abs((a[y * s + x] & 0xffff) - (a[y * s + x + 8] & 0xffff)))]++; int k = 0, t = 0; while (t + n[k] < m / 2) t += n[k++]; return (k + (m / 2. - t) / Math.max(1, n[k]) - .5) / .954; }
    /** mean of each of the 64 places of an 8 x 8 cell in squares of 256 pixels, 64 squares beside each other: floats, lowest byte first */
    byte[] places() {
        int rows = (h + 255) / 256; ByteBuffer o = ByteBuffer.allocate(rows * 64 * 64 * 4).order(ByteOrder.LITTLE_ENDIAN); short[] a = new short[w]; int[] m = new int[64 * 64];
        for (int r = 0; r < rows; r++) {
            java.util.Arrays.fill(m, 0); int e = Math.min(h, r * 256 + 256);
            for (int y = r * 256; y < e; y++) { row(0, y, w, a, 0); int q = (y & 7) * 8; for (int x = 0; x < w; x++) m[(x >> 8) * 64 + q + (x & 7)] += a[x] & 0xffff; }
            for (int c = 0; c < 64; c++) { float k = 64f / ((Math.min(w, c * 256 + 256) - c * 256) * (e - r * 256)); for (int i = 0; i < 64; i++) o.putFloat(m[c * 64 + i] * k); }
        }
        return o.array();
    }
    static byte[] bytes(short[] a) { ByteBuffer o = ByteBuffer.allocate(2 * a.length).order(ByteOrder.LITTLE_ENDIAN); o.asShortBuffer().put(a); return o.array(); }
}

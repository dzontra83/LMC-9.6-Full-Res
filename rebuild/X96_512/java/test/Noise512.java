import java.nio.*; import java.util.*; import android.util.Pair;
/** the noise measured on made up 200 MP frames: known noise, a part of the picture full of detail, the camera says f times what there is */
public class Noise512 {
    static int bad;
    public static void main(String[] a) throws Exception {
        int W = 16320, H = 12288, rs = 2 * W; ByteBuffer b = ByteBuffer.allocateDirect(rs * H).order(ByteOrder.LITTLE_ENDIAN); Random r = new Random(5); float[] g = new float[1 << 20]; for (int i = 0; i < g.length; i++) g[i] = (float) r.nextGaussian();
        double[][] tests = {{.0018, 1.6e-5, 1.62, .5, 300}, {.0003, 2.8e-6, 2.8, .5, 90}, {.0018, 1.6e-5, 1, .8, 300}, {.0018, 1.6e-5, 1.62, 0, 300}, {.0030, 3e-5, .9, .3, 20}, {.0008, 5e-6, 4, .5, 800}, {.00026, 2.6e-6, 9, .3, 60}};
        for (double[] t : tests) {
            short[] row = new short[W]; int k = 0;
            for (int y = 0; y < H; y++) {
                for (int x = 0; x < W; x++) {
                    double l = 2 + t[4] * ((x * .7 + y) / (W * .7 + H)) * ((x & 1) == (y & 1) ? .7 : 1); if ((x * 31L + y / 700 * 7919L * 1000) % W < t[3] * W && ((x / 300 + y / 300) & 1) == 0 || x < t[3] * W) l *= 1 + .25 * Math.sin(x * 1.1) * Math.cos(y * .9);
                    double v = 64 + l + Math.sqrt(t[0] * 959 * l + t[1] * 959 * 959) * g[(k = k * 1103515245 + 12345) >>> 12]; row[x] = (short) Math.max(0, Math.min(1023, Math.round(v)));
                }
                b.position(y * rs); b.asShortBuffer().put(row);
            }
            b.position(0); X96Big508.Shot x = new X96Big508.Shot(); Pair<?, ?>[] p = new Pair<?, ?>[4]; for (int i = 0; i < 4; i++) p[i] = new Pair<>(t[0] * t[2], t[1] * t[2]); long n = System.nanoTime(); String s = X96Big508.light(b, rs, H, x, p);
            double right = Math.max(.25, Math.min(1.2, 1.5 / t[2])); boolean ok = x.loud > right * .85 && x.loud < right * 1.25; bad += ok ? 0 : 1;
            System.out.printf(Locale.US, "%s camera says %.2f x the noise, %.0f %% of the picture full of detail: right would be %.2f, GCam is told %.2f of what it says (%d ms)%n     %s%n", ok ? "ok    " : "WRONG ", t[2], t[3] * 100, right, x.loud, (System.nanoTime() - n) / 1000000, s);
        }
        X96Big508.Shot x = new X96Big508.Shot(); X96Big508.light(b, rs, H, x, null); boolean none = x.loud == 0; bad += none ? 0 : 1; System.out.println((none ? "ok    " : "WRONG ") + "nothing said by the camera: nothing measured");
        System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad);
    }
}

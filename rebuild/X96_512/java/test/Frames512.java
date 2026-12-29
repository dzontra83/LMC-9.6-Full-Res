import java.lang.reflect.*; import java.nio.*; import java.util.*;
/** X96_511: how many frames, how long the shutter, columns at the right edge that are only darker, the time an app stood frozen */
public class Frames512 {
    static final int W = 16320, H = 12256, RS = 2 * W; static int bad; static void check(boolean ok, String s) { bad += ok ? 0 : 1; System.out.println((ok ? "ok    " : "WRONG ") + s); }
    public static void main(String[] a) throws Exception { choose(); steady(); rim(); frozen(); System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad); }
    static void choose() {
        // base, given up, MB, 85 mm, more than 3 are worth it -> merge, frames
        int[][] t = {{1, 0, 6000, 0, 1, 3, 5}, {1, 0, 5000, 0, 1, 3, 5}, {1, 0, 4999, 0, 1, 3, 4}, {1, 0, 4200, 0, 1, 3, 4}, {1, 0, 4199, 0, 1, 3, 3}, {1, 0, 2700, 0, 1, 3, 3}, {1, 0, 2699, 0, 1, 3, 2}, {1, 0, 2199, 0, 1, 0, 2}, {1, 0, 1000, 0, 1, 0, 1}, {1, 0, 6000, 0, 0, 3, 3}, {1, 0, 6000, 1, 1, 3, 6}, {1, 0, 4799, 1, 1, 3, 5},
            {1, 0, 4399, 1, 1, 3, 4}, {1, 0, 3452, 1, 1, 3, 3}, {1, 1, 6000, 0, 1, 3, 3}, {2, 2, 6000, 0, 1, 0, 3}, {2, 3, 6000, 0, 1, 0, 3}, {3, 6, 6000, 0, 1, 0, 1}, {2, 0, 6000, 0, 1, 0, 3}, {1, 4, 1900, 0, 1, 0, 1}, {1, 12, 1900, 0, 1, 3, 1}, {1, 0, -1, 0, 1, 0, 1}};
        for (int[] q : t) { int[] v = X96Big508.choose(q[0], q[1], q[2], q[3] > 0, q[4] > 0); int m = X96Big508.RECIPE[v[0]][0]; check(m == q[5] && v[1] == q[6], String.format("%s, %d MB free, %s, starts with way %d, given up %d: merge %d, %d frame(s)", q[3] > 0 ? "85 mm" : "35 mm", q[2], q[4] > 0 ? "dim light" : "by day", q[0], q[1], m, v[1])); }
        List<Integer> l = new ArrayList<>(); int g = 0; for (int r; (r = X96Big508.pick(g, false)) >= 0; g = X96Big508.tried(g, r, false)) l.add(r); check(l.equals(Arrays.asList(1, 2, 3)), "one way after the other: " + l);
        check(X96Big508.pick(X96Big508.tried(0, 0, true), false) == 1 && X96Big508.pick(X96Big508.tried(0, 1, true), false) == 2 && X96Big508.pick(X96Big508.tried(0, 2, true), false) == 3, "killed for memory: with more than 3 frames 3 next, with 3 merge 0, with merge 0 one frame, never merge 3 again");
    }
    static void steady() {
        // planned ms, ISO, flicker ms, 85 mm -> ms
        double[][] t = {{12.65, 238, 10, 0, 30}, {12.65, 238, 10, 1, 20}, {10, 400, 10, 0, 30}, {10, 400, 8.3333, 0, 25}, {20, 200, 10, 0, 30}, {25, 200, 10, 0, 25}, {30, 640, 10, 0, 30}, {48, 640, 10, 0, 48}, {8, 100, 10, 0, 10}, {8, 70, 10, 0, 10}, {8, 60, 10, 0, 8}, {4, 90, 10, 0, 7.2}, {17, 100, 10, 1, 17}, {15, 800, 10, 1, 20}, {11, 100, 10, 0, 20}};
        
        for (double[] q : t) { double v = X96Big508.steady(Math.round(q[0] * 1e6), (int) q[1], q[2] * 1e6, q[3] > 0) / 1e6; check(Math.abs(v - q[4]) < .01, String.format(Locale.US, "%s: %.2f ms ISO %d planned, one flicker %.1f ms: %.2f ms", q[3] > 0 ? "85 mm" : "35 mm", q[0], (int) q[1], q[2], v)); }
    }
    static void rim() {
        ByteBuffer b = ByteBuffer.allocateDirect(RS * H).order(ByteOrder.LITTLE_ENDIAN); Random r = new Random(3); short[] row = new short[W]; float[] g = new float[1 << 16]; for (int i = 0; i < g.length; i++) g[i] = (float) r.nextGaussian(); int k = 0;
        String[] name = {"nothing wrong", "the last 5 from .9 down to .5 (his photo of 10:04)", "the last 6 black", "the last 4 black", "a dark tree at the edge in a third of the picture", "the edge lies in a soft shadow", "too dark to tell"};
        double[][] last = {{}, {.5, .6, .7, .8, .9}, {0, 0, 0, 0, 0, 0}, {0, 0, 0, 0}, {}, {}, {0, 0, 0, 0}}; int[] want = {0, 6, 6, 4, 0, 0, 0};
        for (int n = 0; n < name.length; n++) {
            for (int y = 0; y < H; y++) { for (int x = W - 64; x < W; x++) { double l = (n == 6 ? 1.2 : 60 + 40 * Math.sin(y / 700.0)) * ((x & 1) == (y & 1) ? .6 : 1); int d = W - 1 - x; if (d < last[n].length) l *= last[n][d]; if (n == 4 && y < H / 3 && d < 7) l *= .2; if (n == 5) l *= 1 - .25 * (64 - d) / 64.0; row[x] = (short) Math.max(0, Math.round(64 + l + 1.2 * g[(k = k * 1103515245 + 12345) >>> 16])); } b.position(y * RS); b.asShortBuffer().put(row); }
            b.position(0); int v = X96Big508.rim(b, RS, H); check(v == want[n], name[n] + ": " + v + " columns to fill");
        }
    }
    static void frozen() throws Exception {
        X96Big508.Shot x = new X96Big508.Shot(); x.at = 1000; x.last = 2000; x.alive = X96Big508.now() - 200; long t = x.tick(); check(x.at == 1000 && x.last == 2000 && x.alive == t, "a look every 200 ms: nothing changes");
        x.alive = X96Big508.now() - 17000; x.tick(); check(Math.abs(x.at - 18000) < 50 && Math.abs(x.last - 19000) < 50, "17 s without a look: the app stood still, these 17 s do not count");
    }
}

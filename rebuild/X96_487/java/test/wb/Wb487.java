import android.hardware.camera2.CaptureResult; import android.hardware.camera2.params.*; import android.os.SystemClock; import com.google.googlex.gcam.AwbInfo; import java.io.*; import java.nio.file.*; import java.util.*; import mod.Fix.Pref; import mod.lens.LensValue; import mod.update_data;
public class Wb487 {
    static boolean loud; static int bad, n; static void ok(boolean b, String s) { n++; if (!b) { bad++; System.out.println("WRONG " + s); } }
    static final int[] M1 = {1, 2, 3, 4, -5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18}, M2 = {9, 2, 3, 4, -5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18};
    static class Cam implements pro {
        final Map<Object, Object> v = new HashMap<>(); final String id; Map several = new HashMap();
        Cam(String id, double r, double b, int[] m, long t, int iso) { this.id = id; v.put(CaptureResult.COLOR_CORRECTION_GAINS, new RggbChannelVector((float) r, 1, 1, (float) b)); v.put(CaptureResult.COLOR_CORRECTION_TRANSFORM, new ColorSpaceTransform(m)); v.put(CaptureResult.SENSOR_EXPOSURE_TIME, t); v.put(CaptureResult.SENSOR_SENSITIVITY, iso); v.put(CaptureResult.CONTROL_AWB_MODE, 1); v.put(CaptureResult.CONTROL_AWB_LOCK, false); }
        public Object a(CaptureResult.Key k) { return v.get(k); } public String b() { return id; } public int d() { return 1; } public long e() { return 2; } public prj f() { return null; } public List g() { return null; } public Map h() { return null; } public Map i() { return several; } public pic j() { return null; } public Object dy(Class c) { return null; }
    }
    static void wipe() { for (File f : android.app.Application.dir.listFiles()) f.delete(); SystemClock.now += 10000000; }
    static AwbInfo shot(String prof, String lens, double r, double b, int[] m) { return shot(prof, lens, r, b, m, 20000000, 200); }
    static AwbInfo shot(String prof, String lens, double r, double b, int[] m, long t, int iso) { LensValue.tag = prof; return X96Wb487.k(new Cam(lens, r, b, m, t, iso), null); }
    static void is(AwbInfo a, double r, double b, int[] m, String w) {
        ok(Math.abs(a.r - r) < 1e-6 && Math.abs(a.b - b) < 1e-6 && a.m.equals(Arrays.toString(m)), w + ": " + a.r + " " + a.b);
        RggbChannelVector o = new RggbChannelVector(9, 1, 1, 9), c = (RggbChannelVector) X96Wb487.clip(o); ok(c == o ? !(a.from instanceof X96Wb487) : c.getRed() == a.r && c.getBlue() == a.b, w + ": burnt places not white");
    }
    /** time passes: the wall clock cannot be moved here, so the one in the files goes back instead */
    static void s(double sec) throws IOException { long d = (long) (sec * 1000); SystemClock.now += d; for (File f : android.app.Application.dir.listFiles()) wall(f, -d); }
    static void wall(File f, long d) throws IOException { String[] w = Files.readString(f.toPath()).split(" "); w[3] = "" + (Long.parseLong(w[3]) + d); Files.writeString(f.toPath(), String.join(" ", w)); }
    static void own(AwbInfo a, double r, double b, int[] m, String w) { is(a, r, b, m, w); ok(!(a.from instanceof X96Wb487), w + ": not the camera's own"); }
    static File file(String lens) { return new File(android.app.Application.dir, "x96wb487_" + lens); }
    public static void main(String[] x) throws Exception {
        loud = x.length > 0; android.app.Application.dir = Files.createTempDirectory("wb").toFile(); String P2 = "_p2", MAIN = "";
        // his pairs (50 MP red blue, DCG red blue): 26 Dec wall, 24 Dec street, 25 Dec living room, three of 23 Dec; either one first
        double[][] pairs = {{2.41992, 1.67676, 2.25098, 1.74316}, {2.416, 1.456, 2.320, 1.496}, {1.829, 2.073, 1.845, 1.980}, {1.459, 2.756, 1.468, 2.826}, {1.378, 2.796, 1.420, 3.035}, {1.459, 2.826, 1.404, 2.827}};
        for (double[] p : pairs) for (int k = 0; k < 2; k++) {
            int i = k * 2, j = 2 - i; String a = k == 0 ? MAIN : P2, b = k == 0 ? P2 : MAIN; wipe();
            own(shot(a, "4", p[i], p[i + 1], M1), p[i], p[i + 1], M1, "first photo"); s(31); is(shot(b, "4", p[j], p[j + 1], M2), p[i], p[i + 1], M1, "real pair, other profile"); s(40); is(shot(a, "4", p[i] * 1.03, p[i + 1] * .98, M2), p[i], p[i + 1], M1, "back again"); s(5); is(shot(b, "4", p[j] * .97, p[j + 1], M2), p[i], p[i + 1], M1, "and again");
        }
        System.out.println("his pairs, both ways: the same colours");
        // one profile only: every photo as before, whatever the light does
        for (String prof : new String[] {MAIN, P2}) { wipe(); Random z = new Random(1); for (int i = 0; i < 400; i++) { s(z.nextInt(20)); float r = 1.2f + 1.5f * z.nextFloat(), b = 1.4f + z.nextFloat(); int[] m = z.nextBoolean() ? M1 : M2; own(shot(prof, "" + (3 + z.nextInt(3)), r, b, m), r, b, m, "one profile"); } }
        System.out.println("one profile: as before");
        // every lens its own
        wipe(); shot(MAIN, "3", 2, 1.5, M1); s(1); shot(MAIN, "4", 2.2, 1.6, M2); s(1); own(shot(P2, "5", 2.05, 1.55, M1), 2.05, 1.55, M1, "lens without a photo"); s(1); is(shot(P2, "4", 2.1, 1.65, M1), 2.2, 1.6, M2, "lens 4"); s(1); is(shot(P2, "3", 2.1, 1.55, M2), 2, 1.5, M1, "lens 3");
        // too old, other light
        wipe(); shot(MAIN, "3", 2, 1.5, M1); s(119); is(shot(P2, "3", 2.1, 1.5, M2), 2, 1.5, M1, "119 s"); s(119); is(shot(P2, "3", 2.1, 1.5, M2), 2, 1.5, M1, "again 119 s"); s(70); own(shot(MAIN, "3", 2.01, 1.5, M2), 2.01, 1.5, M2, "over 5 minutes old"); s(3); is(shot(P2, "3", 2.1, 1.5, M1), 2.01, 1.5, M2, "from the new one");
        wipe(); shot(MAIN, "3", 2, 1.5, M1); s(121); own(shot(P2, "3", 2.1, 1.5, M2), 2.1, 1.5, M2, "121 s");
        for (double[] o : new double[][] {{1.4, 2.5}, {2.4, 1.5}, {2, 1.8}, {2, 1.2}, {2.2, 1.35}}) { wipe(); shot(MAIN, "3", 2, 1.5, M1); s(5); own(shot(P2, "3", o[0], o[1], M2), o[0], o[1], M2, "other light"); s(5); is(shot(MAIN, "3", o[0], o[1], M1), o[0], o[1], M2, "the new light is kept"); }
        wipe(); shot(MAIN, "3", 2, 1.5, M1); s(5); shot(P2, "3", 2.1, 1.5, M2); s(5); own(shot(P2, "3", 2.4, 1.5, M2), 2.4, 1.5, M2, "14 % within a profile"); 
        wipe(); shot(MAIN, "3", 2, 1.5, M1); s(5); is(shot(P2, "3", 2.1, 1.5, M2, 20000000, 9000), 2, 1.5, M1, "ISO of the other profile is another scale"); s(5); own(shot(MAIN, "3", 2.02, 1.5, M2, 20000000, 40), 2.02, 1.5, M2, "5 x brighter in the same profile");
        // restart of the phone, clock set, broken files
        wipe(); shot(MAIN, "3", 2, 1.5, M1); SystemClock.now -= 4000000; own(shot(P2, "3", 2.1, 1.5, M2), 2.1, 1.5, M2, "phone restarted"); wipe(); shot(MAIN, "3", 2, 1.5, M1); s(5); wall(file("3"), -3600000); own(shot(P2, "3", 2.1, 1.5, M2), 2.1, 1.5, M2, "phone restarted, an hour later");
        wipe(); shot(MAIN, "3", 2, 1.5, M1); byte[] good = Files.readAllBytes(file("3").toPath()); for (int i = 0; i < good.length; i++) { Files.write(file("3").toPath(), Arrays.copyOf(good, i)); own(shot(P2, "3", 2.1, 1.5, M2), 2.1, 1.5, M2, "file cut at " + i); }
        Random z = new Random(2); for (int i = 0; i < 3000; i++) { byte[] c = good.clone(); for (int q = 0; q < 3; q++) c[z.nextInt(c.length)] = (byte) z.nextInt(256); Files.write(file("3").toPath(), c); AwbInfo a = shot(P2, "3", 2.1, 1.5, M2); ok(a.r > 0 && a.b > 0 && a.r / 2.1 < 1.181 && a.r / 2.1 > .846, "broken file " + a.r); }
        // left alone, and nothing kept
        for (int c = 0; c < 8; c++) {
            wipe(); if (c != 7) { shot(MAIN, "3", 2, 1.5, M1); s(5); } byte[] was = file("3").exists() ? Files.readAllBytes(file("3").toPath()) : null; Cam q = new Cam("3", 2.1, 1.5, M2, 20000000, 200); LensValue.tag = P2;
            if (c == 0) acquire.off = true; if (c == 1) Pref.gcam = 1; if (c == 2) update_data.sAwbGains = 1; if (c == 3) q.v.put(CaptureResult.CONTROL_AWB_MODE, 5); if (c == 4) q.v.put(CaptureResult.CONTROL_AWB_LOCK, true); if (c == 5) q.several = Map.of("3", q); if (c == 6) tbt.fail = true; if (c == 7) q.v.remove(CaptureResult.COLOR_CORRECTION_GAINS);
            AwbInfo a = X96Wb487.k(q, null); if (c == 7) ok(a.r == 1, "no gains"); else own(a, 2.1, 1.5, M2, "left alone " + c); if (c < 6) ok(Arrays.equals(was, Files.readAllBytes(file("3").toPath())), "file touched " + c); acquire.off = tbt.fail = false; Pref.gcam = update_data.sAwbGains = 0;
        }
        wipe(); Cam q = new Cam("3", 2.1, 1.5, M2, 20000000, 200); q.v.remove(CaptureResult.CONTROL_AWB_MODE); q.v.remove(CaptureResult.CONTROL_AWB_LOCK); q.v.remove(CaptureResult.SENSOR_EXPOSURE_TIME); shot(MAIN, "3", 2, 1.5, M1); LensValue.tag = P2; is(X96Wb487.k(q, null), 2, 1.5, M1, "data without mode, lock, time");
        ok(q.a(CaptureResult.SENSOR_SENSITIVITY).equals(200), "other data");
        // no folder to write to: the camera's own, no crash
        File d = android.app.Application.dir; wipe(); android.app.Application.dir = new File(d, "gone"); own(shot(MAIN, "3", 2, 1.5, M1), 2, 1.5, M1, "no folder"); own(shot(P2, "3", 2.1, 1.5, M2), 2.1, 1.5, M2, "no folder"); android.app.Application.dir = d;
        // cost
        wipe(); long t = System.nanoTime(); for (int i = 0; i < 500; i++) shot((i & 1) == 0 ? MAIN : P2, "3", 2, 1.5, M1); System.out.printf("%.2f ms a photo here%n", (System.nanoTime() - t) / 5e8);
        wipe(); d.delete(); System.out.println(bad == 0 ? "ALL OK, " + n + " checks" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
}

import android.hardware.camera2.CaptureResult; import android.hardware.camera2.params.*; import android.os.SystemClock; import com.google.googlex.gcam.AwbInfo; import java.io.*; import java.nio.file.*; import java.util.*; import mod.*; import mod.Fix.*; import mod.lens.*;
public class Uw027 {
    static int bad, n; static final int[] M = {1, 2, 3, 4, -5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18}; static final long N = 130000000000L, D = 200000000L;
    static void ok(boolean b, String s) { n++; if (!b) { bad++; System.out.println("WRONG " + s); } }
    static Wb488.Cam cam(String id, double r, double b) { return new Wb488.Cam(id, r, b, M, 70000000, 1893); }
    static void fresh() { Wb488.wipe(); acquire.off = acquire.off27 = false; acquire.light = N; Pref.gcam = 0; update_data.sAwbGains = 0; LensValue.tag = ""; }
    static void one(double r, double b) { SystemClock.now += 400; for (int i = 0; i < 4; i++) { X96Uw027.seen(cam("2", r, b)); SystemClock.now += 400; } }
    static AwbInfo uw(double r, double b) { return X96Wb487.k(cam("3", r, b), null); }
    static void is(AwbInfo a, double r, double b, String w) { ok(Math.abs(a.r - r) < 2e-3 && Math.abs(a.b - b) < 2e-3 && a.m.equals(Arrays.toString(M)), w + ": " + a.r + " " + a.b + " instead of " + r + " " + b);
        RggbChannelVector o = new RggbChannelVector(9, 1, 1, 9), c = (RggbChannelVector) X96Wb487.clip(o); ok(c == o ? !(a.from instanceof X96Wb487) : c.getRed() == a.r && c.getBlue() == a.b, w + ": burnt places"); }
    public static void main(String[] x) throws Exception {
        Wb488.loud = x.length > 0; android.app.Application.dir = Files.createTempDirectory("wb").toFile();
        fresh(); is(uw(2.038, 1.801), 2.038 * 1.12, 1.801, "1x never seen, night"); fresh(); acquire.light = 8000000000L; is(uw(2.038, 1.801), 2.038, 1.801, "1x never seen, a room");
        // DB's pairs: 1x, ultrawide, what the picture says is right (measured on places in both photos)
        for (double[] p : new double[][] {{2.263, 1.745, 2.038, 1.801, 1.171, 1.008}, {2.247, 1.773, 2.089, 1.792, 1.101, 1.011}, {2.333, 1.741, 2.105, 1.837, 1.125, .967}, {2.333, 1.741, 2.097, 1.842, 1.132, .984}}) {
            fresh(); one(p[0], p[1]); SystemClock.now += 9000; AwbInfo a = uw(p[2], p[3]); is(a, p[0] * 1.03, p[1] * 1.03, "night pair");
            System.out.printf("night pair: red x %.3f (right %.3f), blue x %.3f (right %.3f)%n", a.r / p[2], p[4], a.b / p[3], p[5]); ok(Math.abs(a.r / p[2] / p[4] - 1) < .04 && Math.abs(a.b / p[3] / p[5] - 1) < .04, "not near the measured one");
        }
        fresh(); acquire.light = D; one(2.210, 1.672); is(uw(2.225, 1.735), 2.225, 1.735, "day pair"); one(2.150, 1.766); is(uw(2.124, 1.859), 2.124, 1.859, "day pair 2");
        fresh(); acquire.light = D; one(2.21, 1.67); acquire.light = 5000000000L; is(uw(2.038, 1.6), 2.038, 1.6, "1x seen by day, now a room");
        fresh(); one(2.263, 1.745); is(uw(2.30, 1.78), 2.30, 1.78, "the same already");
        fresh(); one(2.263, 1.745); for (double[] o : new double[][] {{1.40, 2.60}, {1.85, 2.2}, {2.9, 1.3}}) is(uw(o[0], o[1]), o[0], o[1], "other light"); acquire.light = 5000000000L; is(uw(2.0, 1.75), 2.263 * 1.03, 1.745 * 1.03, "a room, 1x seen");
        fresh(); one(2.263, 1.745); SystemClock.now += 170000; is(uw(2.038, 1.801), 2.263 * 1.03, 1.745 * 1.03, "under 3 minutes"); SystemClock.now += 20000; is(uw(2.038, 1.801), 2.038 * 1.12, 1.801, "over 3 minutes: as if 1x was not seen"); is(uw(1.5, 2.5), 1.5, 2.5, "over 3 minutes, lamp light");
        fresh(); one(2.263, 1.745); for (String id : new String[] {"2", "4", "5", "0", "1"}) is(X96Wb487.k(cam(id, 2.038, 1.801), null), 2.038, 1.801, "camera " + id);
        fresh(); one(2.263, 1.745); acquire.off27 = true; is(uw(2.038, 1.801), 2.038, 1.801, "off file"); acquire.off27 = false; Pref.gcam = 1; is(uw(2.038, 1.801), 2.038, 1.801, "GCam's own white balance"); Pref.gcam = 0; update_data.sAwbGains = 1; is(uw(2.038, 1.801), 2.038, 1.801, "neutral gains"); update_data.sAwbGains = 0;
        Wb488.Cam c = cam("3", 2.038, 1.801); c.v.put(CaptureResult.CONTROL_AWB_MODE, 5); is(X96Wb487.k(c, null), 2.038, 1.801, "white balance by hand"); c = cam("3", 2.038, 1.801); c.v.put(CaptureResult.CONTROL_AWB_LOCK, true); is(X96Wb487.k(c, null), 2.038, 1.801, "locked");
        // what is not noted of 1x
        fresh(); one(2.263, 1.745); SystemClock.now += 400; c = cam("2", 1.2, 3); c.v.put(CaptureResult.CONTROL_AWB_MODE, 5); X96Uw027.seen(c); X96Uw027.seen(cam("4", 1.2, 3)); X96Uw027.seen(null); c = cam("2", 1, 1); c.v.remove(CaptureResult.COLOR_CORRECTION_GAINS); X96Uw027.seen(c); is(uw(2.038, 1.801), 2.263 * 1.03, 1.745 * 1.03, "by hand, another lens, nothing: not noted"); SystemClock.now += 3000; X96Uw027.seen(cam("2", 2.1, 2)); SystemClock.now += 900; X96Uw027.seen(cam("2", 2.1, 2)); is(uw(2.038, 1.801), 2.263 * 1.03, 1.745 * 1.03, "first second: not noted"); SystemClock.now += 200; X96Uw027.seen(cam("2", 2.1, 1.8)); is(uw(2.038, 1.801), 2.1 * 1.03, 1.8 * 1.03, "after it: noted");
        fresh(); one(1.9, 1.9); one(2.263, 1.745); is(uw(2.038, 1.801), 2.263 * 1.03, 1.745 * 1.03, "the newest counts");
        fresh(); one(2.263, 1.745); SystemClock.now -= 5000000; is(uw(1.6, 2.4), 1.6, 2.4, "clock back"); 
        // two profiles: 487 goes first, as before
        fresh(); one(2.263, 1.745); is(uw(2.038, 1.801), 2.263 * 1.03, 1.745 * 1.03, "first profile"); LensValue.tag = "_p2"; SystemClock.now += 5000; is(uw(2.10, 1.80), 2.038, 1.801, "second profile takes over what 487 kept");
        Random z = new Random(5); for (int i = 0; i < 200000; i++) { fresh2(z); double r = 1.2 + 1.8 * z.nextDouble(), b = 1.2 + 2 * z.nextDouble(); if (z.nextBoolean()) one(1.2 + 1.8 * z.nextDouble(), 1.2 + 2 * z.nextDouble()); AwbInfo a = uw(r, b); double p = a.r / r, q = a.b / b; ok(p < 1.181 && p > 1 / 1.181 && q < 1.181 && q > 1 / 1.181, "too much: " + p + " " + q); }
        System.out.println(bad == 0 ? "ALL OK, " + n + " checks" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
    static int k; static void fresh2(Random z) { if (k++ % 500 == 0) Wb488.wipe(); SystemClock.now += 400000; acquire.light = (long) Math.pow(10, 8 + 4 * z.nextDouble()); }
}

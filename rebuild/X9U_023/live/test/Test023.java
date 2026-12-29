import android.graphics.Bitmap; import android.hardware.HardwareBuffer; import android.opengl.*; import android.os.*; import java.util.*;
/** X9U_023 on the simulated phone of 492: viewfinder of 3x and 10x without the veil */
public class Test023 {
    static int bad; static void ok(boolean b, String s) { System.out.println((b ? "ok    " : "WRONG ") + s); if (!b) bad++; } static boolean near(double a, double b, double e) { return Math.abs(a - b) <= e; }
    static double en(double v) { return v <= .0031308 ? v * 12.92 : 1.055 * Math.pow(v, 1 / 2.4) - .055; } static double de(double c) { return c <= .04045 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); }
    /** linear light -> what the GPU hands back: 48 x 36, square root; n dark places, the rest like the middle */
    static void scene(int n, double[] dark, double[] mid) { byte[] b = new byte[48 * 36 * 4]; for (int i = 0; i < 48 * 36; i++) for (int k = 0; k < 4; k++) b[i * 4 + k] = k == 3 ? -1 : (byte) Math.round(255 * Math.sqrt((i * 7 % 1728 < n ? dark : mid)[k])); GLES30.places = b; }
    static HardwareBuffer last; static Live492.View v; static HardwareBuffer u() { return last = v.u(); }
    static int off(String s) { int n = 0; for (String l : acquire.log) if (l.contains(s)) n++; return n; }
    public static void main(String[] a) throws Exception {
        double[] dark = {.0512, .0373, .0312}, mid = {.0755, .0557, .0412}; scene(30, dark, mid); mod.lens.mdmitriev.AuxButtonsLayout.GetMode = 1; v = new Live492.View(1440, 1080);
        for (int i = 0; i < 10; i++) u(); ok(v.plain == 10 && acquire.log.isEmpty() && Live492.threads() == 0, "1x, ultrawide, FILTERS off: GCam's own pictures, no thread, nothing in the log");
        X96Phone.tele = "4"; X96Phone.iso = 12750; u(); double h = .92 * .0312, m = .2126 * .0755 + .7152 * .0557 + .0722 * .0412, md = .2126 * .0512 + .7152 * .0373 + .0722 * .0312, mean = m + (md - m) * 30 / 1728;
        ok(near(last.haze, h, 3e-4) && near(last.gain, mean * (1 - h) / (mean - h), .03) && v.lut == 1 && last.amount == 0, "3x, DB's wardrobe: right from the first picture on, veil " + last.haze + ", x " + last.gain); int l0 = GLES30.looks; ok(l0 == 1, "measured once");
        for (int i = 0; i < 40; i++) { u(); Thread.sleep(20); } ok(v.wrong == 0 && v.lut == 41 && GLES30.looks - l0 >= 3 && GLES30.looks - l0 <= 6, "every picture swapped, measured " + (GLES30.looks - l0) + " times in 0.8 s"); ok(Arrays.equals(GLES30.set.get("mat"), X96Phone.mat), "matrix of the lens");
        // another scene: slowly
        scene(30, new double[] {.004, .003, .003}, new double[] {.2, .2, .2}); float was = last.haze; double jump = 0; for (int i = 0; i < 120; i++) { float p = last.haze; u(); jump = Math.max(jump, Math.abs(last.haze - p)); Thread.sleep(20); } ok(near(last.haze, .92 * .003, 6e-4) && jump < was * .5 && last.gain < 1.05, "scene with real black: hardly anything taken off (" + last.haze + "), and no jump (" + jump + ")");
        // grey wall, daylight
        X96Phone.iso = 100; scene(0, dark, new double[] {.3, .3, .3}); for (int i = 0; i < 150; i++) { u(); Thread.sleep(20); } ok(last.haze <= .01201f && last.gain < 1.05, "grey wall by day: at most 0.012, here " + last.haze + ", x " + last.gain); X96Phone.iso = 16000; for (int i = 0; i < 120; i++) { u(); Thread.sleep(20); } ok(last.haze <= .0503f && last.haze > .045f, "grey wall at ISO 16000: at most 0.05, " + last.haze);
        scene(0, dark, new double[] {0, 0, 0}); for (int i = 0; i < 120; i++) { u(); Thread.sleep(20); } ok(last.haze < 1e-3 && last.gain >= 1 && last.gain <= 3 && last.gain == last.gain, "lens covered: " + last.haze + ", x " + last.gain); scene(0, dark, new double[] {1, 1, 1}); for (int i = 0; i < 60; i++) { u(); Thread.sleep(20); } ok(last.gain >= 1 && last.gain < 1.1, "all white: x " + last.gain);
        // other lens: at once
        scene(30, dark, mid); X96Phone.tele = "5"; u(); ok(near(last.haze, h, 3e-4), "10x: right from the first picture on"); X96Phone.tele = null; int n = v.plain; for (int i = 0; i < 5; i++) u(); ok(v.plain == n + 5, "back on 1x: GCam's own pictures"); X96Phone.tele = "5"; u();
        // still picture: the same as the GPU
        Bitmap b = new Bitmap(false); b.w = 4; b.h = 1; b.px = new int[] {0xff363636, 0xff4c4038, 0xffffffff, 0x80a08060}; int[] px = b.px.clone(); X96Lut492.still(b); boolean same = true; StringBuilder t = new StringBuilder(); double hz = last.haze, g = last.gain; float[] M = X96Phone.mat;
        for (int i = 0; i < 4; i++) { double[] l = new double[3], r = new double[3]; for (int k = 0; k < 3; k++) l[k] = Math.max(0, de((px[i] >> 16 - 8 * k & 255) / 255.) - hz) / (1 - hz); for (int k = 0; k < 3; k++) r[k] = Math.max(0, M[k * 3] * l[0] + M[k * 3 + 1] * l[1] + M[k * 3 + 2] * l[2]);
            double q = (.2126 * l[0] + .7152 * l[1] + .0722 * l[2]) / Math.max(.2126 * r[0] + .7152 * r[1] + .0722 * r[2], 1e-5), x = Math.max(r[0], Math.max(r[1], r[2])) * q; for (int k = 0; k < 3; k++) { int w = (int) Math.round(255 * en(Math.min(1, r[k] * q * g / (1 + (g - 1) * x)))), z = b.px[i] >> 16 - 8 * k & 255; same &= Math.abs(w - z) <= 1; t.append(z).append(k == 2 ? "  " : ","); } same &= b.px[i] >>> 24 == px[i] >>> 24; }
        ok(same, "still while the lens changes: " + t); X96Phone.tele = null; b.px = px.clone(); X96Lut492.still(b); ok(!Arrays.equals(b.px, px), "also when the new lens is already asked for"); Thread.sleep(1600); b.px = px.clone(); X96Lut492.still(b); ok(Arrays.equals(b.px, px), "not later than 1.5 s after the last one");
        // video, failure
        X96Phone.tele = "4"; mod.lens.mdmitriev.AuxButtonsLayout.GetMode = 2; n = v.plain; u(); ok(v.plain == n + 1, "video: as it is saved"); mod.lens.mdmitriev.AuxButtonsLayout.GetMode = 1; u(); ok(last.gain > 1, "photo again"); int s0 = off("X9U_023"); ok(s0 >= 3 && s0 <= 8, s0 + " lines in the log, first: " + acquire.log.stream().filter(x -> x.contains("X9U_023")).findFirst().get());
        GLES30.error = 0x505; HardwareBuffer p = u(); ok(p.f != 1 && !p.closed, "GPU error: that very picture as it came"); for (int i = 0; i < 5; i++) u(); ok(v.lut > 0 && off("failed") == 1 && last.f != 1, "and plain until the app starts again"); v.close(); Thread.sleep(300); ok(Live492.threads() == 0 && EGL14.contexts == 0 && HardwareBuffer.open.get() == 0, "nothing left behind"); ok(v.wrong == 0, "never drawn into a picture that is on the screen");
        System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
}

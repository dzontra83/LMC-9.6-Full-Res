import android.app.AppGlobals;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.params.ColorSpaceTransform;
import android.hardware.camera2.params.RggbChannelVector;
import android.os.SystemClock;
import com.google.googlex.gcam.AwbInfo;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.TreeMap;
import mod.Fix.Pref;
import mod.lens.LensValue;
import mod.update_data;

/**
 * X96_487: the 50 MP and the DCG profile of a lens use the same white balance. With GCam's own AWB off the photo gets red, blue and the colour matrix from the camera, which measures the light
 * from scratch in every profile: the same wall came out 12 % colder in DCG (26 Dec), with the same JWB values in both. Now the first photo keeps its colours (the camera's, as before), and a photo
 * of the same lens in another profile takes them over as long as the light is the same: at most 2 minutes after the last photo with them, 5 after the first, and what the camera measures now not
 * further away than 18 % (12 % once this profile has taken part), and not from a room into daylight or back. JWB is applied afterwards, per profile, as before. Photos in one profile only: nothing changes.
 * A change of profile restarts the app, so the colours are kept in a small file per lens.
 * X96_488: the light of the last photo with these colours counts, on one scale (the camera's ISO in 12 MP is 8 x too high), and only a step into or out of daylight stops them: the lamp and the dark table
 *   beside it are the same light. On the 85 mm the sensor gives 3 % less red and 2 % more blue in DCG than in 50 MP (four pairs), so there the values of the two differ by that. Off: x96_wb488_off.txt (the 85 mm part).
 * X9U_027 (OPPO): where nothing is taken over here, X96Uw027 looks at the ultrawide.
 * Left alone: GCam's own AWB on, "neutral AWB gains", white balance not automatic or locked, a camera made of several. Off: x96_wb487_off.txt.
 */
public final class X96Wb487 implements pro {
    private static final long IDLE = 120000, AGE = 300000;
    private static final double FIRST = Math.log(1.18), SAME = Math.log(1.12), STEP = 4, DAY = 1.5e9, RED85 = 1.03, BLUE85 = .98;     // DAY: viewfinder ns x ISO of 50 MP; darker is a room (as in X96Dark483)
    private static volatile RggbChannelVector shot;     // the colours of the photo that is taken when they are not the camera's own

    /** the colours kept for one lens */
    private static final class Kept {
        long born, used, wall; boolean fifty; double light; float[] g; int[] m; String from; final Map<String, double[]> seen = new TreeMap<>();       // profile -> red, blue as the camera measured them when it first took part
    }

    private final pro p; private final RggbChannelVector gains; private final ColorSpaceTransform matrix;
    private X96Wb487(pro p, Kept k, double r, double b) { this.p = p; gains = new RggbChannelVector((float) (k.g[0] * r), k.g[1], k.g[2], (float) (k.g[3] * b)); matrix = new ColorSpaceTransform(k.m); }

    /** X9U_027: other red and blue, the matrix of the frame */
    X96Wb487(pro p, RggbChannelVector g) { this.p = p; gains = g; matrix = (ColorSpaceTransform) p.a(CaptureResult.COLOR_CORRECTION_TRANSFORM); }

    /** in place of tbt.k where GCam makes the white balance of a photo (Lila.T, force_wb) */
    public static AwbInfo k(pro p, pnu c) {
        shot = null;
        try { X96Wb487 q = pick(p); if (q == null) q = X96Uw027.pick(p); if (q != null) { AwbInfo a = tbt.k(q, c); shot = q.gains; return a; } } catch (Throwable e) { shot = null; acquire.lg("X96_487 failed, the camera's own white balance: " + e); }
        return tbt.k(p, c);
    }

    /** the gains the RAW highlight clip (382) makes burnt places white with: those of the photo */
    public static Object clip(Object own) { Object s = shot; return s == null ? own : s; }

    private static X96Wb487 pick(pro p) {
        if (p == null || acquire.flag154("x96_wb487_off.txt") || update_data.sAwbGains != 0 || Pref.MenuValue(LensValue.SetLensKeyValue("pref_gcam_awb_key")) != 0) return null;
        Map several = p.i(); if (several != null && !several.isEmpty()) return null;
        Object mode = p.a(CaptureResult.CONTROL_AWB_MODE); if (mode != null && ((Integer) mode).intValue() != 1 || Boolean.TRUE.equals(p.a(CaptureResult.CONTROL_AWB_LOCK))) return null;
        RggbChannelVector g = (RggbChannelVector) p.a(CaptureResult.COLOR_CORRECTION_GAINS); ColorSpaceTransform m = (ColorSpaceTransform) p.a(CaptureResult.COLOR_CORRECTION_TRANSFORM); String lens = p.b();
        if (g == null || m == null || lens == null || !(g.getRed() > 0 && g.getBlue() > 0 && g.getGreenEven() > 0 && g.getGreenOdd() > 0)) return null;
        String prof = LensValue.getCurrentProfileTag(); prof = prof == null || prof.isEmpty() ? "main" : prof; File f = new File(AppGlobals.getInitialApplication().getFilesDir(), "x96wb487_" + lens.replaceAll("[^0-9A-Za-z]", "_"));
        double green = (g.getGreenEven() + g.getGreenOdd()) / 2; boolean fifty = acquire.on(); double[] own = {g.getRed() / green, g.getBlue() / green}; double light = light(p) / (fifty ? 1 : 8); long now = SystemClock.elapsedRealtime(), wall = System.currentTimeMillis();
        Kept k = load(f); String no = null; boolean one = false; double r = 1, b = 1;
        if (k != null && k.fifty != fifty && lens.equals("5") && !acquire.flag154("x96_wb488_off.txt")) { r = fifty ? 1 / RED85 : RED85; b = fifty ? 1 / BLUE85 : BLUE85; }
        if (k == null) no = "nothing kept";
        else if (now < k.used || now - k.used > IDLE || now - k.born > AGE || Math.abs(wall - k.wall - (now - k.used)) > 30000) no = "kept ones too old";
        else {
            double[] s = k.seen.get(prof); double gk = (k.g[1] + k.g[2]) / 2; one = s != null && k.seen.size() == 1;
            if (one) no = "only this profile";
            else if (s == null ? far(own, new double[] {k.g[0] * r / gk, k.g[3] * b / gk}, FIRST) : far(own, s, SAME)) no = "other colour of the light";
            else if (light > 0 && k.light > 0 && Math.min(light, k.light) < DAY && Math.max(light, k.light) > STEP * Math.min(light, k.light)) no = "into or out of daylight";
        }
        String me = String.format(Locale.US, "lens %s %s: camera red %.3f blue %.3f", lens, prof, own[0], own[1]);
        if (no == null) {
            if (!k.seen.containsKey(prof)) k.seen.put(prof, own);
            long age = (now - k.born) / 1000; k.used = now; k.wall = wall; k.light = light; save(f, k); X96Wb487 q = new X96Wb487(p, k, r, b);
            acquire.lg("X96_487 white balance " + me + String.format(Locale.US, ", uses the one of %s from %d s ago: red %.3f blue %.3f", k.from, age, q.gains.getRed(), q.gains.getBlue()) + (r == 1 ? "" : " (85 mm, 50 MP and DCG differ)")); return q;
        }
        k = new Kept(); k.born = k.used = now; k.wall = wall; k.fifty = fifty; k.light = light; k.from = prof; k.seen.put(prof, own); k.g = new float[] {g.getRed(), g.getGreenEven(), g.getGreenOdd(), g.getBlue()}; k.m = new int[18]; m.copyElements(k.m, 0);
        save(f, k); if (!one) acquire.lg("X96_487 white balance " + me + ", kept for the other profile (" + no + ")"); return null;
    }

    private static boolean far(double[] a, double[] b, double most) { double r = Math.log(a[0] / b[0]), l = Math.log(a[1] / b[1]); return !(Math.abs(r) <= most && Math.abs(l) <= most && Math.abs(r - l) <= most); }
    private static double light(pro p) { Object t = p.a(CaptureResult.SENSOR_EXPOSURE_TIME), i = p.a(CaptureResult.SENSOR_SENSITIVITY); return t instanceof Long && i instanceof Integer ? (double) ((Long) t).longValue() * ((Integer) i).intValue() : 0; }

    private static void save(File f, Kept k) {
        StringBuilder s = new StringBuilder("488 ").append(k.born).append(' ').append(k.used).append(' ').append(k.wall).append(' ').append(k.from).append(' ').append(k.fifty ? 1 : 0).append(' ').append(k.light);
        for (float x : k.g) s.append(' ').append(x); for (int x : k.m) s.append(' ').append(x);
        for (Map.Entry<String, double[]> e : k.seen.entrySet()) { s.append(' ').append(e.getKey()); for (double x : e.getValue()) s.append(' ').append(x); }
        try (FileOutputStream o = new FileOutputStream(f)) { o.write(s.append(" end").toString().getBytes("UTF-8")); } catch (Exception e) { f.delete(); acquire.lg("X96_487 not kept: " + e); }
    }

    /** null: none, or not a whole one */
    private static Kept load(File f) { try { return f.isFile() ? read(f) : null; } catch (Exception e) { return null; } }

    private static Kept read(File f) throws Exception {
        byte[] b = new byte[4096]; FileInputStream i = new FileInputStream(f); int n = i.read(b); i.close(); if (n <= 0) return null;
        String[] w = new String(b, 0, n, "UTF-8").split(" "); int c = 29, e = w.length - 1; if (e < c + 3 || !w[0].equals("488") || !w[e].equals("end") || (e - c) % 3 != 0) return null;
        Kept k = new Kept(); k.born = Long.parseLong(w[1]); k.used = Long.parseLong(w[2]); k.wall = Long.parseLong(w[3]); k.from = w[4]; k.fifty = w[5].equals("1"); k.light = Double.parseDouble(w[6]); k.g = new float[4]; k.m = new int[18];
        for (int j = 0; j < 4; j++) { k.g[j] = Float.parseFloat(w[7 + j]); if (!(k.g[j] > 0)) return null; }
        for (int j = 0; j < 18; j++) k.m[j] = Integer.parseInt(w[11 + j]);
        for (int j = c; j < e; j += 3) k.seen.put(w[j], new double[] {Double.parseDouble(w[j + 1]), Double.parseDouble(w[j + 2])});
        return k;
    }

    // the camera's data of the frame, with other colours
    @Override public Object a(CaptureResult.Key key) { return CaptureResult.COLOR_CORRECTION_GAINS.equals(key) ? gains : CaptureResult.COLOR_CORRECTION_TRANSFORM.equals(key) ? matrix : p.a(key); }
    @Override public String b() { return p.b(); }
    @Override public int d() { return p.d(); }
    @Override public long e() { return p.e(); }
    @Override public prj f() { return p.f(); }
    @Override public List g() { return p.g(); }
    @Override public Map h() { return p.h(); }
    @Override public Map i() { return p.i(); }
    @Override public pic j() { return p.j(); }
    @Override public Object dy(Class c) { return p.dy(c); }
}

import java.util.*;
import android.os.SystemClock;

/** X96_491: the ISO that decides the strength of the noise reduction follows the photo's own shutter. Uses the stand-ins of X96_490/java/test/fake. */
public class Test491 {
    static int bad; static void ok(String s, boolean b) { if (!b) bad++; System.out.println((b ? "ok     " : "WRONG  ") + s); }
    static void looks(int k, float... v) { double n = SystemClock.now - 100000; float[][] a = new float[k][]; for (int i = 0; i < k; i++) { a[i] = new float[5]; a[i][0] = (float) (n - 50 - 200 * i); System.arraycopy(v, 0, a[i], 1, 4); } try { java.lang.reflect.Field f = X96Move490.class.getDeclaredField("seen"); f.setAccessible(true); f.set(null, a); } catch (Exception e) { throw new RuntimeException(e); } }
    static Object[] plan(long e, int s) { Long t = Long.valueOf(e); Integer i = Integer.valueOf(s); Object a = X96Move490.iso(t, i), b = X96Move490.et(t, i); return new Object[] {b, a}; }

    public static void main(String[] x) {
        Map<Object, Object> P = System.getProperties(); P.put("X96ID", "3"); P.put("X96VET", 20000000L); mod.what_now.GetMode = 1; acquire.on = true; acquire.vt = 9760000000L;
        Integer v = Integer.valueOf(488); ok("no photo yet: as it is", X96Move490.noisy(v) == v);
        SystemClock.now += 5000; looks(3, 1, .51f, .042f, 1); Object[] a = plan(33333333, 209); ok("the phone's own case, 1/30 s ISO 209 -> " + a[0] + " ns ISO " + a[1], a[0].equals(10000000L) && a[1].equals(697));
        int n = acquire.log.size(); Object w = X96Move490.noisy(v); ok("viewfinder ISO 488 counts as " + w, w.equals(1627)); X96Move490.noisy(v); ok("asked twice: the same, one line in the log", X96Move490.noisy(v).equals(1627) && acquire.log.size() == n + 1); System.out.println("       " + acquire.log.get(n));
        int s = Math.max(0, Math.min(256, ((Integer) w - 800) * 256 / 2400)), l = Math.max(0, Math.min(128, ((Integer) w - 400) * 128 / 1200)); ok("noise reduction: colour " + s + ", brightness " + l + " of 128, not left out any more (it was 0 and 9)", s == 88 && l == 128 && X96Sharp490.luma(s, l) == 128);
        SystemClock.now += 801; ok("a second later: as it is", X96Move490.noisy(v) == v);
        SystemClock.now += 5000; looks(6, 0, 0, 0, 0); a = plan(34700000, 1415); Object u = X96Move490.noisy(Integer.valueOf(1600)); ok("nothing moves, " + a[0] + " ns ISO " + a[1] + ": 1600 counts as " + u, u.equals((int) Math.rint(1600.0 * (Integer) a[1] / 1415)) && (Integer) u < 1200);
        SystemClock.now += 5000; looks(0, 0, 0, 0, 0); a = plan(33333333, 209); ok("shutter stays: as it is", X96Move490.noisy(v) == v && a[1].equals(209));
        SystemClock.now += 5000; looks(3, 1, .51f, .042f, 1); acquire.off.add("x96_motion490_off.txt"); a = plan(33333333, 210); ok("off file: as it is", X96Move490.noisy(v) == v); acquire.off.clear();
        SystemClock.now += 5000; looks(3, 1, .51f, .042f, 1); plan(33333333, 209); ok("not a number: as it is", X96Move490.noisy("x") == "x" && X96Move490.noisy(null) == null); ok("never over 25600", X96Move490.noisy(Integer.valueOf(20000)).equals(25600));
        System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad == 0 ? 0 : 1);
    }
}

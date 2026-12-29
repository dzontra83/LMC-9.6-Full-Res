import android.hardware.camera2.*;
import android.hardware.vivocamera.VivoCameraManager;
import java.io.*;
import java.util.*;
import java.util.zip.*;

/** version 2 of the app (viewfinder, press) against the pretend camera */
public class Run2 {
    static int bad; static void ok(String s, boolean b, Object o) { System.out.println((b ? "ok     " : "WRONG  ") + s + (b ? "" : ": " + o)); if (!b) bad++; }
    static Object field(Object o, String n) throws Exception { java.lang.reflect.Field f = o.getClass().getDeclaredField(n); f.setAccessible(true); return f.get(o); }
    static void call(Object o, String n) throws Exception { java.lang.reflect.Method m = n.equals("onCreate") ? o.getClass().getDeclaredMethod(n, android.os.Bundle.class) : o.getClass().getDeclaredMethod(n); m.setAccessible(true); if (n.equals("onCreate")) m.invoke(o, (Object) null); else m.invoke(o); }
    static void set(String n, int v) throws Exception { java.lang.reflect.Field f = Class.forName("xenius.probe.Probe").getDeclaredField(n); f.setAccessible(true); f.setInt(null, v); }
    static File dir; static Object a; static android.widget.Button[] b;
    static Map<String, byte[]> zip() throws Exception { Map<String, byte[]> m = new LinkedHashMap<>(); File[] f = dir.listFiles(); if (f == null || f.length != 1) throw new Exception("files: " + Arrays.toString(f)); try (ZipFile z = new ZipFile(f[0])) { for (Enumeration<? extends ZipEntry> e = z.entries(); e.hasMoreElements(); ) { ZipEntry q = e.nextElement(); m.put(q.getName(), z.getInputStream(q).readAllBytes()); } } f[0].delete(); return m; }
    static void start(Cam.What w) throws Exception {
        Cam.what = w; Cam.errors.clear(); Cam.readers.clear(); Cam.shots.clear(); Cam.n = Cam.opened = 0; android.widget.Button.all.clear(); VivoCameraManager.m.put(33, -1); VivoCameraManager.m.put(40, 0);
        java.lang.reflect.Constructor<?> k = Class.forName("xenius.probe.Main").getDeclaredConstructor(); k.setAccessible(true); a = k.newInstance(); call(a, "onCreate"); call(a, "onStart"); b = android.widget.Button.all.toArray(new android.widget.Button[0]); until("Best in");
    }
    static String big() throws Exception { return ((android.widget.TextView) field(a, "big")).text; }
    static void until(String s) throws Exception { long t = System.currentTimeMillis(); while (!big().contains(s) && System.currentTimeMillis() - t < 60000) Thread.sleep(20); if (!big().contains(s)) throw new Exception("waited for " + s + ": " + big()); }
    static void end() throws Exception { call(a, "onStop"); long t = System.currentTimeMillis(); while ((VivoCameraManager.m.get(40) != 0 || Cam.live()) && System.currentTimeMillis() - t < 10000) Thread.sleep(20); Thread.sleep(100); ok("   left: camera closed, pictures closed, keys as before", !Cam.live() && Cam.errors.isEmpty() && Cam.readers.stream().allMatch(r -> r.closed) && VivoCameraManager.m.get(40) == 0 && VivoCameraManager.m.get(33) == -1 && android.content.Context.prefs.isEmpty(), Cam.errors + " " + VivoCameraManager.m + " " + android.content.Context.prefs); }
    static int mode(CaptureRequest q) { int[] m = q == null ? null : (int[]) q.m.get("vivo.control.forceSensorMode"); return m == null ? -1 : m[0]; }
    static boolean ids(CaptureRequest q) { return q.m.containsKey("vivo.control.requestId"); }
    public static void main(String[] x) throws Exception {
        dir = new File(x[0]); android.content.ContentResolver.dir = x[0]; set("FIRST", 900); set("NEXT", 700); set("OPEN", 500); set("REST", 5); set("SICK", 60);
        // as on 29 Dec: cells when the mode is on session and still; 50 MP in cells of 2 x 2; vivo's own way sorted
        Cam.What day = (n, cam, s, q) -> n == 0 ? "strict" : q != null && mode(q) == 0 ? "4" : mode(q) == 3 || mode(q) == 4 ? "2" : q != null && ids(q) ? "sorted" : q == null ? "" : "nothing";
        start(day); b[2].click.onClick(b[2]); until("Done"); String t = big(); Map<String, byte[]> z = zip(); String i = new String(z.get("result.txt")); System.out.println(i.replaceAll("(?m)^", "       ")); for (String s : new String(z.get("info.txt")).split("\n")) if (s.contains("12 MP")) System.out.println("       " + s);
        ok("35 mm: everything as on the phone, cells said", t.contains("CELLS OF 4 x 4, 3 of 3") && i.split("\n").length == 5 && i.contains("mp50: CELLS OF 2 x 2, 3 of 3") && i.contains("sorted: sorted, 1 of 1") && i.contains("six: CELLS OF 4 x 4, 6 of 6") && i.contains("photos: CELLS OF 4 x 4, 9 of 9"), t + i); ok("   pieces: 5 + 5 + 3", z.keySet().stream().filter(s -> s.startsWith("cells_")).filter(s -> s.endsWith(".raw")).count() == 5 && z.keySet().stream().filter(s -> s.startsWith("mp50_")).filter(s -> s.endsWith("1024.raw")).count() == 5 && z.keySet().stream().filter(s -> s.endsWith(".raw")).count() == 13 && z.get("cells_1_x7136_y5104_2048.raw") != null && z.get("mp50_1_x3568_y2552_1024.raw") != null, z.keySet());
        for (Object[] s : Cam.shots) System.out.println("       camera " + s[1] + ", mode " + mode((CaptureRequest) s[2]) + "/" + mode(((List<CaptureRequest>) s[3]).get(0)) + ", " + ((List<?>) s[3]).size() + " pictures, " + s[4] + " streams, keys " + s[5]);
        b[1].click.onClick(b[1]); until("85 mm. Best"); b[2].click.onClick(b[2]); until("Done"); z = zip(); i = new String(z.get("result.txt")); ok("then the 85 mm", big().contains("CELLS OF 4 x 4, 3 of 3") && new String(z.get("info.txt")).contains("85mm"), i); end();
        start((n, cam, s, q) -> n == 0 ? "strict" : q == null ? "" : "nothing"); b[2].click.onClick(b[2]); until("Done"); z = zip(); i = new String(z.get("result.txt")); ok("nothing works: said, the viewfinder is back, another press works", i.split("\n").length == 5 && !i.contains("CELLS"), i); Cam.what = day; b[2].click.onClick(b[2]); Thread.sleep(300); until("Done"); z = zip(); ok("", big().contains("CELLS OF 4 x 4"), big()); end();
        start((n, cam, s, q) -> n == 0 ? "strict" : q == null ? "" : "crash"); b[2].click.onClick(b[2]); until("Done"); z = zip(); i = new String(z.get("result.txt")); ok("the camera service falls over at each kind: key 40 is set again, all have their turn", i.split("\n").length == 5 && i.split("camera taken away").length == 6 && !i.contains("Exception"), i); end();
        start(day); b[2].click.onClick(b[2]); Thread.sleep(700); end(); z = zip(); ok("app left in the middle: the file is whole", z.containsKey("info.txt"), z.keySet()); call(a, "onStart"); until("Best in"); b[2].click.onClick(b[2]); until("Done"); zip(); ok("   and it goes on when the app comes back", big().contains("CELLS OF 4 x 4"), big()); end();
        System.out.println(bad == 0 ? "ALL OK" : "WRONG: " + bad); System.exit(bad);
    }
}

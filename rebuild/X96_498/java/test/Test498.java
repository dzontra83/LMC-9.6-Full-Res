import android.hardware.HardwareBuffer; import android.hardware.camera2.*; import android.os.SystemClock; import java.util.*;
/** X96View498 on a simulated phone; every run of the app has its own classes, the disk stays */
public class Test498 {
    static List<String> log = new ArrayList<>(); static Set<String> files = new HashSet<>();
    static final class Dev extends CameraDevice { final String i; Dev(String i) { this.i = i; } public String getId() { return i; } }
    static final class Ses extends CameraCaptureSession { final Dev d; Ses(String i) { d = new Dev(i); } public CameraDevice getDevice() { return d; } }
    static final List<pck> L = new ArrayList<>(Arrays.asList(new pck(8192, 6144), new pck(4096, 3072), new pck(2048, 1536), new pck(1920, 1440), new pck(1920, 1080), new pck(1440, 1080), new pck(1024, 768)));
    static final nne VIDEO = new nne(); static final pog BACK = new pog(); static final double S = 4 / 3.;
    static int size(List<pck> l, double r, pog f, nne m, String id) { X96View498.ask(l, new pby(r), f, m, new pnx(id)); int c = X96View498.cap(1080); if (X96View498.cap(1080) != 1080) throw new Error("not cleared"); return c; }
    static int size(String id) { return size(L, S, BACK, nne.b, id); }
    static void show(int k, int w, int ms) { HardwareBuffer b = new HardwareBuffer(w, w * 3 / 4); for (int i = 0; i < k; i++) { SystemClock.pass(ms); X96View498.seen(b); } }
    static Ses go(String id, int k) { int c = size(id); Ses s = new Ses(id); X96View498.open(s); show(k, c == 1440 ? 1920 : 1440, 33); return s; }
    static boolean said(String x) { for (String s : log) if (s.contains(x)) return true; return false; }
    static void ok(boolean b, String s) { System.getProperties().put("OUT", System.getProperties().get("OUT") + (b ? "ok    " : "WRONG ") + s + "\n"); if (!b) { System.getProperties().put("BAD", 1); System.getProperties().put("OUT", System.getProperties().get("OUT") + "      " + String.join("\n      ", log) + "\n"); } }

    static void run(int k) {
        Map<String, Object> d = android.content.Shared.disk; Ses s, u;
        switch (k) {
        case 0: d.clear(); ok(size(L, S, pog.a, nne.b, "1") == 1080, "front camera: as before"); ok(size(L, S, BACK, VIDEO, "3") == 1080, "video: as before"); ok(size(L, 16 / 9., BACK, nne.b, "3") == 1080, "16:9: as before"); ok(size(L, 1, BACK, nne.b, "3") == 1080, "1:1: as before"); ok(log.isEmpty(), "and nothing said");
            s = go("3", 29); ok("3h".equals(d.get("try")) && !d.containsKey("3h"), "new lens: on trial"); show(1, 1920, 33); ok(Integer.valueOf(1).equals(d.get("3h")) && !d.containsKey("try") && said("camera 3, 50 MP: the larger viewfinder works"), "30 pictures: passed"); ok(said("offers in 4:3: 2048x1536 1920x1440 1440x1080; 1920x1440 in 16666 us"), "the camera's sizes are in the log");
            show(20, 1920, 33); show(1, 1920, 90); X96View498.closed(s); ok(said("viewfinder 1920x1440: 51 pictures, 34.14 ms apart, 1 times more than 60 ms, longest 90 ms"), "smoothness is in the log"); int n = log.size(); X96View498.closed(s); ok(log.size() == n, "said once");
            go("4", 3); go("5", 40); ok(!d.containsKey("4h") && !d.containsKey("try") && Integer.valueOf(1).equals(d.get("5h")), "changed the lens after 3 pictures: nothing held against it"); SystemClock.pass(20000); ok(mod.add.starts == 0, "no restart"); ok(CameraManager.asked == 3, "each camera asked once"); break;
        case 1: d.clear(); ok(size("4") == 1440, "refused session: tried"); X96View498.failed(new Ses("4")); ok(Integer.valueOf(-2).equals(d.get("4h")) && !d.containsKey("try"), "one refusal is enough"); ok(mod.add.starts == 0, "not at once"); SystemClock.pass(600); ok(mod.add.starts == 1 && mod.add.camera_fast_restart == 1, "the app starts again"); ok(size("4") == 1080, "old size, also in this run"); break;
        case 2: ok(size("4") == 1080 && said("camera 4, 50 MP: viewfinder as before"), "next run: old size on this lens"); s = new Ses("4"); X96View498.open(s); show(40, 1440, 33); ok(!d.containsKey("try") && said("viewfinder pictures 1440x1080"), "no trial"); acquire.on = false; ok(size("4") == 1440, "its 12 MP profile is another matter"); ok(size("5") == 1440, "so are the other lenses"); X96View498.failed(new Ses("4")); SystemClock.pass(900); ok(mod.add.starts == 0 && !d.containsKey("5n"), "a refusal of another camera is not held against this one"); break;
        case 3: d.clear(); size("5"); X96View498.error(new Dev("5"), 1); ok(!d.containsKey("5h"), "camera in use by another app: does not count"); X96View498.error(new Dev("5"), 4); ok(Integer.valueOf(-1).equals(d.get("5h")), "camera error: one point"); ok(size("5") == 1080, "old size for this run"); mod.add.hdr_processing = 1; SystemClock.pass(900); ok(mod.add.starts == 0, "a photo is being processed: no restart"); break;
        case 4: ok(size("5") == 1440, "second try"); X96View498.open(new Ses("5")); SystemClock.pass(5900); ok(Integer.valueOf(-1).equals(d.get("5h")), "waits 6 s for a picture"); SystemClock.pass(200); ok(Integer.valueOf(-2).equals(d.get("5h")) && said("no picture for 6 s"), "second failure: old size from now on"); SystemClock.pass(600); ok(mod.add.starts == 1, "the app starts again"); break;
        case 5: d.clear(); size("9"); X96View498.open(new Ses("9")); System.getProperties().put("X96STOP282", "1"); SystemClock.pass(7000); ok(!d.containsKey("9h") && !d.containsKey("try") && mod.add.starts == 0, "left the app before the first picture: nothing held against it"); System.getProperties().remove("X96STOP282"); size("9"); X96View498.open(new Ses("9")); ok("9h".equals(d.get("try")), "on trial, then the app dies"); break;
        case 6: ok(size("9") == 1440 && Integer.valueOf(-1).equals(d.get("9h")), "counts as one"); X96View498.open(new Ses("9")); break;
        case 7: ok(size("9") == 1080 && Integer.valueOf(-2).equals(d.get("9h")), "twice: old size"); break;
        case 8: d.clear(); files.add("x96_view498_off.txt"); ok(size("3") == 1080 && size("3") == 1080 && Collections.frequency(log, "X96_498 viewfinder as before: x96_view498_off.txt") == 1, "off file"); files.clear(); ok(size("3") == 1440, "and without it"); break;
        case 9: d.clear(); android.hardware.camera2.params.StreamConfigurationMap.slow = 50000000; ok(size("3") == 1080 && said("too slow, 50000 us"), "too slow: old size"); ok(size(Arrays.asList(new pck(4096, 3072), new pck(1440, 1080)), S, BACK, nne.b, "4") == 1080 && said("nothing between"), "the camera has no such size: old size"); break;
        case 10: d.clear(); go("3", 40); X96View498.error(new Dev("3"), 4); ok(Integer.valueOf(1).equals(d.get("3h")) && size("3") == 1440, "one camera error later on: stays"); X96View498.error(new Dev("3"), 4); SystemClock.pass(900); ok(size("3") == 1080 && Integer.valueOf(1).equals(d.get("3h")) && mod.add.starts == 0, "two: old size until the app is closed"); break;
        case 11: d.clear(); size("3"); u = new Ses("3"); X96View498.open(u); show(40, 1440, 33); ok(!d.containsKey("3h") && !d.containsKey("try"), "phone set to a lower screen resolution (GCam takes 1440x1080 anyway): no verdict"); s = go("4", 10); X96View498.closed(u); ok(!said("10 pictures") && "4h".equals(d.get("try")), "old session closed after the new one has opened: nothing mixed up"); break;
        case 12: ok(X96Str498.go(1, 8192, 6144, 16384) == 7 && said("old z 16384"), "stripes: ER as before"); ok(X96Str498.go(1, 8160, 6144, -16384) == 7 && !said("X96_498"), "stripes: other lenses as before"); ok(X96Str498.go(1, 8192, 6144, -16384) == 7 && said("14 mm stripes as in 497") && said("old z -16384"), "stripes: library missing: old code"); break;
        }
    }
    public static void main(String[] a) throws Exception {
        System.getProperties().put("DISK", new HashMap<String, Object>()); System.getProperties().put("OUT", "");
        for (int i = 0; i <= 12; i++) { java.net.URL[] p = {new java.io.File(a[0]).toURI().toURL()}; Class<?> c = new java.net.URLClassLoader(p, null).loadClass("Test498"); java.lang.reflect.Method m = c.getDeclaredMethod("run", int.class); m.setAccessible(true); m.invoke(null, i); }
        System.out.print(System.getProperties().get("OUT")); boolean bad = System.getProperties().get("BAD") != null; System.out.println(bad ? "WRONG" : "ALL OK"); System.exit(bad ? 1 : 0);
    }
}

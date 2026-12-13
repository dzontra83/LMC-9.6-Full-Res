import android.os.Handler;
import android.view.*;
import java.util.*;
public class T {
    static final String NUM = "358";
    static jjx ui; static android.app.Activity act;
    static Object shot(boolean enhanced, Object listener, int own) {
        ktm m = new ktm(); m.l = new jjw(ui); m.a.b = listener;
        Object p = enhanced ? new ktk(m) : new ktn();
        if (enhanced) ((ktk) p).e(own);
        new set_progress().apply(p, p);
        if (enhanced) ((ktk) p).h();
        return p;
    }
    static Map<Object, Object> helper() { return (Map<Object, Object>) System.getProperties().get("X96P358"); }
    static void ok(boolean b, String s) { if (!b) throw new AssertionError(s + " " + ui.v.log); System.out.println("ok  " + s + "  " + ui.v.log); }
    static void fresh() {
        Handler.advance(60000); ui = new jjx(); act = new android.app.Activity();
        ui.v.ctx = new android.content.ContextWrapper(act);
        ViewGroup root = new ViewGroup(), mid = new ViewGroup(); root.kids.add(new View()); root.kids.add(mid); mid.kids.add(ui.v);
        WindowManagerGlobal.show(root);
    }
    public static void main(String[] x) {
        fresh(); ktk k = (ktk) shot(true, new kbl(new jjw(ui)), 20);
        helper().put("fire", 20);
        for (int i = 0; i < 6; i++) { Handler.advance(i == 0 ? 500 : 60); helper().put("step", i); }
        int six = ui.v.shown;
        for (int i = 0; i < 20; i++) { Handler.advance(50); k.a(null); if (i % 2 == 0) helper().put("step", i); }
        for (int i = 0; i < 9; i++) { Handler.advance(50); helper().put("step", i); }
        Handler.advance(200); ok(six == 15 && ui.v.log.contains("62000:100") && !ui.v.visible(), "Enhanced: starts at the first frame, never goes back, ends full");

        fresh(); k = (ktk) shot(true, new jjw(ui), 12); helper().put("fire", 12);
        for (int i = 0; i < 9; i++) { Handler.advance(60); helper().put("step", i); }
        for (int i = 0; i < 12; i++) k.a(null);
        k.b(); helper().put("step", 1); Handler.advance(200); ok(!ui.v.visible(), "Enhanced: GCam finishes first, late frames are harmless");

        fresh(); shot(false, null, 0); helper().put("fire", 12);
        for (int i = 0; i < 14; i++) { Handler.advance(i == 0 ? 120 : 66); helper().put("step", i); }
        Handler.advance(300); ok(!ui.v.visible() && ui.v.log.size() == 13 && ui.v.log.get(12).endsWith(":out") && ui.v.log.get(11).endsWith(":100"), "HDR+: 0, the frames (two came during the fade-in), 100, fade out; extra frames ignored");
        Handler.advance(20000); ok(ui.v.log.size() == 13, "HDR+: nothing after the end");

        fresh(); shot(false, null, 0); helper().put("fire", 12); Handler.advance(400); helper().put("step", 1);
        Handler.advance(4000); ok(ui.v.visible(), "HDR+: still there while 272 retries");
        Handler.advance(2000); ok(!ui.v.visible(), "HDR+: a dead burst does not leave the ring behind");

        fresh(); shot(false, null, 0); helper().put("fire", 12); Handler.advance(400); helper().put("step", 1);
        Handler.advance(10); shot(false, null, 0); helper().put("fire", 12); Handler.advance(300); helper().put("step", 1); Handler.advance(10);
        ok(ui.v.visible() || ui.v.log.get(ui.v.log.size() - 1).endsWith(":out"), "HDR+: quick next shot, no error");
        Handler.advance(6000); ok(!ui.v.visible(), "HDR+: and nothing left behind");

        fresh(); ui.v.c(0); shot(false, null, 0); helper().put("fire", 12); Handler.advance(400); helper().put("step", 1); Handler.advance(10);
        ok(ui.v.log.size() == 1, "GCam's own progress is never touched");
        fresh(); WindowManagerGlobal.show(null); shot(false, null, 0); helper().put("fire", 12); helper().put("step", 1); Handler.advance(6000); ok(ui.v.log.isEmpty(), "no viewfinder on screen");
        fresh(); acquire.off = true; shot(false, null, 0); helper().put("fire", 12); helper().put("step", 1); Handler.advance(6000); ok(ui.v.log.isEmpty() && act.recreated == 0, "off switches"); acquire.off = false;

        final long ts = 42;
        prv plane = new prv() { public java.nio.ByteBuffer getBuffer() { return null; } public int getRowStride() { return 8192; } };
        prw f = new prw() { public int b() { return 3072; } public int c() { return 4080; } public long d() { return ts; } public List g() { return Arrays.asList(plane); } };
        HashSet<Object> set = new HashSet<>(); System.getProperties().put("X96CFA187", set); X96Cfa187.last = null;
        helper().put("src", f); if (X96Cfa187.last != null) throw new AssertionError();
        set.add(ts); helper().put("src", f);
        if (!"7 4080x3072 8192 inv1".equals(X96Cfa187.last) || !set.isEmpty()) throw new AssertionError(X96Cfa187.last);
        X96Cfa187.last = null; mod.Fix.Pref.mode = 3; helper().put("std", null); if (X96Cfa187.last != null) throw new AssertionError();
        mod.Fix.Pref.mode = 0; helper().put("std", null); if (!"7 8192x6144 16384 inv1".equals(X96Cfa187.last)) throw new AssertionError(X96Cfa187.last);
        System.out.println("ok  stand-in: metered source undone once, ER / SR converted, GR left alone");

        // ---- recovery: cameras vanish and return on the app's own list
        crash(1100, 6500, true); ok(act.recreated == 1 && at > 7600 && at < 9300, "driver dies 1.1 s after the shutter, back 6.5 s later: reopened once, at " + at);
        Handler.advance(60000); ok(act.recreated == 1, "and only once");
        crash(430, 6500, false); ok(act.recreated == 1, "also when no stand-in was ever built (19:56)");
        fresh(); begin(); for (int i = 0; i < 12; i++) { Handler.advance(60); frame(); helper().put("step", i); } alive(20000); ok(act.recreated == 0, "normal shot: untouched");
        fresh(); begin(); Handler.advance(30000); ok(act.recreated == 0, "slow or stalled burst, no crash: untouched (340)");
        fresh(); begin(); Handler.advance(1100); up(false); Handler.advance(50000); up(true); Handler.advance(5000); ok(act.recreated == 0, "driver never back in 30 s: gives up");
        fresh(); begin(); Handler.advance(1100); up(false); Handler.advance(3000); act.gone = true; Handler.advance(3000); up(true); Handler.advance(9000); ok(act.recreated == 0, "app left meanwhile: nothing to do");
        fresh(); begin(); Handler.advance(1100); up(false); Handler.advance(6000); act.focus = false; up(true); Handler.advance(3000); int no = act.recreated; act.focus = true; Handler.advance(500); ok(no == 0 && act.recreated == 1, "a dialog in front: waits for it");
        fresh(); begin(); Handler.advance(1100); up(false); Handler.advance(6000); up(true); alive(5000); ok(act.recreated == 0, "camera already open again: untouched");
        fresh(); begin(); Handler.advance(1100); up(false); Handler.advance(2000); up(true); Handler.advance(500); up(false); Handler.advance(3000); up(true); Handler.advance(900); no = act.recreated; Handler.advance(800); ok(no == 0 && act.recreated == 1, "cameras flicker: counts from the last return");
        fresh(); begin(); Handler.advance(3000); begin(); Handler.advance(1100); up(false); Handler.advance(6000); up(true); Handler.advance(3000); ok(act.recreated == 1, "crash on a second shot: once");
        fresh(); begin(); Handler.advance(1100); up(false); Handler.advance(1000); begin(); Handler.advance(5000); up(true); Handler.advance(3000); ok(act.recreated == 1, "another shutter press while the driver is down: still once");
        fresh(); acquire.only = "x96_revive358_test.txt"; begin(); alive(5900); no = act.recreated; alive(2500); acquire.only = null; ok(no == 0 && act.recreated == 1, "test switch: reopens a running viewfinder after 6 s");
        fresh(); acquire.only = "x96_revive358_off.txt"; begin(); Handler.advance(1100); up(false); Handler.advance(6000); up(true); Handler.advance(3000); acquire.only = null; ok(act.recreated == 0, "recovery switched off");

        // ---- shutter wait: the previous shot's frames must be through
        final java.util.concurrent.ConcurrentLinkedQueue<Object> q = new java.util.concurrent.ConcurrentLinkedQueue<>(); System.getProperties().put("X96Q", q);
        fresh(); final View b1 = new View(); final Object[] re = new Object[1]; b1.hook = () -> re[0] = helper().put("click", b1);
        ok(helper().put("click", b1) == null, "shutter: no shot before, the press passes");
        begin(); ok(helper().put("click", b1) == Boolean.TRUE, "shutter: frames still being captured, press held");
        for (int i = 0; i < 12; i++) { q.add(i); helper().put("step", i); Handler.advance(40); }
        ok(helper().put("click", b1) == Boolean.TRUE && b1.clicks == 0, "shutter: frames waiting for GCam, a second press is swallowed");
        for (int i = 0; i < 12; i++) { q.poll(); Handler.advance(300); }
        Handler.advance(200); ok(b1.clicks == 1 && re[0] == null, "shutter: released once when the frames are through, and that press passes");
        Handler.advance(30000); ok(b1.clicks == 1 && helper().put("click", b1) == null, "shutter: only once; later presses pass");
        fresh(); q.clear(); View b2 = new View(); begin(); for (int i = 0; i < 12; i++) { q.add(i); helper().put("step", i); } for (int i = 0; i < 9; i++) q.poll();
        helper().put("click", b2); Handler.advance(2000); int held = b2.clicks; Handler.advance(1000); ok(held == 0 && b2.clicks == 1, "shutter: frames GCam never takes hold it 2.5 s only");
        fresh(); q.clear(); View b3 = new View(); begin(); helper().put("step", 1); helper().put("click", b3); Handler.advance(11000); held = b3.clicks; Handler.advance(1500); ok(held == 0 && b3.clicks == 1, "shutter: lost frames never hold it longer than 12 s");
        fresh(); q.clear(); View b4 = new View(); begin(); helper().put("click", b4); b4.attached = false; Handler.advance(13000); ok(b4.clicks == 0, "shutter: app left meanwhile, the held press is dropped");
        fresh(); q.clear(); View b5 = new View(); acquire.only = "x96_wait"+NUM+"_off.txt"; begin(); ok(helper().put("click", b5) == null, "shutter: wait switched off"); acquire.only = null;

        // ---- GCam's own stills first
        fresh(); android.hardware.camera2.CameraCaptureSession cs = new android.hardware.camera2.CameraCaptureSession(); List<Object> reqs = Arrays.asList(1, 2, 3, 4, 5, 6);
        System.getProperties().put("X96CB148", new android.hardware.camera2.CameraCaptureSession.CaptureCallback()); System.getProperties().put("X96H", new Handler(null));
        helper().put("ses", cs); ok(helper().put("burst", reqs) == null && cs.sent == 0, "order: switched off, classes5 sends the burst itself");
        acquire.only = "x96_gfirst" + NUM + "_on.txt"; ok(helper().put("burst", reqs) == Boolean.TRUE && cs.sent == 0, "order: HDR+ burst taken over, not sent yet");
        Handler.advance(59); int early = cs.sent; Handler.advance(2); ok(early == 0 && cs.sent == 1 && cs.last == reqs, "order: sent 60 ms later, the same requests");
        acquire.hdre = true; ok(helper().put("burst", reqs) == null, "order: HDR+e left alone"); acquire.hdre = false;
        System.getProperties().remove("X96H"); ok(helper().put("burst", reqs) == null, "order: something missing, classes5 sends it"); acquire.only = null;
    }
    static long at;
    static void up(boolean b) { android.hardware.camera2.CameraManager.up = b; }
    static void frame() { System.getProperties().put("X96VET", new Object()); }
    static void alive(long ms) { for (long i = 0; i < ms; i += 200) { frame(); Handler.advance(200); } }
    static void begin() { up(true); shot(false, null, 0); helper().put("fire", 12); }
    /** The viewfinder still delivers for 200 ms after the shutter, then nothing more. */
    static void crash(long after, long down, boolean standin) {
        fresh(); long t = android.os.SystemClock.t; begin(); frame(); Handler.advance(200); frame(); Handler.advance(after - 200); up(false);
        if (standin) { Handler.advance(3000); helper().put("std", null); Handler.advance(down - 3000); } else Handler.advance(down);
        up(true); at = 0;
        for (int i = 0; i < 40 && act.recreated == 0; i++) Handler.advance(100);
        at = android.os.SystemClock.t - t;
    }
}

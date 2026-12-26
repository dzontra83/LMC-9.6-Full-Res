import android.hardware.camera2.CameraCharacteristics;
import java.util.concurrent.ConcurrentHashMap;
import mod.Fix.base;
import mod.lens.LensValue;

/** X96_494. Which lens settings are read: always those of the lens in use.
 *  LMC has one switch for the whole app, base.sCam (0 rear, 1 front), and one lens suffix. Both follow the camera GCam has just looked at. At the start of the app GCam goes through ALL cameras twice, the front one last
 *  (data sheets: tbt.x; converters: ikh, with LMC's patcher in it). Whoever reads a lens setting in those milliseconds, on another thread, gets the front camera's, and without own front settings that means the 35 mm's.
 *  Here: what is set for a camera while its data sheet or converter is made is seen by that thread only; the start list changes nothing for cameras on the other side; the opened camera sets the switch right. */
public final class X96Side494 {
    static final String OFF = "x96_side494_off.txt";
    private static final class Own { final int side; final boolean list; String suffix; final Own outer; Own(int s, boolean l, Own o) { side = s; list = l; outer = o; } }
    private static final ThreadLocal<Own> own = new ThreadLocal<>(); private static final ThreadLocal<Object> listed = new ThreadLocal<>();
    private static final ConcurrentHashMap<String, Integer> sides = new ConcurrentHashMap<>(); private static volatile String opened; private static Boolean off;

    private static boolean off() { Boolean b = off; if (b == null) off = b = acquire.flag154(OFF); return b; }
    private static void say(String s) { try { acquire.lg("X96_494 " + s); } catch (Throwable t) { } }

    // ---- read by LensValue

    public static int side() { Own o = own.get(); return o != null ? o.side : base.sCam; }
    public static String back() { Own o = own.get(); return o != null && o.suffix != null ? o.suffix : LensValue.suffix_back; }

    // ---- set by whoever looks at a camera (pnt.l, update_data)

    public static void set(Object cam, int side) {
        if (cam instanceof pnt) { pnx i = ((pnt) cam).a; if (i != null && i.a != null) sides.put(i.a, side); }
        if (own.get() == null) base.sCam = side;
    }

    /** 448d: the suffix of the camera whose data sheet is made */
    public static void suffix(String s) {
        Own o = own.get(); if (o != null) { o.suffix = s; return; }
        java.util.Properties p = System.getProperties(); if (p.get("X96SB448D") == null) p.put("X96SB448D", LensValue.suffix_back == null ? "X96NULL448D" : LensValue.suffix_back); LensValue.suffix_back = s;     // as before 494
    }

    // ---- around the data sheet of a camera (tbt.x) and the settings of a converter (tbt)

    private static int facing(pnu c) { Object f = c.o(CameraCharacteristics.LENS_FACING); return f instanceof Integer && (Integer) f == 1 ? 0 : 1; }

    public static void begin(pnu c) { if (!off()) own.set(new Own(facing(c), true, own.get())); }
    public static void end() { Own o = own.get(); if (o == null) return; if (o.outer == null) own.remove(); else own.set(o.outer); }

    /** the next converter on this thread belongs to the list over all cameras, not to the camera in use */
    public static void list(Object c) { listed.set(c); }

    /** converter for camera c: shall LMC read the settings (update_data.UpdateData, with the patcher in it)? If so, done follows */
    public static boolean data(pnu c) {
        boolean l = listed.get() == c; listed.remove(); if (off()) return true;
        int s = facing(c); if (l && s != base.sCam) { say("start list: settings of the " + (s == 0 ? "rear" : "front") + " side left out, the other one is in use"); return false; }
        own.set(new Own(s, l, own.get())); return true;
    }
    public static void done() { Own o = own.get(); if (o == null) return; end(); if (!o.list && own.get() == null) base.sCam = o.side; }

    // ---- the camera in use

    public static void open(Object id) { if (off()) return; opened = id == null ? null : id.toString(); right("opens"); }
    /** LMC is about to read the camera keys for a request (c2a) */
    public static void again() { if (off() || own.get() != null) return; right("camera keys"); }

    private static void right(String when) {
        String i = opened; Integer s = i == null ? null : sides.get(i); if (s == null || s == base.sCam) return;
        base.sCam = s; say("camera " + i + ", " + when + ": switch stood on " + (s == 0 ? "front" : "rear") + ", put right");
    }
}

import android.app.ActivityThread;
import android.graphics.Rect;
import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraCharacteristics;
import android.hardware.camera2.CameraDevice;
import android.hardware.camera2.CameraManager;
import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.TotalCaptureResult;
import android.hardware.camera2.params.SessionConfiguration;
import android.os.Handler;
import android.util.Pair;
import java.util.Map;
import mod.Fix.Pref;
import mod.lens.IdentifyIds;

/**
 * X9U_016: what the OPPO Find X9 Ultra needs in the code of X96_499 (vivo X300 Ultra). Everything else is that code.
 *   camera 2 main 23 mm, 3 = 14 mm, 4 = 70 mm, 5 = 230 mm, 1 front. Our code knows the lenses by the vivo's numbers: 3 main, 4 = 14 mm, 5 = tele, 9 = the longest tele (its session counts as 5).
 *   50 MP: a sensor mode per lens on the burst (com.oplus.engineercamera.agingtest.mode.select + com.qti.sensorbps.mode_index), no vivo keys anywhere. SR takes the modes in which the camera puts the
 *   colours in order itself (RawR's list, Ed); the 70 mm has none, there SR is GR1.
 * From X9U_001 to 015, found with DB's logs: sizes, keys, session (012, 013, 015), exposure limits (002, 009, 010), shutter of the teles (004), OIS (007), noise of the 70 mm (013), frames with the lens on its way (005).
 */
public final class X96Phone {
    private X96Phone() {}

    private static final String OIS = "x9u_vfois007_off.txt", KEYS = "x9u_oplusis012_off.txt", TYPE = "x9u_ses32777_on.txt", NOISE = "x9u_3xnoise013_off.txt", STILL = "x9u_lensskip005_off.txt";
    static final long LONGEST = 200000000L; static final int TOP = 12800;              // of a 50 MP frame: ns, ISO
    private static volatile String cam = "", sheet = "";                                 // the camera that is open / whose data sheet GCam reads, its own number
    private static boolean ois, noise; private static Object gen; private static int gone; private static float first;

    /** the lens behind a camera, as a session (X96ID) */
    static String role(String id) { String r = lens(id); return "9".equals(r) ? "5" : r; }
    /** the same as an opened camera or a data sheet (X96CAM, X96SM) */
    static String lens(String id) { return id == null || id.length() != 1 ? id : "2".equals(id) ? "3" : "3".equals(id) ? "4" : "4".equals(id) ? "5" : "5".equals(id) ? "9" : id; }
    private static boolean rear(String id) { return id != null && id.length() == 1 && "2345".contains(id); }

    static Object put(Map p, Object key, Object id) {
        if ("X96CAM".equals(key)) { cam = String.valueOf(id); ois = noise = false; } else sheet = String.valueOf(id);
        return p.put(key, id instanceof String ? lens((String) id) : id);
    }

    /** LMC's settings for this camera: its lens button. null: it has none */
    static String suffix(String id) {
        int c; try { c = Integer.parseInt(id); } catch (NumberFormatException e) { return null; }
        return c == IdentifyIds.GetBackId_Main ? "" : c == IdentifyIds.GetBackId_2 ? "_2" : c == IdentifyIds.GetBackId_3 ? "_3" : c == IdentifyIds.GetBackId_4 ? "_4" : c == IdentifyIds.GetBackId_5 ? "_5" : null;
    }

    // ---- the 50 MP mode (menu)

    private static final CharSequence[] NAMES = {"ER (Ed remosaic, merge 1)", "SR (OPPO remosaic, merge 1; 3x: GR1)", "GR3 (quad RAW, merge 3)", "GR1 (quad RAW, Sabre merge 1)"};
    static CharSequence[] names() { return NAMES.clone(); }
    static int line(int mode) { return mode; }
    static int chosen(int line) { return line; }
    /** quick_save as it is used for the open lens: 0 ER, 1 SR, 2 GR3, 3 GR1 */
    static int mode(String key) { return of(cam, Pref.MenuValue(key)); }
    /** the same for the camera whose data sheet GCam reads (at the start of the app all of them, one after the other) */
    static int sheet(String key) { return of(sheet, Pref.MenuValue(key)); }
    private static int of(String id, int m) { return m == 1 && "4".equals(id) ? 3 : m; }

    // ---- the 50 MP frames

    static int wide(String role) { return "3".equals(role) ? 8160 : 8192; }
    static int high(String role) { return "3".equals(role) ? 6128 : 6144; }

    static int sensor(String id, boolean sr) { return "2".equals(id) ? sr ? 5 : 13 : "3".equals(id) ? sr ? 0 : 5 : "4".equals(id) ? 8 : "5".equals(id) ? sr ? 0 : 25 : -1; }

    static void burst(CameraDevice d, CaptureRequest.Builder b) {
        String id = d.getId(); int m = sensor(id, mode("quick_save") == 1);
        if (m < 0) { acquire.lg("X9U_016 camera " + id + " has no 50 MP mode"); return; }
        b.set(new CaptureRequest.Key("com.oplus.engineercamera.agingtest.mode.select", int[].class), new int[] {m});
        b.set(new CaptureRequest.Key("com.qti.sensorbps.mode_index", Integer.class), Integer.valueOf(m));
        acquire.lg("X9U_016 50 MP burst: camera " + id + ", sensor mode " + m);
    }

    /** the whole burst at once (32 frames fit into the reader), until a frame got lost on this lens */
    static boolean whole() { Map m = System.getProperties(); return !acquire.flag154("x96_burst467_off.txt") && m.get("X96LOSS467_" + m.get("X96CAM")) == null; }

    // ---- the viewfinder

    /**
     * pmz.d: GCam is about to make its session. t = the kind it wants, 0 = normal, and that is what it gets (X9U_017). 015 and 016 made it 32777, OPPO's "Professional", as a try for a steadier 10x: DB saw a grey,
     * flat viewfinder on 3x and 10x in the evening with 016. Only with the file now.
     */
    public static int type(int t) { return t == 0 && rear(cam) && acquire.flag154(TYPE) ? 32777 : t; }

    /** pmz.d, right before it: OPPO's two keys among GCam's own session parameters (never on a request: 011 lost the camera) */
    public static void session(SessionConfiguration c, CameraDevice d) {
        try {
            String id = d.getId(); if (!rear(id) || acquire.flag154(KEYS)) return;
            CaptureRequest own = c.getSessionParameters(); CaptureRequest.Builder b = d.createCaptureRequest(CameraDevice.TEMPLATE_PREVIEW); int n = 0;
            if (own != null) for (Object k : own.getKeys()) { Object v = own.get((CaptureRequest.Key) k); if (v != null) { b.set((CaptureRequest.Key) k, v); n++; } }
            b.set(new CaptureRequest.Key("com.oplus.is.sdk.camera.package", Byte.class), Byte.valueOf((byte) 1)); b.set(new CaptureRequest.Key("com.oplus.is.from.extension", int[].class), new int[] {1});
            c.setSessionParameters(b.build()); acquire.lg("X9U_016 session of camera " + id + ", kind " + c.getSessionType() + ": " + n + " keys of GCam and OPPO's two");
        } catch (Throwable t) { acquire.lg("X9U_016 session as GCam wants it: " + t); }
    }

    /** X96V.pv, a request of the viewfinder (b): OIS on, GCam / LMC can leave it off */
    static void view(CaptureRequest.Builder b) {
        String c = cam; if (!"2".equals(c) && !"4".equals(c) && !"5".equals(c) || acquire.flag154(OIS)) return;
        b.set(CaptureRequest.LENS_OPTICAL_STABILIZATION_MODE, Integer.valueOf(1)); if (!ois) { ois = true; acquire.lg("X9U_016 viewfinder: OIS on, camera " + c); }
    }

    // ---- exposure: the camera takes ISO 12800 in 50 MP (the vivo 3200), a frame at most 200 ms

    static Object planIso(Object et, Object iso) {
        if (!(et instanceof Long) || !(iso instanceof Integer) || (Long) et <= LONGEST) return iso;
        long i = (Long) et * (long) (Integer) iso / LONGEST; acquire.lg("X9U_016 HDR+E plans " + et + " ns ISO " + iso + ": 200 ms, ISO " + Math.min(i, TOP)); return Integer.valueOf((int) Math.min(i, TOP));
    }
    static Object planEt(Object et) { return et instanceof Long && (Long) et > LONGEST ? Long.valueOf(LONGEST) : et; }
    /** longest shutter of the teles in a normal photo: 70 mm 1/50 s, 230 mm 1/125 s */
    static long longest() { return "5".equals(cam) ? 8000000L : 20000000L; }
    static long longest(long t) { return "5".equals(cam) ? Math.min(t, 8000000L) : acquire.uw469(t); }

    // ---- noise: OPPO's values for the 70 mm are far too low (013: S x 8, O x 40)

    static Object noise(Object o) {
        if (!"4".equals(cam) || !(o instanceof Pair[]) || acquire.flag154(NOISE)) return o;
        Pair[] p = (Pair[]) o, r = new Pair[p.length];
        for (int i = 0; i < p.length; i++) r[i] = p[i] == null ? null : new Pair(Double.valueOf(((Double) p[i].first).doubleValue() * 8), Double.valueOf(((Double) p[i].second).doubleValue() * 40));
        if (!noise) { noise = true; acquire.lg("X9U_016 70 mm: noise S x 8, O x 40"); } return r;
    }

    // ---- a frame that was taken with the lens on its way (autofocus in the dark) stays out, another one is asked for, at most 8 times

    static boolean moving(png p) {
        try {
            Map m = System.getProperties(); Object g = m.get("X96GEN150"), c = m.get("X96CB148"); if (g == null || !(c instanceof X96C)) return false;
            if (g != gen) { gen = g; gone = 0; first = -1; }
            Object o = ((X96C) c).full153.get(Long.valueOf(p.d())); if (!(o instanceof TotalCaptureResult) || gone >= 8) return false;
            CaptureResult r = (CaptureResult) o; Object e = r.get(CaptureResult.SENSOR_EXPOSURE_TIME), i = r.get(CaptureResult.SENSOR_SENSITIVITY), s = r.get(CaptureResult.LENS_STATE), f = r.get(CaptureResult.LENS_FOCUS_DISTANCE);
            CaptureRequest q = (CaptureRequest) m.get("X96REQ"); if (q == null || e == null || i == null || !like(q.get(CaptureRequest.SENSOR_EXPOSURE_TIME), e) || !like(q.get(CaptureRequest.SENSOR_SENSITIVITY), i)) return false;       // dark frames are few and stay
            boolean way = s instanceof Integer && (Integer) s != 0;
            if (!way && f instanceof Float) { if (first < 0) first = (Float) f; else way = Math.abs((Float) f - first) > .05f; }
            if (!way || m.get("X96S") == null || acquire.flag154(STILL)) return false;
            ((CameraCaptureSession) m.get("X96S")).capture(q, (X96C) c, (Handler) m.get("X96H")); gone++; p.close();
            acquire.lg("X9U_016 lens on its way: this 50 MP frame stays out, another one is asked for (" + gone + ")"); return true;
        } catch (Throwable t) { acquire.lg("X9U_016 lens: " + t); return false; }
    }
    private static boolean like(Object a, Object b) { if (!(a instanceof Number) || !(b instanceof Number)) return false; double x = ((Number) a).doubleValue(), y = ((Number) b).doubleValue(); return Math.abs(x - y) <= .1 * x; }

    // ---- the front camera

    private static int front = -1;
    /** the X300 Ultra's gives 4096 x 3072 for an active area of 4080 x 3064 and gets a cut (135): only where it is the same */
    static boolean front() {
        if (front < 0) try {
            Rect r = (Rect) ((CameraManager) ActivityThread.currentApplication().getSystemService("camera")).getCameraCharacteristics("1").get(CameraCharacteristics.SENSOR_INFO_ACTIVE_ARRAY_SIZE); front = r.width() == 4080 && r.height() == 3064 ? 1 : 0;
        } catch (Throwable t) { front = 0; }
        return front == 1;
    }
}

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
import java.util.Map;
import mod.Fix.Pref;
import mod.lens.IdentifyIds;

/**
 * X200U_V3_0: what the vivo X200 Ultra needs in the code of X96_499 (vivo X300 Ultra). Everything else is that code.
 *   camera 3 main 35 mm, 4 = 14 mm, 5 = 85 mm, 1 front: the same numbers as on the X300 Ultra, no fourth lens.
 *   50 MP: a camera session of its own (X96Twin), sensor mode vivo.control.forceSensorMode as one number: main 4 and 85 mm 1 (quad), 14 mm 0. The 14 mm frames are put in order (Bayer) by the
 *   camera itself: there GR1, ER and SR are the same, merge 1 on finished frames, GR3 is merge 3 on them. SR on the main: mode 0 of the same sensor; the 85 mm has none, there SR is GR1.
 * Sizes, modes and the session from the probes and V2.1 to V2.4 (docs/X200U_HANDOFF.md, Ed's RawR).
 */
public final class X96Phone {
    private X96Phone() {}

    static final String QUAD = "x2_uwquad_on.txt";                                      // try: the 14 mm as quad (mode 4), as on the X300 Ultra
    private static volatile String cam = "", sheet = "";                                 // the camera that is open / whose data sheet GCam reads

    static String role(String id) { return id; }
    private static boolean rear(String id) { return id != null && id.length() == 1 && "345".contains(id); }
    static Object put(Map p, Object key, Object id) { if ("X96CAM".equals(key)) cam = String.valueOf(id); else sheet = String.valueOf(id); return p.put(key, id); }

    /** LMC's settings for this camera: its lens button. null: it has none */
    static String suffix(String id) {
        int c; try { c = Integer.parseInt(id); } catch (NumberFormatException e) { return null; }
        return c == IdentifyIds.GetBackId_Main ? "" : c == IdentifyIds.GetBackId_2 ? "_2" : c == IdentifyIds.GetBackId_3 ? "_3" : c == IdentifyIds.GetBackId_4 ? "_4" : c == IdentifyIds.GetBackId_5 ? "_5" : null;
    }

    // ---- the 50 MP mode (menu)

    private static final CharSequence[] NAMES = {"ER (Ed remosaic, merge 1)", "SR (vivo remosaic, merge 1; 85 mm: GR1)", "GR3 (quad RAW, merge 3)", "GR1 (quad RAW, Sabre merge 1)"};
    static CharSequence[] names() { return NAMES.clone(); }
    static int line(int mode) { return mode; }
    static int chosen(int line) { return line; }

    /** frames that come in the usual order */
    private static boolean bayer(String id) { return "4".equals(id) && !acquire.flag154(QUAD); }
    /** quick_save as it is used for the open lens: 0 ER, 1 SR (frames in order), 2 GR3, 3 GR1 */
    static int mode(String key) { return of(cam, Pref.MenuValue(key)); }
    /** the same for the camera whose data sheet GCam reads (at the start of the app all of them, one after the other) */
    static int sheet(String key) { return of(sheet, Pref.MenuValue(key)); }
    private static int of(String id, int m) { return bayer(id) ? 1 : m == 1 && "5".equals(id) ? 3 : m; }
    /** acquire.m3, merge 3 for this photo? 1 yes, 0 no, -1: as the mode says */
    static int three() { if (!bayer(cam)) return -1; int m = Pref.MenuValue("quick_save"); return m == 2 ? 1 : m == 3 ? 0 : -1; }

    // ---- the 50 MP frames

    static int wide(String role) { return "5".equals(role) ? 8160 : 8192; }
    static int high(String role) { return 6144; }

    static int mode50(String id, boolean sr) { return "3".equals(id) ? sr ? 0 : 4 : "4".equals(id) ? bayer(id) ? 0 : 4 : "5".equals(id) ? 1 : -1; }

    /** forceSensorMode, for the session and for every request */
    static int sensor(CameraDevice d, CaptureRequest.Builder b) {
        int m = mode50(d.getId(), mode("quick_save") == 1); if (m < 0) throw new IllegalStateException("camera " + d.getId() + " has no 50 MP mode");
        b.set(new CaptureRequest.Key("vivo.control.forceSensorMode", Integer.class), Integer.valueOf(m)); return m;
    }

    /** acquire.fire150, the still request of the burst; shutter and ISO are on it. The session is a new one: it knows nothing of the focus */
    static void burst(CameraDevice d, CaptureRequest.Builder b) {
        int m = sensor(d, b); time(b, b.get(CaptureRequest.SENSOR_EXPOSURE_TIME)); b.set(CaptureRequest.LENS_OPTICAL_STABILIZATION_MODE, Integer.valueOf(1));
        Object f = System.getProperties().get("X96FD"); if (f instanceof Float) { b.set(CaptureRequest.CONTROL_AF_MODE, Integer.valueOf(0)); b.set(CaptureRequest.LENS_FOCUS_DISTANCE, f); }
        acquire.lg("X200U_V3_0 50 MP burst: camera " + d.getId() + ", sensor mode " + m + ", focus as in the viewfinder: " + f);
    }

    /** the camera makes a frame every 33.3 ms, or as long as the shutter is open (V2.4) */
    static void time(CaptureRequest.Builder b, Object et) {
        long t = et instanceof Long ? (Long) et : 0; Object m = System.getProperties().get("X96MANUALNS"); if (m instanceof Long) t = Math.max(t, (Long) m + 10000000L);
        b.set(CaptureRequest.SENSOR_FRAME_DURATION, Long.valueOf(Math.max(t, 33333333L)));
    }

    /** all frames at once: the photo has the camera for itself */
    static boolean whole() { return true; }

    /** X96Meta153: white balance and lens shading of a 50 MP frame. Its session is new, the camera has measured nothing yet: those of the viewfinder count */
    static boolean steady(Object key) { return CaptureResult.COLOR_CORRECTION_GAINS.equals(key) || CaptureResult.STATISTICS_LENS_SHADING_CORRECTION_MAP.equals(key); }

    // ---- GCam's viewfinder session (pmz.d), right before it is made

    public static int type(int t) { return t; }
    public static void session(SessionConfiguration c, CameraDevice d) { try { X96Twin.plan(rear(d.getId()) && acquire.on() ? c : null, d); } catch (Throwable t) { acquire.lg("X200U_V3_0 session: " + t); } }

    // ---- a frame that was taken with the lens still on its way (the session is new) stays out, another one is asked for, at most 8 times

    private static Object gen; private static int gone;

    static boolean moving(png p) {
        try {
            Map m = System.getProperties(); Object g = m.get("X96GEN150"), c = m.get("X96CB148"); if (g == null || !(c instanceof X96C)) return false;
            if (g != gen) { gen = g; gone = 0; }
            Object o = ((X96C) c).full153.get(Long.valueOf(p.d())); if (!(o instanceof TotalCaptureResult) || gone >= 8) return false;
            CaptureResult r = (CaptureResult) o; Object s = r.get(CaptureResult.LENS_STATE); if (!(s instanceof Integer) || (Integer) s == 0) return false;
            CaptureRequest q = (CaptureRequest) m.get("X96REQ"); Object e = r.get(CaptureResult.SENSOR_EXPOSURE_TIME), i = r.get(CaptureResult.SENSOR_SENSITIVITY);
            if (q == null || !X96Twin.busy() || !like(q.get(CaptureRequest.SENSOR_EXPOSURE_TIME), e) || !like(q.get(CaptureRequest.SENSOR_SENSITIVITY), i)) return false;             // dark frames are few and stay
            ((CameraCaptureSession) m.get("X96S")).capture(q, (X96C) c, (Handler) m.get("X96H")); gone++; p.close();
            acquire.lg("X200U_V3_0 lens on its way: this 50 MP frame stays out, another one is asked for (" + gone + ")"); return true;
        } catch (Throwable t) { acquire.lg("X200U_V3_0 lens: " + t); return false; }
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

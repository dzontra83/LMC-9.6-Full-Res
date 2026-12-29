import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.params.Face;
import android.hardware.camera2.params.MeteringRectangle;
import java.util.List;
import java.util.Locale;

/**
 * X96_500: after a tap the photo is not darker than the viewfinder showed it.
 * A tap makes the viewfinder as bright as the tapped thing needs it. GCam gives the tapped place some weight too, but it plans the photo for the faces it sees first, and a film poster on a television has faces: on a
 * user's photo of 27 Dec (tapped a tin on the table) the viewfinder stood at 532 ms (time x gain), GCam wanted 160 for the room, because of two bright faces on the screen. The same room without faces on the screen: 525 and
 * 624. In 15 of 18 tapped photos GCam's own wish was over the viewfinder's light anyway (the others: this one 0.30, 14 mm with a face 0.57, 85 mm 0.75); so this changes nothing where it worked.
 * Without a tap, but with faces in the picture: not under 0.85 of the viewfinder. A real face darkens a photo less than that (30 photos).
 * How: the brightness GCam finds for the room on its reference frame ("ideal long TET") is not taken for less, through the native part of 484 / 485 (X96Cfa187.d, native/ae485.c). EV offsets, EV slider, contrast limits and
 * everything after that stay GCam's and ours. 50 MP, photo mode, no daylight (viewfinder over 1.5 ms x ISO 1000), automatic exposure. Off: x96_tap500_off.txt
 *
 * X96_515: the same limit outdoors at dusk (X96Corner502.late), then 0.9 of what GCam planned for the ground on the viewfinder, but not more than 10 times the white of the photo.
 */
public final class X96Tap500 {
    private X96Tap500() {}

    private static final String OFF = "x96_tap500_off.txt";
    private static final double MOST = 10;                  // X96_515
    private static final long LIT = 1500000000L;          // viewfinder ns x ISO, as in X96Dark483: over it no daylight
    static volatile boolean tapped;                         // on the viewfinder frame GCam plans the photo on: a metering area of GCam's (tap, long press)
    static volatile int faces;                              // and that many faces
    private static volatile double unit;                    // ns x ISO that GCam calls 1 ms: 1e6 x the ISO it takes for gain 1 (50, on the 14 mm 72)
    private static Thread begun;                            // a photo was begun there, its exposure is planned next
    static volatile float floor;                            // this photo: the room's brightness is not taken for less (ms at gain 1); 0: no such limit
    private static volatile boolean waits; private static int taken;       // the log does not know yet what GCam found; how often it had looked by then

    /** acquire.apply("ISO", data of a viewfinder frame): the shutter was pressed, GCam plans on this frame. A tap has the weight 122; 1000 is our own area in the middle, on the 14 and 200 mm in the dark (X96V). A lock says
     *  nothing: GCam locks the exposure before every HDR+ Enhanced photo, X96V in the dark; after a long press the area is still there */
    static void look(Object o) {
        boolean t = false; int n = 0;
        try {
            if (o instanceof pro) {
                Object a = ((pro) o).a(CaptureResult.CONTROL_AE_REGIONS), f = ((pro) o).a(CaptureResult.STATISTICS_FACES);
                if (a instanceof MeteringRectangle[]) for (MeteringRectangle m : (MeteringRectangle[]) a) t |= m != null && m.getMeteringWeight() > 0 && m.getMeteringWeight() < 1000 && m.getWidth() > 0;
                if (f instanceof Face[]) n = ((Face[]) f).length;
            }
        } catch (Throwable x) { acquire.lg("X96_500 tap not read: " + x); }
        tapped = t; faces = n;
    }

    /** acquire.apply(data of a frame, its gains), right before GCam gets them. raw: the 50 MP frame that takes the place of this one; null: a frame of the viewfinder */
    static void gain(Object o, Object g, Object raw) {
        try {
            if (raw != null || !(o instanceof pro) || !(g instanceof float[]) || ((float[]) g).length < 2) return;
            Object s = ((pro) o).a(CaptureResult.SENSOR_SENSITIVITY); double k = ((float[]) g)[0] * (double) ((float[]) g)[1];
            if (s instanceof Integer && k >= 1) { double u = 1e6 * (Integer) s / k; if (u > 1e7 && u < 4e8) unit = u; }
            if (waits && X96Cfa187.d(0x485, 4, 0) != taken) { waits = false; float own = Float.intBitsToFloat(X96Cfa187.d(0x485, 3, 0)), f = floor; if (f > 0) acquire.lg(String.format(Locale.US, own < f ? "X96_500 GCam wanted the room at %.1f, it got %.1f" : "X96_500 GCam wanted the room at %.1f, more than %.1f: as it wants", own, f)); }
        } catch (Throwable x) { acquire.lg("X96_500 gain: " + x); }
    }

    /** acquire.apply(ShotParams): GCam prepares a photo. The limit of the one before is gone */
    static void shot() {
        begun = null; try { if (floor > 0) { floor = 0; waits = false; set(0, 0, 0, 0); } if (acquire.on() && mode() && !acquire.flag154(OFF)) begun = Thread.currentThread(); } catch (Throwable x) { acquire.lg("X96_500 photo as before: " + x); }
    }
    private static boolean mode() { int m = mod.what_now.GetMode; return m == 0 || m == 1 || m == 7; }       // photo, opened by another app (as in X96Dark483)

    /** acquire.apply(AeShotParams, EV slider): GCam plans the exposure of the photo begun just now (or of the viewfinder: then nothing was begun) */
    static void plan(Object slider) {
        if (begun != Thread.currentThread()) return; begun = null;
        try {
            long l = acquire.vt468(); float k = tapped ? 1 : faces > 0 ? .85f : 0; if (k == 0 || l <= LIT || unit == 0 || System.getProperties().get("X96MANUALNS") != null || !X96Dark483.hook()) return;
            double t = l / unit * k; if (slider instanceof Float) t /= Math.pow(2, (Float) slider);              // the slider moved the viewfinder already, and GCam adds it at the end
            taken = X96Cfa187.d(0x485, 4, 0); floor = (float) t; waits = true;                                   // the native part gets it with the burst (frames)
            acquire.lg(String.format(Locale.US, "X96_500 %s, %d faces: the room not under %.1f ms (viewfinder %.1f; off: %s)", tapped ? "tapped" : "not tapped", faces, t, l / unit, OFF));
        } catch (Throwable x) { acquire.lg("X96_500 photo as before: " + x); }
    }

    /** X96Dark483.mix: the burst of this photo goes to the camera. GCam looks at its reference frame a second later, or when the photos before are done. The limit is for frames with the light of these, not for a photo in other light that is still in work */
    static void frames(List l) {
        double most = 0;
        try {
            float late = X96Corner502.late; int q = late > 0 && X96Dark483.hook() ? 8 + 4 * (X96Cfa187.d(0x485, 5, 0) - 1 & 3) : 0;                                          // GCam's newest plan, as in X96Dark483.fits: white, the ground before EV
            if (q > 0) {
                double white = state(q + 1), want = state(q + 2) * .9 * late, top = 0; for (Object o : l) { Long e = ((CaptureRequest) o).get(CaptureRequest.SENSOR_EXPOSURE_TIME); Integer s = ((CaptureRequest) o).get(CaptureRequest.SENSOR_SENSITIVITY); if (e != null && s != null) top = Math.max(top, (double) e * s); }
                double u = top / 1e6 / white; if (want > floor && u > 45 && u < 110) {                                                                                       // the frames have the light of that plan: it is this photo's
                    if (unit == 0) unit = u * 1e6; taken = X96Cfa187.d(0x485, 4, 0); floor = (float) want; waits = true; most = MOST;
                    acquire.lg(String.format(Locale.US, "X96_515 dusk: the ground not under %.1f ms, as planned on the viewfinder, but at most %.0f x the white", want, most));
                }
            }
        } catch (Throwable x) { acquire.lg("X96_515 frames: " + x); }
        if (floor <= 0) return;
        try {
            double lo = 1e18, hi = 0; for (Object o : l) { Long e = ((CaptureRequest) o).get(CaptureRequest.SENSOR_EXPOSURE_TIME); Integer s = ((CaptureRequest) o).get(CaptureRequest.SENSOR_SENSITIVITY); if (e == null || s == null) continue; double t = (double) e * s; lo = Math.min(lo, t); hi = Math.max(hi, t); }
            set(floor, hi > 0 ? lo / unit * .75 : 0, hi > 0 ? hi / unit * 1.02 : 1e9, most);
        } catch (Throwable x) { acquire.lg("X96_500 frames: " + x); }
    }

    /** want, for reference frames with a light of lo to hi (ms at gain 1) */
    private static void set(double want, double lo, double hi, double most) { synchronized (X96Dark483.class) { put(1, 0); put(2, want); put(28, most); put(0, lo); put(1, hi); } }
    private static float state(int i) { return Float.intBitsToFloat(X96Cfa187.d(0x485, i, 0)); }
    private static void put(int i, double v) { X96Cfa187.d(0x486, i, Float.floatToRawIntBits((float) v)); }
}

import com.google.googlex.gcam.GcamModuleJNI;
import com.google.googlex.gcam.ShotParams;
import java.nio.Buffer;
import java.nio.ByteOrder;
import java.nio.ShortBuffer;
import java.util.Map;

/**
 * X96_490: blown lamps keep their texture in DCG too. GCam takes a dark frame (1/6 of the light) for most DCG photos in the evening anyway, but the merge that DCG uses (1, Sabre) can't put it into the
 * lamps; merge 3 can, that is how GR3 does it. So when lamps are blown in the viewfinder, whose frames are the photo here, this one photo gets merge 3 with the dark frame. The reference frame stays a
 * regular one: the room is as bright as before.
 * Only normal photos (not HDR+ Enhanced) in the photo mode, 1x, automatic exposure, dim light as in X96Dark483, at least 500 of a million places blown. Off: x96_dcglamp490_off.txt
 */
public final class X96Lamp490 {
    private static final long LIT = 1500000000L;       // as X96Dark483: viewfinder ns x ISO of a room in the evening
    private static volatile long at; private static volatile int blown;                                // the newest viewfinder frame that was looked at: when, and what share of it is blown (millionths)

    private X96Lamp490() {}

    private static long now() { return android.os.SystemClock.elapsedRealtime(); }

    /** the lens (3, 4, 5, 9) when DCG runs on it in dim light, else null. The driver reports the ISO of DCG eight times too high, not on the 200 mm */
    private static String lens(Map m) {
        Object i = m.get("X96ID"); if (acquire.on() || i == null || !i.equals(m.get("X96DCG339")) || !"3".equals(i) && !"4".equals(i) && !"5".equals(i) && !"9".equals(i)) return null;
        String s = "9".equals(i) || "9".equals(m.get("X96CAM")) ? "9" : (String) i; return acquire.vt468() / ("9".equals(s) ? 1 : 8) > LIT ? s : null;
    }

    /** acquire.apply("raw"): GCam measures the light on a viewfinder frame, about five times a second */
    static void look(Object o) {
        try {
            if (!(o instanceof prw) || acquire.on()) return; String c = lens(System.getProperties()); if (c == null) return;
            prw p = (prw) o; int w = p.c(), h = p.b(), n = 0, k = 0, white = "3".equals(c) || "4".equals(c) ? 8500 : 16000; if (p.a() != 32 || w < 1000 || w > 4200 || acquire.flag154("x96_dcglamp490_off.txt")) return;
            prv l = (prv) p.g().get(0); ShortBuffer s = l.getBuffer().duplicate().order(ByteOrder.nativeOrder()).asShortBuffer(); int st = l.getRowStride() / 2; short[] r = new short[w];
            for (int y = 16; y < h && y * st + w <= s.capacity(); y += 16) {
                ((Buffer) s).position(y * st); s.get(r);
                for (int x = 0; x + 3 < w; x += 4, n++) if (Math.max(Math.min(r[x] & 0xffff, r[x + 2] & 0xffff), Math.min(r[x + 1] & 0xffff, r[x + 3] & 0xffff)) >= white) k++;       // two neighbours of one colour: a single hot photosite does not count
            }
            if (n > 0) { blown = (int) (1000000L * k / n); at = now(); }
        } catch (Throwable t) { acquire.lg("X96_490 DCG viewfinder not read: " + t); }
    }

    /** acquire.apply(ShotParams), after everything else that sets the merge: GCam prepares a photo */
    static void shot(Object o) {
        try {
            Map m = System.getProperties(); int mode = mod.what_now.GetMode; if (!(o instanceof ShotParams) || mode != 0 && mode != 1 && mode != 7 || lens(m) == null || acquire.he() || m.get("X96MANUALNS") != null || acquire.flag154("x96_dcglamp490_off.txt")) return;
            Object crop = m.get("X96CW"); long old = now() - at; if (crop instanceof Integer && ((Integer) crop).intValue() < 3900) return;
            if (old > 3000 || blown < 500) { acquire.lg("X96_490 DCG, merge as set: " + (old > 3000 ? "viewfinder not looked at" : blown + " of a million places blown in the viewfinder")); return; }
            ShotParams p = (ShotParams) o; GcamModuleJNI.ShotParams_merge_method_override_set(p.a, p, 3); GcamModuleJNI.ShotParams_bento_enabled_set(p.a, p, true); GcamModuleJNI.ShotParams_bento_force_apply_set(p.a, p, true);
            acquire.lg("X96_490 DCG, lamps blown in the viewfinder (" + blown + " of a million places): this photo gets merge 3 with GCam's dark frame");
        } catch (Throwable t) { acquire.lg("X96_490 DCG, merge as set: " + t); }
    }
}

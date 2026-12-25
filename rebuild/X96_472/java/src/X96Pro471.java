import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.TotalCaptureResult;
import java.util.List;
import java.util.Map;

/**
 * X96_471: what GCam reads about a still that got a 50 MP frame: exposure, time, white balance, lens shading, black level and noise of that
 * very frame (as X96Meta153 does in the normal mode), focus, faces and 3A from the newest viewfinder frame, as with GCam's own stills.
 * X96_472: what the camera only repeats from the request comes from GCam's request. Its HDR+ library knows a still by "3A on, exposure mode off";
 * the viewfinder's "exposure mode on" made it throw the whole photo away.
 * Not a X96Meta153: the brightness rules of HDR+ Enhanced (379, 469) tell the modes apart by that.
 */
public final class X96Pro471 implements pro {
    private static final CaptureResult.Key[] SAID = {CaptureResult.CONTROL_MODE, CaptureResult.CONTROL_AE_MODE, CaptureResult.CONTROL_AE_LOCK, CaptureResult.CONTROL_AE_EXPOSURE_COMPENSATION,
            CaptureResult.CONTROL_AE_PRECAPTURE_TRIGGER, CaptureResult.CONTROL_AWB_MODE, CaptureResult.CONTROL_AWB_LOCK, CaptureResult.CONTROL_AF_MODE, CaptureResult.CONTROL_AF_TRIGGER};
    private static final CaptureRequest.Key[] ASKED = {CaptureRequest.CONTROL_MODE, CaptureRequest.CONTROL_AE_MODE, CaptureRequest.CONTROL_AE_LOCK, CaptureRequest.CONTROL_AE_EXPOSURE_COMPENSATION,
            CaptureRequest.CONTROL_AE_PRECAPTURE_TRIGGER, CaptureRequest.CONTROL_AWB_MODE, CaptureRequest.CONTROL_AWB_LOCK, CaptureRequest.CONTROL_AF_MODE, CaptureRequest.CONTROL_AF_TRIGGER};
    private final pro o, m; private final TotalCaptureResult r; private final CaptureRequest c; private final prj q; private final long n;
    X96Pro471(pro o, TotalCaptureResult r, CaptureRequest c, prj q, long n) { this.o = o; this.r = r; this.c = c; this.q = q; this.n = n; m = new X96Meta153(o, r); }

    @Override public Object a(CaptureResult.Key k) {
        for (int i = 0; i < SAID.length; i++) if (SAID[i].equals(k)) {
            Object x = c.get(ASKED[i]); if (x != null) return x;
            break;
        }
        if (CaptureResult.SENSOR_DYNAMIC_BLACK_LEVEL.equals(k) || CaptureResult.SENSOR_NOISE_PROFILE.equals(k)) {
            Object x = r.get(k); return x != null ? x : o.a(k);                     // (his logs: within 0.06 of GCam's own stills; the viewfinder is up to 0.34 off)
        }
        return m.a(k);
    }
    @Override public String b() { return o.b(); }
    @Override public int d() { return r.getSequenceId(); }
    @Override public Object dy(Class c) { return r; }
    @Override public long e() { return n; }
    @Override public prj f() { return q; }
    @Override public List g() { return o.g(); }
    @Override public Map h() { return o.h(); }
    @Override public Map i() { return m.i(); }
    @Override public pic j() { return new pic(r); }
}

import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.TotalCaptureResult;
import java.util.List;
import java.util.Map;

/**
 * X96_471: what GCam reads about a still that got a 50 MP frame: exposure, time, white balance, lens shading, black level and noise of that
 * very frame (as X96Meta153 does in the normal mode), focus, faces and 3A from the newest viewfinder frame, as with GCam's own stills.
 * Not a X96Meta153: the brightness rules of HDR+ Enhanced (379, 469) tell the modes apart by that.
 */
public final class X96Pro471 implements pro {
    private final pro o, m; private final TotalCaptureResult r; private final prj q; private final long n;
    X96Pro471(pro o, TotalCaptureResult r, prj q, long n) { this.o = o; this.r = r; this.q = q; this.n = n; m = new X96Meta153(o, r); }

    @Override public Object a(CaptureResult.Key k) {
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

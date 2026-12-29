import android.graphics.Rect;
import android.hardware.HardwareBuffer;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;
import java.util.Map;

/**
 * X9U_016: GCam's own small frames in RAW10. With RAW on Auto (DB's settings) GCam takes RAW10 on a Snapdragon; three steps of X96_499 only knew RAW16 and passed over such frames:
 *   187  the frame a photo is planned on is put in quad order (GR1, GR3), else GCam sees the scene 2.9 times too bright and plans 1.5 EV too little light
 *   483  blown lamps in the viewfinder: ask for the dark frames of GR1
 *   490  movement in the viewfinder: shutter time
 * Here 187 is done in place on the RAW10 frame, the other two get the frame as RAW16, which is only made when they really read it. native/raw10.c
 */
public final class X96Raw10 implements prw, prv {
    private static int there; private static long last; private static ByteBuffer room;
    private final prw f; private boolean open;
    private X96Raw10(prw f) { this.f = f; }

    /** acquire.apply "raw", a frame of the viewfinder: 483 and 490 look at it */
    static void look(Object o) {
        if (!(o instanceof prw) || ((prw) o).a() != 37 || !lib()) { X96Dark483.look(o); X96Move490.look(o); return; }
        prw f = (prw) o; long t = f.d();
        synchronized (X96Raw10.class) { if (t >= last && t - last < 55000000L || plane(f) == null) return; last = t; X96Raw10 r = new X96Raw10(f); X96Dark483.look(r); X96Move490.look(r); }          // 490 wants 60 ms between two frames
    }

    /** acquire.meter187: the frame GCam plans the photo on, not RAW16. Once per frame: two photos can share one */
    static void quad(prw f) {
        int w = f.c(), h = f.b(); prv p = f.a() == 37 && w <= 4096 && lib() ? plane(f) : null;
        if (p == null) { acquire.lg("X96_187 GR_METER skipped: format " + f.a() + ", " + w + "x" + h); return; }
        Map m = System.getProperties(); HashSet s = (HashSet) m.get("X96CFA187"); if (s == null) m.put("X96CFA187", s = new HashSet()); if (s.size() >= 64) s.clear();
        if (!s.add(Long.valueOf(f.d()))) { acquire.lg("X96_187 GR_METER frame already in quad order (metered before)"); return; }
        long a = System.nanoTime(); int r = quad(p.getBuffer(), w, h, p.getRowStride());
        acquire.lg("X96_187 GR_METER RAW10 standard->quad ts=" + f.d() + " " + w + "x" + h + " rs=" + p.getRowStride() + " rc=" + r + " ns=" + (System.nanoTime() - a));
    }

    /** the only plane, if it is what we expect */
    private static prv plane(prw f) {
        List l = f.g(); if (l == null || l.size() != 1) return null; prv p = (prv) l.get(0); ByteBuffer b = p.getBuffer(); int w = f.c(), h = f.b(), rs = p.getRowStride();
        return b != null && b.isDirect() && !b.isReadOnly() && b.position() == 0 && w >= 1000 && w % 4 == 0 && h % 4 == 0 && rs >= w / 4 * 5 && b.capacity() >= (long) rs * (h - 1) + w / 4 * 5 ? p : null;
    }

    // ---- the frame f as RAW16
    @Override public int a() { return 32; }
    @Override public int b() { return f.b(); }
    @Override public int c() { return f.c(); }
    @Override public long d() { return f.d(); }
    @Override public Rect e() { return f.e(); }
    @Override public HardwareBuffer f() { return null; }
    @Override public List g() { return Collections.singletonList(this); }
    @Override public void h(prs s) { }
    @Override public boolean i() { return f.i(); }
    @Override public pic j() { return f.j(); }
    @Override public void close() { }
    @Override public int getPixelStride() { return 2; }
    @Override public int getRowStride() { return 2 * f.c(); }
    @Override public ByteBuffer getBuffer() {
        int w = f.c(), h = f.b(), n = 2 * w * h; if (room == null || room.capacity() != n) room = ByteBuffer.allocateDirect(n).order(ByteOrder.nativeOrder());
        if (!open) { prv p = (prv) f.g().get(0); int r = unpack(p.getBuffer(), room, w, h, p.getRowStride()); if (r != 1) throw new IllegalStateException("RAW10 " + w + "x" + h + ": " + r); open = true; }
        return room;
    }

    private static synchronized boolean lib() {
        if (there == 0) try { there = -1; System.loadLibrary("x96raw10"); there = 1; acquire.lg("X9U_016 GCam's small frames are RAW10: ours read them too"); } catch (Throwable t) { acquire.lg("X9U_016 RAW10: " + t); }
        return there > 0;
    }
    private static native int unpack(ByteBuffer from, ByteBuffer to, int w, int h, int row);
    private static native int quad(ByteBuffer b, int w, int h, int row);
}

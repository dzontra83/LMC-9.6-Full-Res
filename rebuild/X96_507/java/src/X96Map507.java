import android.os.SystemClock;
import com.google.googlex.gcam.GcamModuleJNI;
import com.google.googlex.gcam.ShotMetadata;
import java.nio.ByteBuffer;

/**
 * X96_507: the glow of a UHDR photo sits in the right place on the 14 mm. A UHDR photo has a second small picture, the map of how many times brighter each place may shine on an HDR screen. GCam makes it as the camera
 * sees the scene; the lens correction (X96_445, X96_497) is ours and comes after that, only for the photo: lamps at the sides lost their glow, 150 pixels next to them (50 MP), 400 in the corners, dark places got it.
 * Now the map takes the same way as the picture. It is part of ShotMetadata and written into the file later; its first part is an ordinary picture of GCam's, so GCam's own getters read it.
 * No map (UHDR is switched off): nothing happens. Off: x96_uhdr507_off.txt
 */
public final class X96Map507 {
    private X96Map507() {}
    static final String OFF = "x96_uhdr507_off.txt";
    private static final ThreadLocal<ShotMetadata> DATA = new ThreadLocal<>();

    /** q: first byte, w x h, steps to the next pixel, row and colour, colours; W x H: the photo. -> places moved, under 0 not known */
    private static native int warp(long q, int w, int h, int xs, int ys, int cs, int colours, int W, int H, ByteBuffer room);

    /** what belongs to the picture that acquire.apply("image") gets next in this thread; null: done */
    public static void meta(ShotMetadata m) { try { if (m == null) DATA.remove(); else DATA.set(m); } catch (Throwable t) { /* then without */ } }

    /** acquire.rg, right after the lens correction: rows corrected in the W x H picture */
    public static void go(int rows, int W, int H) {
        long v = 0, r = 0;
        try {
            ShotMetadata m = DATA.get(); if (rows <= 0 || m == null) return; DATA.remove(); long d = ShotMetadata.a(m), g = d == 0 ? 0 : GcamModuleJNI.ShotMetadata_hdr_gain_map_get(d, m); if (g == 0) return;
            v = GcamModuleJNI.InterleavedImageU8_write_view(g, null); r = GcamModuleJNI.InterleavedWriteViewU8_read_view(v, null); long q = GcamModuleJNI.InterleavedReadViewU8_data(r, null);
            int w = GcamModuleJNI.InterleavedReadViewU8_width(r, null), h = GcamModuleJNI.InterleavedReadViewU8_height(r, null), c = GcamModuleJNI.InterleavedReadViewU8_channels(r, null); if (q == 0 || w <= 0 || h <= 0 || c <= 0) return;      // no UHDR
            if (acquire.flag154(OFF) || !X96Fine507.lib()) return;
            int xs = GcamModuleJNI.InterleavedReadViewU8_x_stride(r, null), ys = GcamModuleJNI.InterleavedReadViewU8_y_stride(r, null), cs = GcamModuleJNI.InterleavedReadViewU8_c_stride(r, null);
            long a = SystemClock.elapsedRealtime(); int n = (long) w * h * c > 32000000L ? -3 : warp(q, w, h, xs, ys, cs, c, W, H, ByteBuffer.allocateDirect(w * h * c));
            acquire.lg(n < 0 ? "X96_507 14 mm: glow map (UHDR) stays as it is, not known (" + n + "): " + w + "x" + h + "x" + c + " steps " + xs + " " + ys + " " + cs + " for " + W + "x" + H
                : "X96_507 14 mm: the glow map (UHDR) follows the lens correction, " + w + "x" + h + ", " + 100L * n / ((long) w * h) + " % moved, " + (SystemClock.elapsedRealtime() - a) + " ms");
        } catch (Throwable t) { acquire.lg("X96_507 glow map: " + t); }
        finally { try { if (r != 0) GcamModuleJNI.delete_InterleavedReadViewU8(r); if (v != 0) GcamModuleJNI.delete_InterleavedWriteViewU8(v); } catch (Throwable t) { /* a few bytes */ } }
    }
}

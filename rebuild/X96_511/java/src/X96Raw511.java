import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraCharacteristics;
import android.hardware.camera2.CameraManager;
import android.hardware.camera2.CaptureFailure;
import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.TotalCaptureResult;
import android.app.ActivityThread;
import android.media.Image;
import android.os.Environment;
import android.os.SystemClock;
import android.view.Surface;
import java.io.BufferedOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.Buffer;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.ShortBuffer;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Locale;
import java.util.zip.Deflater;
import java.util.zip.ZipEntry;
import java.util.zip.ZipOutputStream;

/**
 * X96_511, a look at the camera for the next build, only with x96_200probe_on.txt in Download. The textures his 200 MP photos lack are gone before GCam gets the frames: vivo's camera puts the colours of the 4 x 4 cells in order itself and smooths. RawR's
 * notes (Ed) say that a sensor mode chosen by hand (vivo.control.forceSensorMode 0) hands out the cells as they are, and that some keys the stock camera sends are not needed. So: the first press on the 35 mm and the first on the 85 mm after the app was opened
 * take no photo, but one frame each way, all of the same scene:
 *   now     as the photos get them today
 *   few     without the keys RawR found unneeded (is something among them that smooths?)
 *   modeN   with each sensor mode of full size there is (the camera's own table), 3 at most; 0 when there is no table
 * Pieces of the frames go into Download/X96_200MP_probe_35mm_TIME.zip, for this frame of 380 MB each is far too large to be sent around: the middle (2048 x 2048), corners and sides (1024 x 1024), and the mean of each place of an 8 x 8 cell in squares of 256
 * pixels (the places of such cells differ in strength, which has to be known to put the colours in order). Nothing else is changed; the next press takes a photo again.
 */
final class X96Raw511 extends CameraCaptureSession.CaptureCallback {
    static final String ON = "x96_200probe_on.txt", MODE = "vivo.control.forceSensorMode";
    private static final String[] SPARE = {"vivo.control.camera_scenery_pro", "vivo.control.onlyDng", "vivo.control.isCapture", "vivo.control.sensorMode", "vivo.control.isUpscale", "vivo.control.isPAPNeeded"};
    private static final int W = X96Big508.W, WAIT = 13000, ALL = 110000;
    private static int done;                                                       // 1 the 35 mm, 2 the 85 mm: had its turn since the app was opened

    private final X96Big508.Shot x; private final List<String> ways = new ArrayList<>(); private final StringBuilder text = new StringBuilder(); private final long t0 = X96Big508.now();
    private int n; private long sent, got; private Image pic; private TotalCaptureResult result; private ZipOutputStream zip; private File file;

    private static int bit(String cam) { return "3".equals(cam) ? 1 : 2; }
    static boolean wanted(String cam) { return (done & bit(cam)) == 0 && acquire.flag154(ON); }

    /** GCam's thread */
    X96Raw511(X96Big508.Shot x) {
        this.x = x; done |= bit(x.cam); ways.add("now"); ways.add("few"); for (int m : modes()) ways.add("mode" + m);
        note("test of the 200 MP camera " + x.cam + " in place of a photo: " + ways + ", " + Math.round(x.et * x.light) + " ns ISO " + x.iso + "; " + ON); X96Big508.tell("200 MP test, about " + 8 * ways.size() + " s: hold still on something with fine texture, stay in the app");
    }
    /** {number of modes, numbers for each, then for each: width, height, pictures per second ...}: those of full size */
    private int[] modes() {
        try {
            CameraCharacteristics c = ((CameraManager) ActivityThread.currentApplication().getSystemService("camera")).getCameraCharacteristics(x.cam); int[] t = c.get(new CameraCharacteristics.Key<>("org.quic.camera2.sensormode.info.SensorModeTable", int[].class));
            int[] r = full(t); note("sensor modes: " + (t == null ? "no table" : Arrays.toString(t)) + "; of full size: " + Arrays.toString(r)); return r.length == 0 ? new int[] {0} : r;
        } catch (Throwable t) { note("sensor modes: " + t); return new int[] {0}; }
    }
    static int[] full(int[] t) {
        int[] r = new int[3]; int k = 0; if (t != null && t.length > 4 && t[0] > 0 && t[0] < 200 && t[1] > 2) for (int i = 0; i < t[0] && k < 3 && 4 + i * t[1] <= t.length; i++) if (t[2 + i * t[1]] >= 16000 && t[3 + i * t[1]] >= 12000) r[k++] = i; return Arrays.copyOf(r, k);
    }

    // ---------------------------------------------------------------- one frame after the other, all on X96Big508's own thread

    /** X96Big508.burst: the decision frame is there and nothing repeats */
    @SuppressWarnings({"unchecked", "rawtypes"})
    void send() throws Exception {
        String w = ways.get(n); CaptureRequest.Builder b = x.b; long id = SystemClock.elapsedRealtimeNanos();
        if (w.equals("few")) for (String k : SPARE) b.set(new CaptureRequest.Key(k, Integer.class), null); if (w.startsWith("mode")) X96Big508.set(b, MODE, new int[] {Integer.parseInt(w.substring(4))});
        X96Big508.set(b, "vivo.control.requestId", id); X96Big508.set(b, "vivo.control.frameFlag", id); X96Big508.set(b, "vivo.control.globalCaptureId", id + 5); b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, Math.round(x.et * x.light)); b.set(CaptureRequest.SENSOR_SENSITIVITY, x.iso);
        try { result = null; sent = X96Big508.now(); x.s.capture(b.build(), this, X96Big508.hand()); note("frame " + (n + 1) + " of " + ways.size() + ", " + w + ": sent"); X96Big508.tell("200 MP test: frame " + (n + 1) + " of " + ways.size()); }
        finally { X96Big508.still(b); b.set(new CaptureRequest.Key(MODE, int[].class), null); }
    }
    /** acquire hands a picture on only when X96C has seen its result */
    public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest q, TotalCaptureResult r) { if (sent != 0) result = r; x.cb.onCaptureCompleted(s, q, r); if (sent != 0 && pic != null) store(); }
    public void onCaptureFailed(CameraCaptureSession s, CaptureRequest q, CaptureFailure f) { if (sent == 0) return; note("the camera failed, reason " + f.getReason()); next(); }
    public void onCaptureBufferLost(CameraCaptureSession s, CaptureRequest q, Surface u, long frame) { if (sent == 0 || x.r != null && u != x.r.getSurface()) return; note("the camera lost the picture"); next(); }
    /** X96Big508.bad, the thread of the reader: a picture */
    void came(final Image i) {
        X96Big508.hand().post(new Runnable() { public void run() { if (sent == 0 || pic != null || zip == null && file != null) { i.close(); return; } pic = i; got = X96Big508.now(); if (result != null) store(); } });
    }
    /** X96Big508.watch, every 200 ms */
    void look(long t) {
        if (t - t0 > ALL) { X96Big508.over(x, "200 MP test stopped after " + ALL / 1000 + " s, " + said()); return; }
        if (sent > 0 && pic != null && t - got > 1500) store(); else if (sent > 0 && pic == null && t - sent > WAIT) { note("nothing came for " + WAIT / 1000 + " s"); next(); }
    }
    private void next() {
        sent = 0; if (++n >= ways.size()) { X96Big508.over(x, "200 MP test done: " + said() + ". The next press takes a photo again"); return; }
        try { X96Big508.choose(x); } catch (Throwable t) { X96Big508.over(x, "200 MP test: " + t); }
    }
    private String said() { shut(); return file == null ? "nothing came" : "Download/" + file.getName() + ", " + (file.length() >> 20) + " MB"; }

    // ---------------------------------------------------------------- what is kept of a frame

    private void store() {
        Image i = pic; pic = null; TotalCaptureResult r = result; long t = X96Big508.now(); String w = (n + 1) + "_" + ways.get(n);
        try {
            Image.Plane p = i.getPlanes()[0]; ByteBuffer b = p.getBuffer().duplicate(); b.order(ByteOrder.LITTLE_ENDIAN); int rs = p.getRowStride(), h = i.getHeight();
            note(w + ": " + i.getWidth() + "x" + h + " after " + (got - sent) + " ms" + (r == null ? ", no result" : ", " + r.get(CaptureResult.SENSOR_EXPOSURE_TIME) + " ns ISO " + r.get(CaptureResult.SENSOR_SENSITIVITY) + ", sensor mode " + X96Big508.seamless(r) + ", black " + Arrays.toString(r.get(CaptureResult.SENSOR_DYNAMIC_BLACK_LEVEL))));
            if (i.getWidth() != W || !X96Big508.any(b, rs, h, 4200, 3200)) note(w + ": " + (X96Big508.any(b, rs, h, 0, 0) ? "12 MP in the corner" : "empty"));
            else {
                double[] d = beside(b, rs, h); int c = cell(d); note(w + ": " + (c == 1 ? "colours in order (plain RGGB)" : "CELLS OF " + c + " x " + c + ", as they come from the sensor") + String.format(Locale.US, "; beside 1: %.1f 2: %.1f 4: %.1f 8: %.1f, below %.1f %.1f %.1f %.1f; ", d[0], d[1], d[2], d[3], d[4], d[5], d[6], d[7]) + X96Big508.plain(b, rs, h));
                open(); piece(w, b, rs, W / 2 - 1024 & ~7, h / 2 - 1024 & ~7, 2048); boolean all = n == 0 || c > 1; int[] a = {0, W / 2 - 512 & ~7, W - 1024 & ~7}, e = {0, h / 2 - 512 & ~7, h - 1024 & ~7};
                for (int k = 0; k < 9; k++) if (k != 4 && (all || k == 0 || k == 8)) piece(w, b, rs, a[k % 3], e[k / 3], 1024);
                if (all) { byte[] m = places(b, rs, h); zip.putNextEntry(new ZipEntry(w + "_places_64x" + m.length / 16384 + "x64.f32")); zip.write(m); zip.closeEntry(); } zip.flush();
            }
            note(w + ": kept in " + (X96Big508.now() - t) + " ms");
        } catch (Throwable e) { note(w + ": " + e); } finally { i.close(); }
        next();
    }
    private void open() throws IOException {
        if (zip != null) return; file = new File(Environment.getExternalStoragePublicDirectory("Download"), "X96_200MP_probe_" + ("3".equals(x.cam) ? "35mm" : "85mm") + String.format(Locale.US, "_%1$tH%1$tM%1$tS.zip", System.currentTimeMillis()));
        zip = new ZipOutputStream(new BufferedOutputStream(new FileOutputStream(file), 1 << 18)); zip.setLevel(Deflater.BEST_SPEED);
        try { File[] l = new File("/vendor/etc/camera/sensormode-selector").listFiles(); note("vivo's list of sensor modes: " + (l == null ? "not to be read" : l.length + " file(s)")); if (l != null) for (File f : l) if (f.length() < 4000000) copy(f); } catch (Throwable t) { note("vivo's list of sensor modes: " + t); }
    }
    private void copy(File f) throws IOException { byte[] c = new byte[65536]; try (FileInputStream i = new FileInputStream(f)) { int k = i.read(c); if (k <= 0) return; zip.putNextEntry(new ZipEntry("modes_" + f.getName())); for (; k > 0; k = i.read(c)) zip.write(c, 0, k); zip.closeEntry(); } }
    /** s x s pixels of 16 bits, lowest first; x0, y0 are multiples of 8 */
    private void piece(String w, ByteBuffer b, int rs, int x0, int y0, int s) throws IOException {
        byte[] row = new byte[2 * s]; zip.putNextEntry(new ZipEntry(w + "_x" + x0 + "_y" + y0 + "_" + s + "x" + s + ".raw")); for (int y = y0; y < y0 + s; y++) { ((Buffer) b).position(y * rs + 2 * x0); b.get(row); zip.write(row); } ((Buffer) b).position(0); zip.closeEntry();
    }
    /** closes the file; the lines of the log about this test go into it as well */
    synchronized void shut() {
        ZipOutputStream z = zip; zip = null; sent = 0; if (z != null) try { z.putNextEntry(new ZipEntry("info.txt")); z.write(text.toString().getBytes("UTF-8")); z.closeEntry(); z.close(); } catch (Throwable t) { X96Big508.say("test: " + t); }
        if (pic != null) { pic.close(); pic = null; }
    }
    private void note(String s) { text.append(X96Big508.now() - t0).append(" ms ").append(s).append('\n'); X96Big508.say("test: " + s); }

    /** mean difference to the pixel 1, 2, 4, 8 beside and below, at 6000 places in the middle half: RGGB in order: much, little, little, little; cells of 2 x 2: some, much, little, little; cells of 4 x 4: little, some, much, little */
    static double[] beside(ByteBuffer b, int rs, int h) {
        double[] d = new double[8]; int m = 6000; for (int k = 0; k < m; k++) { int x = W / 4 + (int) (k * 7919L % (W / 2)), y = h / 4 + (int) (k * 6007L % (h / 2)), v = b.getShort(y * rs + 2 * x) & 0xffff; for (int j = 0; j < 4; j++) { d[j] += Math.abs(v - (b.getShort(y * rs + 2 * (x + (1 << j))) & 0xffff)); d[4 + j] += Math.abs(v - (b.getShort((y + (1 << j)) * rs + 2 * x) & 0xffff)); } }
        for (int j = 0; j < 8; j++) d[j] /= m; return d;
    }
    /** pixels of one colour side by side: 1, 2 or 4 */
    static int cell(double[] d) { double a = d[0] + d[4], b = d[1] + d[5], c = d[2] + d[6], e = d[3] + d[7]; return c > 1.5 * e && c > b ? 4 : b > 1.5 * c && b > a ? 2 : 1; }
    /** mean of each of the 64 places of an 8 x 8 cell, in squares of 256 pixels, 64 beside each other: floats, lowest byte first */
    static byte[] places(ByteBuffer b, int rs, int h) {
        int rows = (h + 255) / 256; ByteBuffer o = ByteBuffer.allocate(rows * 64 * 64 * 4).order(ByteOrder.LITTLE_ENDIAN); short[] a = new short[W]; ShortBuffer s = b.duplicate().order(ByteOrder.LITTLE_ENDIAN).asShortBuffer(); int[] m = new int[64 * 64];
        for (int r = 0; r < rows; r++) {
            Arrays.fill(m, 0); int e = Math.min(h, r * 256 + 256);
            for (int y = r * 256; y < e; y++) { ((Buffer) s).position(y * (rs / 2)); s.get(a); int q = (y & 7) * 8; for (int x = 0; x < W; x++) m[(x >> 8) * 64 + q + (x & 7)] += a[x] & 0xffff; }
            for (int c = 0; c < 64; c++) { float k = 64f / ((Math.min(W, c * 256 + 256) - c * 256) * (e - r * 256)); for (int i = 0; i < 64; i++) o.putFloat(m[c * 64 + i] * k); }
        }
        return o.array();
    }
}

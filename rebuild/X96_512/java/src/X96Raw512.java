import android.content.SharedPreferences;
import android.hardware.camera2.CameraCaptureSession;
import android.hardware.camera2.CameraDevice;
import android.hardware.camera2.CaptureFailure;
import android.hardware.camera2.CaptureRequest;
import android.hardware.camera2.CaptureResult;
import android.hardware.camera2.TotalCaptureResult;
import android.hardware.camera2.params.OutputConfiguration;
import android.hardware.camera2.params.SessionConfiguration;
import android.media.Image;
import android.media.ImageReader;
import android.os.Environment;
import android.os.SystemClock;
import android.view.Surface;
import java.io.BufferedOutputStream;
import java.io.File;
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
import java.util.concurrent.Executor;
import java.util.zip.Deflater;
import java.util.zip.ZipEntry;
import java.util.zip.ZipOutputStream;

/**
 * X96_512, a second look at the camera, only with x96_200probe_on.txt in Download. The first one (X96_511, his zips of 29 Dec, 12:47 and 12:49) showed: inside vivo's own 200 MP session every frame comes with its colours in order, with and without the six keys
 * RawR found unneeded, and with the sensor mode chosen by hand. vivo's list of sensor modes tells why: each lens has one mode of full size only, "QuadCFA", with no word about sorting; the sensor gives the cells as they are, and vivo's software sorts and smooths behind it.
 * RawR (Ed) gets the cells of the X200 Ultra's 85 mm: a session for the photo alone, none of vivo's 200 MP keys, the sensor mode on the still. So the first press on the 35 mm and the first on the 85 mm take no photo, but test frames of the same scene, until cells come:
 *   now         as the photos get them, to compare
 *   small+mode  the camera is told to stay in the small mode (a decision frame at a high ISO), the still asks for sensor mode 0
 *   bare+mode   the same, and the still carries none of vivo's keys
 *   ai+mode     the keys of the 50 MP still (that is how those come unsorted)
 *   own         a session of our own, GCam's is closed: nothing but sensor mode 0 on the stills (RawR's way on the X200 Ultra)
 *   own+mode    sensor mode 0 on the session too
 *   own+keys    vivo's 200 MP keys and sensor mode 0 on session and stills (RawR's early experiment on this phone)
 * In our own session 3 stills are asked for at once: how fast do they come when nothing sorts them? Pieces go into Download/X96_200MP_probe2_35mm_TIME.zip. After it the app starts its camera anew. Once per lens; choosing 200MP in the menu allows it again.
 */
final class X96Raw512 extends CameraCaptureSession.CaptureCallback implements ImageReader.OnImageAvailableListener, Executor {
    static final String ON = "x96_200probe_on.txt", MODE = "vivo.control.forceSensorMode", DONE = "probe512";
    static final String[] WAYS = {"now", "small+mode", "bare+mode", "ai+mode", "own", "own+mode", "own+keys"};
    private static final String[] SPARE = {"vivo.control.camera_scenery_pro", "vivo.control.onlyDng", "vivo.control.isCapture", "vivo.control.sensorMode", "vivo.control.isUpscale", "vivo.control.isPAPNeeded"},
        VIVO = {"vivo.control.ultra_highresolution", "vivo.control.is_ProRaw_on", "vivo.control.echo.mode", "vivo.control.scenery.subfunction", "vivo.control.session.uiSwitch_state", "vivo.control.is_pro_mode", "com.vivo.current_ui_module"};
    private static final int W = X96Big508.W, WAIT = 13000, ALL = 110000, BURST = 3;

    private final X96Big508.Shot x; private final CameraDevice device; private final StringBuilder text = new StringBuilder(); private final long t0 = X96Big508.now();
    private int n, left, nth; private long sent, got; private Image pic; private TotalCaptureResult result; private Float focus; private ZipOutputStream zip; private File file; private boolean raw; private CameraCaptureSession mine;
    volatile boolean alone;                                                         // our own session is open, GCam's is gone

    private static int bit(String cam) { return "3".equals(cam) ? 1 : 2; }
    static boolean wanted(String cam) {
        try {
            SharedPreferences k = X96Big508.keep(); int d = k.getInt(DONE, 0); if (!acquire.flag154(ON)) { if (d != 0) k.edit().putInt(DONE, 0).commit(); return false; }
            if ((d & bit(cam)) != 0) return false; k.edit().putInt(DONE, d | bit(cam)).commit(); return true;                             // noted before it runs: whatever happens, the next press takes a photo
        } catch (Throwable t) { X96Big508.say("test: " + t); return false; }
    }

    /** GCam's thread */
    X96Raw512(X96Big508.Shot x) {
        this.x = x; device = x.s.getDevice(); note("second test of the 200 MP camera " + x.cam + " in place of a photo: " + Arrays.toString(WAYS) + ", " + Math.round(x.et * x.light) + " ns ISO " + x.iso + "; " + ON);
        X96Big508.tell("200 MP test 2, up to 40 s: hold still on something with fine texture, stay in the app");
    }

    // ---------------------------------------------------------------- one way after the other, all on X96Big508's own thread

    /** the decision frame of this way asks for the small mode: over ISO 512 the camera decides so (RawR) */
    int decide(int iso) { return n > 0 ? 1600 : iso; }
    /** X96Big508.burst: the decision frame is there and nothing repeats */
    @SuppressWarnings({"unchecked", "rawtypes"})
    void send() throws Exception {
        CaptureRequest.Builder b = x.b;
        if (n == 2 || n == 3) { for (String k : VIVO) b.set(new CaptureRequest.Key(k, Integer.class), null); for (String k : SPARE) b.set(new CaptureRequest.Key(k, Integer.class), null); }
        if (n == 3) { X96Big508.set(b, "vivo.control.ai_highresolution", 1); X96Big508.set(b, VIVO[0], 0); X96Big508.set(b, VIVO[1], 2); X96Big508.set(b, VIVO[3], 5); }
        if (n > 0) X96Big508.set(b, MODE, new int[] {0}); light(b); if (n != 2) ids(b); else for (String k : ID) b.set(new CaptureRequest.Key(k, Long.class), null);
        try { result = null; left = 1; nth = 0; sent = X96Big508.now(); x.s.capture(b.build(), this, X96Big508.hand()); said("sent"); }
        finally { for (int i = 0; i < VIVO.length; i++) X96Big508.set(b, VIVO[i], VALUE[i]); b.set(new CaptureRequest.Key("vivo.control.ai_highresolution", Integer.class), null); X96Big508.still(b); b.set(new CaptureRequest.Key(MODE, int[].class), null); }
    }
    private static final int[] VALUE = {1, 2, 2, 5, 2, 1, 74};
    private void light(CaptureRequest.Builder b) { b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, Math.round(x.et * x.light)); b.set(CaptureRequest.SENSOR_SENSITIVITY, x.iso); }
    private static void ids(CaptureRequest.Builder b) { long id = SystemClock.elapsedRealtimeNanos(); X96Big508.set(b, ID[0], id); X96Big508.set(b, ID[1], id); X96Big508.set(b, ID[2], id + 5); }
    private static final String[] ID = {"vivo.control.requestId", "vivo.control.frameFlag", "vivo.control.globalCaptureId"};
    private void said(String s) { note("way " + (n + 1) + " of " + WAYS.length + ", " + WAYS[n] + ": " + s); X96Big508.tell("200 MP test: step " + (n + 1) + " of " + WAYS.length); }

    /** a session of our own in place of GCam's. The small YUV stream is there because vivo's camera may crash without it (RawR); no request asks for a picture in it */
    private void open() throws Exception {
        if (!alone) { alone = true; X96Big508.quit(x); x.r.setOnImageAvailableListener(this, X96Big508.hand()); }
        mine = null; note("way " + (n + 1) + ", " + WAYS[n] + ": key 40 says " + acquire.gate()); X96Big508.p().put("X96WD324", "X96WD324");
        List<OutputConfiguration> l = new ArrayList<>(); l.add(new OutputConfiguration(x.r.getSurface())); ImageReader y = (ImageReader) X96Big508.p().get("X96Y413"); if (y != null) l.add(new OutputConfiguration(y.getSurface()));
        final int way = n; SessionConfiguration c = new SessionConfiguration(0, l, this, new CameraCaptureSession.StateCallback() {
            public void onConfigured(CameraCaptureSession s) { if (way != n || !alone) return; mine = s; try { stills(); } catch (Throwable t) { note(WAYS[n] + ": " + t); next(); } }
            public void onConfigureFailed(CameraCaptureSession s) { if (way != n || !alone) return; note(WAYS[n] + ": the camera did not take the session"); next(); }
        });
        if (n > 4) { CaptureRequest.Builder b = device.createCaptureRequest(1); mode(b); c.setSessionParameters(b.build()); }
        sent = X96Big508.now(); left = 0; result = null; device.createCaptureSession(c);
    }
    private void mode(CaptureRequest.Builder b) { if (n == 6) for (int i = 0; i < 5; i++) X96Big508.set(b, VIVO[i], VALUE[i]); X96Big508.set(b, MODE, new int[] {0}); }
    private void stills() throws Exception {
        CaptureRequest.Builder b = device.createCaptureRequest(2); b.addTarget(x.r.getSurface()); mode(b); if (n == 6) { X96Big508.set(b, VIVO[5], 1); X96Big508.set(b, VIVO[6], 74); }
        b.set(CaptureRequest.CONTROL_AE_MODE, 0); light(b); b.set(CaptureRequest.SENSOR_FRAME_DURATION, 142857143L); Integer o = x.b.get(CaptureRequest.LENS_OPTICAL_STABILIZATION_MODE); b.set(CaptureRequest.LENS_OPTICAL_STABILIZATION_MODE, o == null ? 1 : o);
        if (focus != null) { b.set(CaptureRequest.CONTROL_AF_MODE, 0); b.set(CaptureRequest.LENS_FOCUS_DISTANCE, focus); }                                         // a new session would focus again
        List<CaptureRequest> l = new ArrayList<>(); for (int i = 0; i < BURST; i++) { if (n == 6) ids(b); l.add(b.build()); }
        note(WAYS[n] + ": session stands after " + (X96Big508.now() - sent) + " ms"); left = BURST; nth = 0; sent = X96Big508.now(); mine.captureBurst(l, this, X96Big508.hand()); said("sent, focus " + focus);
    }
    public void execute(Runnable r) { X96Big508.hand().post(r); }

    public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest q, TotalCaptureResult r) {
        Float d = r.get(CaptureResult.LENS_FOCUS_DISTANCE); if (d != null && !alone) focus = d; if (sent != 0 && result == null) result = r;
        if (!alone) x.cb.onCaptureCompleted(s, q, r);                                // acquire hands a picture on only when X96C has seen its result
        else note(WAYS[n] + ": result, " + r.get(CaptureResult.SENSOR_EXPOSURE_TIME) + " ns ISO " + r.get(CaptureResult.SENSOR_SENSITIVITY) + ", sensor mode " + X96Big508.seamless(r) + ", taken at " + r.get(CaptureResult.SENSOR_TIMESTAMP));
        if (sent != 0 && pic != null) store();
    }
    public void onCaptureFailed(CameraCaptureSession s, CaptureRequest q, CaptureFailure f) { if (sent == 0) return; note("the camera failed, reason " + f.getReason()); if (--left <= 0) next(); }
    public void onCaptureBufferLost(CameraCaptureSession s, CaptureRequest q, Surface u, long frame) { if (sent == 0 || x.r != null && u != x.r.getSurface()) return; note("the camera lost the picture"); if (--left <= 0) next(); }
    /** X96Big508.bad, the thread of the reader: a picture in GCam's session */
    void came(final Image i) { X96Big508.hand().post(new Runnable() { public void run() { take(i); } }); }
    /** a picture in our own session */
    public void onImageAvailable(ImageReader r) { try { Image i = r.acquireNextImage(); if (i != null) take(i); } catch (Throwable t) { note("picture: " + t); } }
    private void take(Image i) { if (sent == 0 || left <= 0 || pic != null || zip == null && file != null) { i.close(); note("a picture nobody waits for"); return; } pic = i; got = X96Big508.now(); if (result != null || alone) store(); }
    /** X96Big508.watch, every 200 ms */
    void look(long t) {
        if (alone) X96Big508.p().put("X96WD324", "X96WD324"); if (t - t0 > ALL) { end("stopped after " + ALL / 1000 + " s, " + zipped()); return; }
        if (sent > 0 && pic != null && t - got > 1500) store(); else if (sent > 0 && pic == null && t - Math.max(sent, got) > (alone ? 7000 : WAIT)) { note("nothing came for " + (t - Math.max(sent, got)) / 1000 + " s"); next(); }
    }
    private void next() {
        sent = 0; got = 0; if (raw || ++n >= WAYS.length) { end((raw ? "done, RAW CELLS FOUND: " : "done, no raw cells: ") + zipped() + ". The next press takes a photo again"); return; }
        try { if (n < 4) X96Big508.choose(x); else open(); } catch (Throwable t) { note(WAYS[n] + ": " + t); if (n < 4) end(String.valueOf(t)); else next(); }
    }
    private void end(String s) { X96Big508.over(x, "200 MP test 2 " + s); }
    private String zipped() { shut(); return file == null ? "nothing came" : "Download/" + file.getName() + ", " + (file.length() >> 20) + " MB"; }

    // ---------------------------------------------------------------- what is kept of a frame

    private void store() {
        Image i = pic; pic = null; TotalCaptureResult r = result; long t = X96Big508.now(); String w = (n + 1) + "_" + WAYS[n] + (nth++ > 0 ? "_" + nth : ""); left--;
        try {
            Image.Plane p = i.getPlanes()[0]; ByteBuffer b = p.getBuffer().duplicate(); b.order(ByteOrder.LITTLE_ENDIAN); int rs = p.getRowStride(), h = i.getHeight();
            note(w + ": " + i.getWidth() + "x" + h + " after " + (got - sent) + " ms, taken at " + i.getTimestamp() + (r == null ? ", no result" : ", " + r.get(CaptureResult.SENSOR_EXPOSURE_TIME) + " ns ISO " + r.get(CaptureResult.SENSOR_SENSITIVITY) + ", sensor mode " + X96Big508.seamless(r) + ", black " + Arrays.toString(r.get(CaptureResult.SENSOR_DYNAMIC_BLACK_LEVEL))));
            if (i.getWidth() != W || !X96Big508.any(b, rs, h, 4200, 3200)) note(w + ": " + (X96Big508.any(b, rs, h, 0, 0) ? "12 MP in the corner" : "empty"));
            else {
                double[] d = beside(b, rs, h); int c = cell(d); if (c > 1) raw = true; note(w + ": " + (c == 1 ? "colours in order (plain RGGB)" : "CELLS OF " + c + " x " + c + ", as they come from the sensor") + String.format(Locale.US, "; beside 1: %.1f 2: %.1f 4: %.1f 8: %.1f, below %.1f %.1f %.1f %.1f; ", d[0], d[1], d[2], d[3], d[4], d[5], d[6], d[7]) + X96Big508.plain(b, rs, h));
                file(); piece(w, b, rs, W / 2 - 1024 & ~7, h / 2 - 1024 & ~7, 2048); boolean all = n == 0 || c > 1 && nth == 1; int[] a = {0, W / 2 - 512 & ~7, W - 1024 & ~7}, e = {0, h / 2 - 512 & ~7, h - 1024 & ~7};
                for (int k = 0; k < 9; k++) if (k != 4 && all) piece(w, b, rs, a[k % 3], e[k / 3], 1024);
                if (all) { byte[] m = places(b, rs, h); zip.putNextEntry(new ZipEntry(w + "_places_64x" + m.length / 16384 + "x64.f32")); zip.write(m); zip.closeEntry(); } zip.flush();
            }
            note(w + ": kept in " + (X96Big508.now() - t) + " ms");
        } catch (Throwable e) { note(w + ": " + e); } finally { i.close(); }
        if (left <= 0) next();
    }
    private void file() throws IOException {
        if (zip != null) return; file = new File(Environment.getExternalStoragePublicDirectory("Download"), "X96_200MP_probe2_" + ("3".equals(x.cam) ? "35mm" : "85mm") + String.format(Locale.US, "_%1$tH%1$tM%1$tS.zip", System.currentTimeMillis()));
        zip = new ZipOutputStream(new BufferedOutputStream(new FileOutputStream(file), 1 << 18)); zip.setLevel(Deflater.BEST_SPEED);
    }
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

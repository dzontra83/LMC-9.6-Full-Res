package xenius.probe;

import android.content.ContentResolver;
import android.content.ContentValues;
import android.content.Context;
import android.graphics.SurfaceTexture;
import android.hardware.camera2.*;
import android.hardware.camera2.params.OutputConfiguration;
import android.hardware.camera2.params.SessionConfiguration;
import android.media.Image;
import android.media.ImageReader;
import android.net.Uri;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.SystemClock;
import android.provider.MediaStore;
import android.util.Range;
import android.view.Surface;
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.io.OutputStream;
import java.lang.reflect.Array;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.Executor;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;
import java.util.zip.Deflater;
import java.util.zip.ZipEntry;
import java.util.zip.ZipOutputStream;

/** Goes through all ways (Way) on both lenses, each with a freshly opened camera, and keeps pieces of what comes. A way that hangs costs its waiting time and nothing else */
class Probe implements Runnable {
    interface Screen { void line(String s); void step(String lens, int n, int of); SurfaceTexture view(); void done(String result, String name, Uri file); }
    static final int W = 16320, FRAMES = 2; static final String TABLE = "org.quic.camera2.sensormode.info.SensorModeTable";
    static int FIRST = 9000, NEXT = 6000, OPEN = 6000, REST = 400, SICK = 2500, SHOT = 142857143;

    private final Context app; final Screen screen; final CameraManager manager; final Gate gate; final HandlerThread thread = new HandlerThread("camera"); Handler hand;
    final StringBuilder all = new StringBuilder(); private final StringBuilder way = new StringBuilder(); private final List<String> found = new ArrayList<>(), table = new ArrayList<>(); private ZipOutputStream zip; Uri file; String name = ""; private final long t0 = SystemClock.elapsedRealtime(); volatile boolean stop;
    volatile String sick; long exposure = 33333333; int iso = 200; Float focus; private String lens = ""; private boolean whole; private Range<Integer> speed;

    Probe(Context app, Screen screen) { this.app = app; this.screen = screen; manager = (CameraManager) app.getSystemService("camera"); gate = new Gate(app.getSharedPreferences("probe", 0)); }
    static int high(String cam) { return "3".equals(cam) ? 12256 : 12288; }

    public void run() {
        String end;
        try {
            thread.start(); hand = new Handler(thread.getLooper()); gate.restore(); gate.save(); open(); say("200MP Probe 1, " + android.os.Build.MODEL + ", " + android.os.Build.DISPLAY + "; " + gate + "; " + free());
            for (String cam : new String[] {"3", "5"}) if (!stop) lens(cam);
            end = stop ? "Stopped" : found.isEmpty() ? "Done: no raw cells in any of the ways" : "RAW CELLS FOUND: " + String.join(", ", found);
        } catch (Throwable t) { end = "Failed: " + t; say(end); }
        try { gate.restore(); } catch (Throwable t) { say("keys: " + t); }
        say(end + "; " + gate); shut(); thread.quitSafely(); screen.done(end, name, file);
    }

    String title() { return "X96_probe_"; }
    // ---------------------------------------------------------------- the file

    void open() throws IOException {
        name = title() + String.format(Locale.US, "%1$tH%1$tM%1$tS", System.currentTimeMillis()) + ".zip"; ContentResolver r = app.getContentResolver(); ContentValues v = new ContentValues(); v.put("_display_name", name); v.put("mime_type", "application/zip"); v.put("relative_path", "Download/");
        file = r.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v); if (file == null) throw new IOException("no file in Download"); OutputStream o = r.openOutputStream(file); zip = new ZipOutputStream(new java.io.BufferedOutputStream(o, 1 << 18)); zip.setLevel(Deflater.BEST_SPEED); screen.line("File: Download/" + name);
    }
    void put(String name, byte[] b) { if (zip == null) return; try { zip.putNextEntry(new ZipEntry(name)); zip.write(b); zip.closeEntry(); zip.flush(); } catch (IOException t) { all.append("file: ").append(t).append('\n'); } }
    void text(String name, CharSequence s) { try { put(name, s.toString().getBytes("UTF-8")); } catch (java.io.UnsupportedEncodingException t) { } }
    void shut() { StringBuilder s = new StringBuilder(); for (String l : table) s.append(l).append('\n'); text("info.txt", s.append('\n').append(all)); try { if (zip != null) zip.close(); } catch (IOException t) { screen.line("file: " + t); } zip = null; }
    void say(String s) { String l = (SystemClock.elapsedRealtime() - t0) + " ms " + s; all.append(l).append('\n'); way.append(l).append('\n'); android.util.Log.i("X96PROBE", l); screen.line(s); }
    static String free() { try (BufferedReader r = new BufferedReader(new FileReader("/proc/meminfo"))) { for (String l; (l = r.readLine()) != null; ) if (l.startsWith("MemAvailable:")) return (Long.parseLong(l.replaceAll("[^0-9]", "")) >> 10) + " MB free"; } catch (Throwable t) { } return "free memory not known"; }

    // ---------------------------------------------------------------- one lens

    private void lens(String cam) {
        lens = "3".equals(cam) ? "35mm" : "85mm"; whole = false; exposure = 33333333; iso = 200; focus = null; speed = null; say("---- " + lens + ", camera " + cam);
        try { text(lens + "_camera.txt", camera(cam)); } catch (Throwable t) { say("what the camera says about itself: " + t); }
        Way[] ways = Way.all(); screen.step(lens, 0, ways.length);
        try { look(cam); } catch (Throwable t) { say("viewfinder: " + t); }
        int shut = 0; for (int n = 0; n < ways.length && !stop && shut < 2; n++) {
            Way w = ways[n]; screen.step(lens, n + 1, ways.length); way.setLength(0); String r; long t = SystemClock.elapsedRealtime(); String id = String.format(Locale.US, "%s_%02d_%s", lens, n + 1, w.name); say(id + ": " + w.what);
            try { r = one(cam, w, id); } catch (Throwable e) { r = "failed: " + (e instanceof Bad ? e.getMessage() : e.toString()); }
            if (sick != null && !r.contains(sick)) r += " (" + sick + ")"; r += ", " + (SystemClock.elapsedRealtime() - t) + " ms in all"; say(id + ": " + r); table.add(id + ": " + r); text(id + ".txt", way); shut = r.contains("does not open") ? shut + 1 : 0;
        }
    }
    static final class Bad extends Exception { Bad(String s) { super(s); } }

    /** what the camera says about itself, and the names of all keys it takes */
    String camera(String cam) throws Exception {
        CameraCharacteristics c = manager.getCameraCharacteristics(cam); StringBuilder s = new StringBuilder(); for (CameraCharacteristics.Key<?> k : c.getKeys()) { Object v; try { v = c.get(k); } catch (Throwable t) { v = t; } s.append(k.getName()).append(" = ").append(show(v, 6000)).append('\n'); }
        Range<Integer>[] all = c.get(CameraCharacteristics.CONTROL_AE_AVAILABLE_TARGET_FPS_RANGES); if (all != null) for (Range<Integer> x : all) if (speed == null || x.getUpper() - x.getLower() > speed.getUpper() - speed.getLower()) speed = x;
        try { s.append(TABLE).append(" = ").append(show(c.get(new CameraCharacteristics.Key<>(TABLE, int[].class)), 6000)).append('\n'); } catch (Throwable t) { s.append(TABLE).append(": ").append(t).append('\n'); }
        s.append("\nrequest keys\n"); for (CaptureRequest.Key<?> k : c.getAvailableCaptureRequestKeys()) s.append(k.getName()).append('\n'); s.append("\nsession keys\n"); List<CaptureRequest.Key<?>> l = c.getAvailableSessionKeys(); if (l != null) for (CaptureRequest.Key<?> k : l) s.append(k.getName()).append('\n');
        s.append("\nresult keys\n"); for (CaptureResult.Key<?> k : c.getAvailableCaptureResultKeys()) s.append(k.getName()).append('\n'); return s.toString();
    }
    static String show(Object v, int most) {
        String s; if (v != null && v.getClass().isArray()) { int n = Array.getLength(v); StringBuilder b = new StringBuilder("["); for (int i = 0; i < n && b.length() < most; i++) b.append(i > 0 ? ", " : "").append(Array.get(v, i)); s = b.append("] (").append(n).append(")").toString(); } else s = String.valueOf(v);
        return s.length() > most ? s.substring(0, most) + " ..." : s;
    }

    // ---------------------------------------------------------------- camera, session: each call waits for its answer

    int use40 = 1;
    CameraDevice device(final String cam) throws Exception {
        String why = "";
        for (int n = 0; n < 5 && !stop; n++) {
            if (n > 0) SystemClock.sleep(SICK); final LinkedBlockingQueue<Object> q = new LinkedBlockingQueue<>(); final boolean[] late = {false}; sick = null;
            try {
                gate.set(40, use40);                                                       // a camera service that starts anew has forgotten it
                manager.openCamera(cam, new CameraDevice.StateCallback() {
                    public void onOpened(CameraDevice d) { synchronized (late) { if (!late[0]) { q.add(d); return; } } d.close(); }
                    public void onDisconnected(CameraDevice d) { sick = "camera taken away"; q.add(sick); d.close(); }
                    public void onError(CameraDevice d, int e) { sick = "camera error " + e; q.add(sick); d.close(); }
                }, hand);
                Object o = q.poll(OPEN, TimeUnit.MILLISECONDS); synchronized (late) { if (o == null) o = q.poll(); late[0] = true; } if (o instanceof CameraDevice) return (CameraDevice) o; why = o == null ? "no answer" : o.toString();
            } catch (CameraAccessException | IllegalArgumentException t) { why = t.toString(); }
            say("camera " + cam + " does not open: " + why + ", try " + (n + 1));
        }
        throw new Bad("camera does not open: " + why);
    }
    CameraCaptureSession session(CameraDevice d, List<Surface> to, CaptureRequest first) throws Exception {
        final LinkedBlockingQueue<Object> q = new LinkedBlockingQueue<>(); List<OutputConfiguration> l = new ArrayList<>(); for (Surface s : to) l.add(new OutputConfiguration(s));
        SessionConfiguration c = new SessionConfiguration(0, l, new Executor() { public void execute(Runnable r) { hand.post(r); } }, new CameraCaptureSession.StateCallback() { public void onConfigured(CameraCaptureSession s) { q.add(s); } public void onConfigureFailed(CameraCaptureSession s) { q.add("refused"); } });
        if (first != null) c.setSessionParameters(first); d.createCaptureSession(c); for (int n = 0; n < 80; n++) { Object o = q.poll(100, TimeUnit.MILLISECONDS); if (o instanceof CameraCaptureSession) return (CameraCaptureSession) o; if (o != null) throw new Bad("session refused"); if (sick != null) break; }
        throw new Bad(sick != null ? "session: " + sick : "session: no answer");
    }
    /** closing a camera that hangs can take long: at most 8 s are waited for it */
    void close(final CameraDevice d) {
        if (d == null) return; long t = SystemClock.elapsedRealtime(); Thread c = new Thread(new Runnable() { public void run() { try { d.close(); } catch (Throwable e) { } } }, "close"); c.start(); try { c.join(8000); } catch (InterruptedException e) { }
        t = SystemClock.elapsedRealtime() - t; if (t > 1500) say("closing the camera took " + t + " ms"); SystemClock.sleep(sick != null || t > 1500 ? SICK : REST);
    }

    /** the viewfinder for 2.5 s: exposure, focus */
    private void look(String cam) throws Exception {
        gate.set(40, 1); CameraDevice d = device(cam);
        try {
            List<Surface> l = new ArrayList<>(); SurfaceTexture v = screen.view(); ImageReader y = null; if (v != null) { v.setDefaultBufferSize(1440, 1080); l.add(new Surface(v)); } else { y = small(); l.add(y.getSurface()); }
            CameraCaptureSession s = session(d, l, null); CaptureRequest.Builder b = d.createCaptureRequest(1); b.addTarget(l.get(0)); b.set(CaptureRequest.CONTROL_AF_MODE, 4); final TotalCaptureResult[] r = {null};
            s.setRepeatingRequest(b.build(), new CameraCaptureSession.CaptureCallback() { public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest q, TotalCaptureResult t) { r[0] = t; } }, hand); for (int n = 0; n < 25 && !stop && sick == null; n++) SystemClock.sleep(100);
            TotalCaptureResult t = r[0]; if (t == null) throw new Bad("no picture" + (sick == null ? "" : ", " + sick)); Long e = t.get(CaptureResult.SENSOR_EXPOSURE_TIME); Integer i = t.get(CaptureResult.SENSOR_SENSITIVITY); if (e != null) exposure = e; if (i != null) iso = i; focus = t.get(CaptureResult.LENS_FOCUS_DISTANCE);
            say("viewfinder: " + exposure + " ns ISO " + iso + ", focus " + focus); if (iso > 800) { exposure = Math.min(200000000L, exposure * iso / 800); iso = 800; } s.stopRepeating(); if (y != null) y.close();
        } finally { close(d); }
    }
    ImageReader small() { return drain(ImageReader.newInstance(640, 480, 35, 4)); }
    /** nobody looks at these pictures */
    ImageReader drain(ImageReader y) { y.setOnImageAvailableListener(new ImageReader.OnImageAvailableListener() { public void onImageAvailable(ImageReader r) { try { for (Image i; (i = r.acquireLatestImage()) != null; ) i.close(); } catch (Throwable t) { } } }, hand); return y; }

    // ---------------------------------------------------------------- one way

    void keys(CaptureRequest.Builder b, Way w, boolean mode) {
        for (Map.Entry<String, Object> e : w.keys.entrySet()) key(b, e.getKey(), e.getValue()); if (mode && w.mode) key(b, Way.MODE, new int[] {w.sensor});
        if (w.pixel) key(b, "android.sensor.pixelMode", 1);
    }
    @SuppressWarnings({"unchecked", "rawtypes"})
    void key(CaptureRequest.Builder b, String k, Object v) {
        try { b.set(new CaptureRequest.Key(k, v instanceof int[] ? int[].class : v instanceof Long ? Long.class : Integer.class), v); return; } catch (Throwable t) { if (!(v instanceof Integer)) { say("key " + k + " not taken: " + t); return; } }
        try { b.set(new CaptureRequest.Key(k, Byte.class), ((Integer) v).byteValue()); } catch (Throwable t) { say("key " + k + " not taken: " + t); }
    }
    void shot(CaptureRequest.Builder b, Way w) {
        b.set(CaptureRequest.CONTROL_MODE, 1); b.set(CaptureRequest.CONTROL_AE_MODE, 0); b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, exposure); b.set(CaptureRequest.SENSOR_SENSITIVITY, iso); b.set(CaptureRequest.SENSOR_FRAME_DURATION, Math.max(exposure, SHOT)); b.set(CaptureRequest.LENS_OPTICAL_STABILIZATION_MODE, 1);
        if (focus != null) { b.set(CaptureRequest.CONTROL_AF_MODE, 0); b.set(CaptureRequest.LENS_FOCUS_DISTANCE, focus); } keys(b, w, true);
    }
    private void number(CaptureRequest.Builder b, Way w) {
        if (w.ids) ids(b);
    }
    void ids(CaptureRequest.Builder b) {
        long id = SystemClock.elapsedRealtimeNanos(); key(b, "vivo.control.requestId", id); key(b, "vivo.control.frameFlag", id); key(b, "vivo.control.globalCaptureId", id + 5);
        key(b, "vivo.control.onlyDng", 1); key(b, "vivo.control.isCapture", 0); key(b, "vivo.control.sensorMode", 0); key(b, "vivo.control.isUpscale", 1); key(b, "vivo.control.isPAPNeeded", 1);
    }

    private String one(String cam, Way w, String id) throws Exception {
        use40 = w.key40; if (w.key33 >= 0) gate.set(33, w.key33); CameraDevice d = device(cam); ImageReader r = null, y = null; final LinkedBlockingQueue<Pic> pictures = new LinkedBlockingQueue<>(); final Map<Long, TotalCaptureResult> results = new ConcurrentHashMap<>(); final LinkedBlockingQueue<String> lost = new LinkedBlockingQueue<>();
        try {
            if (w.key33 >= 0) gate.set(33, w.key33); r = ImageReader.newInstance(W, high(cam), w.format, FRAMES + 1, 0x1000000L);
            r.setOnImageAvailableListener(new ImageReader.OnImageAvailableListener() { public void onImageAvailable(ImageReader r) { try { Image i = r.acquireNextImage(); if (i != null) pictures.add(new Pic(i)); } catch (Throwable t) { lost.add("picture: " + t); } } }, hand);
            List<Surface> l = new ArrayList<>(); l.add(r.getSurface()); if (w.yuv) { y = small(); l.add(y.getSurface()); }
            CaptureRequest.Builder p = d.createCaptureRequest(w.template); if (w.template == 1) { p.set(CaptureRequest.CONTROL_MODE, 1); p.set(CaptureRequest.CONTROL_AE_MODE, 1); if (speed != null) p.set(CaptureRequest.CONTROL_AE_TARGET_FPS_RANGE, speed); } keys(p, w, w.onSession);
            long t = SystemClock.elapsedRealtime(); CameraCaptureSession s = session(d, l, p.build()); say("session stands after " + (SystemClock.elapsedRealtime() - t) + " ms; " + gate + "; " + free());
            final CameraCaptureSession.CaptureCallback cb = new CameraCaptureSession.CaptureCallback() {
                public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest q, TotalCaptureResult x) { Long at = x.get(CaptureResult.SENSOR_TIMESTAMP); if (at != null) results.put(at, x); }
                public void onCaptureFailed(CameraCaptureSession s, CaptureRequest q, CaptureFailure f) { lost.add("camera failed, reason " + f.getReason()); }
                public void onCaptureBufferLost(CameraCaptureSession s, CaptureRequest q, Surface u, long frame) { lost.add("camera lost a picture"); }
            };
            if (w.decide) decide(d, s, y, w);
            CaptureRequest.Builder b = d.createCaptureRequest(w.template); b.addTarget(r.getSurface()); shot(b, w); List<CaptureRequest> q = new ArrayList<>(); for (int n = 0; n < FRAMES + (w.template == 1 ? 1 : 0); n++) { number(b, w); q.add(b.build()); }
            t = SystemClock.elapsedRealtime(); s.captureBurst(q, cb, hand); String said = null; long last = t;
            for (int n = 0, gone = 0; n < FRAMES && gone + n < q.size(); ) {
                Pic i = pictures.poll(100, TimeUnit.MILLISECONDS); for (String x; (x = lost.poll()) != null; gone++) say(x);
                if (i == null) { if (stop) throw new Bad("stopped"); if (sick != null || SystemClock.elapsedRealtime() - last > (n == 0 ? FIRST : NEXT)) break; continue; }
                String x; try { x = keep(i.i, w, id, ++n, i.at - t, results); } finally { i.i.close(); }
                if (said == null || said.startsWith("empty")) said = x + ", after " + (i.at - t) + " ms"; else said += ", then " + x + " after " + (i.at - t) + " ms"; last = Math.max(last, i.at);
                if (x.startsWith("sorted")) break;                                      // the second one tells nothing new, and may take 4 s
            }
            if (said == null) throw new Bad(sick != null ? "no picture, " + sick : "no picture for " + (SystemClock.elapsedRealtime() - t) / 1000 + " s"); if (said.contains("CELLS")) found.add(id); return said;
        } finally { close(d); for (Pic i; (i = pictures.poll()) != null; ) i.i.close(); if (r != null) r.close(); if (y != null) y.close(); }
    }
    /** vivo's camera chooses between its full and its small mode on a viewfinder frame, by the gain: one at the lowest */
    void decide(CameraDevice d, CameraCaptureSession s, ImageReader y, Way w) throws Exception {
        CaptureRequest.Builder b = d.createCaptureRequest(1); b.addTarget(y.getSurface()); b.set(CaptureRequest.CONTROL_AE_MODE, 0); b.set(CaptureRequest.SENSOR_SENSITIVITY, 50); b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, Math.min(exposure, 33333333L)); keys(b, w, false); final LinkedBlockingQueue<Integer> q = new LinkedBlockingQueue<>();
        s.setRepeatingRequest(b.build(), new CameraCaptureSession.CaptureCallback() { public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest r, TotalCaptureResult t) { q.add(1); } }, hand); say("decision frame: " + (q.poll(3, TimeUnit.SECONDS) == null ? "no answer" : "there")); s.stopRepeating();
    }

    // ---------------------------------------------------------------- what is kept of a frame

    static final class Pic { final Image i; final long at = SystemClock.elapsedRealtime(); Pic(Image i) { this.i = i; } }
    private String keep(Image i, Way w, String id, int n, long after, Map<Long, TotalCaptureResult> results) {
        long t = SystemClock.elapsedRealtime(); Image.Plane p = i.getPlanes()[0]; int h = i.getHeight(); Raw f = new Raw(p.getBuffer(), i.getWidth(), h, p.getRowStride(), w.format); TotalCaptureResult r = results.get(i.getTimestamp()); for (int k = 0; k < 10 && r == null; k++) { SystemClock.sleep(50); r = results.get(i.getTimestamp()); }
        say("picture " + n + ": " + f.w + "x" + h + ", " + p.getRowStride() + " bytes a row, after " + after + " ms, taken at " + i.getTimestamp() + (r == null ? ", no result" : ", " + r.get(CaptureResult.SENSOR_EXPOSURE_TIME) + " ns ISO " + r.get(CaptureResult.SENSOR_SENSITIVITY) + ", sensor mode " + seamless(r)));
        if (r != null && n == 1) { StringBuilder s = new StringBuilder(); for (CaptureResult.Key<?> k : r.getKeys()) { Object v; try { v = r.get(k); } catch (Throwable e) { v = e; } s.append(k.getName()).append(" = ").append(show(v, 400)).append('\n'); } text(id + "_result.txt", s); }
        int x0 = f.w / 2 - 1024 & ~7, y0 = h / 2 - 1024 & ~7; short[] a = f.square(x0, y0, 2048); String g = n == 1 ? "" : "_" + n;
        if (!Raw.any(a)) { short[] c = f.square(2040, 1528, 1024); boolean corner = Raw.any(c); if (corner && n == 1) put(id + "_x2040_y1528_1024.raw", Raw.bytes(c)); return corner ? "small picture in the corner" : "empty picture"; }
        double[] d = Raw.beside(a, 2048), m = Raw.means(a, 2048); int c = Raw.cell(d); StringBuilder s = new StringBuilder(); for (int k = 0; k < 64; k++) s.append(k % 8 == 0 ? " |" : "").append(' ').append(Math.round(m[k]));
        say(String.format(Locale.US, "differences beside 1: %.1f 2: %.1f 4: %.1f 8: %.1f, below %.1f %.1f %.1f %.1f; noise %.1f; places%s", d[0], d[1], d[2], d[3], d[4], d[5], d[6], d[7], Raw.noise(a, 2048), s));
        if (n == 1 && c > 1 && !whole) {
            whole = true; put(id + "_x" + x0 + "_y" + y0 + "_2048.raw", Raw.bytes(a)); int[] u = {0, f.w / 2 - 512 & ~7, f.w - 1024 & ~7}, v = {0, h / 2 - 512 & ~7, h - 1024 & ~7}; for (int k = 0; k < 9; k++) if (k != 4) put(id + "_x" + u[k % 3] + "_y" + v[k / 3] + "_1024.raw", Raw.bytes(f.square(u[k % 3], v[k / 3], 1024))); put(id + "_places_64x" + (h + 255) / 256 + "x64.f32", f.places());
        } else put(id + g + "_x" + (x0 + 512) + "_y" + (y0 + 512) + "_1024.raw", Raw.bytes(f.square(x0 + 512, y0 + 512, 1024)));
        say("kept in " + (SystemClock.elapsedRealtime() - t) + " ms"); return c == 1 ? "sorted (plain RGGB)" : "CELLS OF " + c + " x " + c;
    }
    static Object seamless(CaptureResult r) { try { return show(r.get(new CaptureResult.Key<>("vcf.parameter.seamlessMode", int[].class)), 40); } catch (Throwable t) { return "not told"; } }
}

package xenius.probe;

import android.content.Context;
import android.graphics.SurfaceTexture;
import android.hardware.camera2.*;
import android.media.Image;
import android.media.ImageReader;
import android.os.Handler;
import android.os.SystemClock;
import android.view.Surface;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

/** A viewfinder, and with a press the same scene in all kinds: 200 MP in cells, 50 MP in cells, 200 MP as vivo sorts them. All from the camera that runs the viewfinder, as it would be in GCam: how long does it take to change over and back? */
final class Photo extends Probe {
    static final int SIZE = 2048;
    volatile boolean take; volatile String want; private volatile TotalCaptureResult last; private CameraCaptureSession finder; private Surface to; private final List<String> result = new ArrayList<>();
    Photo(Context app, Screen screen, String cam) { super(app, screen); want = cam; }
    String title() { return "X96_cells_" + mm(want) + "_"; }
    static String mm(String cam) { return "3".equals(cam) ? "35mm" : "85mm"; }

    public void run() {
        CameraDevice d = null; String cam = null;
        try {
            thread.start(); hand = new Handler(thread.getLooper()); gate.restore(); gate.save(); gate.set(40, 1);
            while (!stop) {
                if (d == null || sick != null || !want.equals(cam)) { if (d != null) close(d); sick = null; d = null; finder = null; cam = want; last = null; screen.step(mm(cam), -1, 0); d = device(cam); finder(d); if (!stop) screen.step(mm(cam), -2, 0); }
                if (take) { take = false; CameraDevice o = d; d = null; try { d = shoot(o, cam); } catch (Throwable t) { say("failed: " + t); result.add("Failed: " + (t instanceof Bad ? t.getMessage() : t.toString())); if (sick == null) d = o; else close(o); } shut(); if (stop) { if (d == null) close(o); break; } screen.done(String.join("\n", result), name, file); } else SystemClock.sleep(50);
            }
        } catch (Throwable t) { say("failed: " + t); if (!stop) screen.done("Failed: " + t, name, null); }
        try { close(d); } catch (Throwable t) { } gate.restore(); thread.quitSafely();
    }

    // ---------------------------------------------------------------- viewfinder

    private volatile long back;
    private void finder(CameraDevice d) throws Exception {
        long t = SystemClock.elapsedRealtime(); SurfaceTexture v = null; for (int n = 0; n < 40 && (v = screen.view()) == null; n++) SystemClock.sleep(50); if (v == null) throw new Bad("no viewfinder"); v.setDefaultBufferSize(1440, 1080); if (to == null) to = new Surface(v);
        List<Surface> l = new ArrayList<>(); l.add(to); finder = session(d, l, null); repeat(d, finder, t, null);
    }
    private void repeat(CameraDevice d, CameraCaptureSession s, final long t, Surface also) throws Exception {
        CaptureRequest.Builder b = d.createCaptureRequest(1); b.addTarget(to); if (also != null) b.addTarget(also); b.set(CaptureRequest.CONTROL_AF_MODE, 4); back = 0;
        s.setRepeatingRequest(b.build(), new CameraCaptureSession.CaptureCallback() { public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest q, TotalCaptureResult r) { last = r; if (back == 0) back = SystemClock.elapsedRealtime() - t; } }, hand);
    }

    // ---------------------------------------------------------------- the press

    /** one kind of frames */
    private static final class Kind { final String name; final int w, h, n, keep, each; int pause; final Way way; Kind pause(int ms) { pause = ms; return this; } final boolean beside; Kind(String name, int w, int h, int n, int each, int keep, Way way, boolean beside) { this.each = each; this.name = name; this.w = w; this.h = h; this.n = n; this.keep = keep; this.way = way; this.beside = beside; } }

    private CameraDevice shoot(CameraDevice d, String cam) throws Exception {
        result.clear(); all.setLength(0); open(); for (int n = 0; n < 60 && (last == null || n < 40 && !ready(last)); n++) SystemClock.sleep(50); TotalCaptureResult r = last; if (r == null) throw new Bad("the viewfinder gives nothing");
        exposure = r.get(CaptureResult.SENSOR_EXPOSURE_TIME); iso = r.get(CaptureResult.SENSOR_SENSITIVITY); focus = r.get(CaptureResult.LENS_FOCUS_DISTANCE); say("200MP Probe 6, " + android.os.Build.MODEL + ", " + android.os.Build.DISPLAY + ", " + mm(cam) + "; viewfinder " + exposure + " ns ISO " + iso + ", focus " + focus + ", state " + r.get(CaptureResult.CONTROL_AF_STATE) + ", exposure state " + r.get(CaptureResult.CONTROL_AE_STATE) + "; " + gate + "; " + free());
        StringBuilder x = new StringBuilder(); for (CaptureResult.Key<?> k : r.getKeys()) { Object v; try { v = r.get(k); } catch (Throwable e) { v = e; } x.append(k.getName()).append(" = ").append(show(v, 400)).append('\n'); } text("viewfinder_result.txt", x);
        if (iso > 800) { exposure = Math.min(100000000L, exposure * iso / 800); iso = 800; } int h = high(cam); Way still = Way.cells(0); still.onSession = false;
        Way fifty = Way.cells("3".equals(cam) ? 3 : 4); fifty.onSession = false;                                          // all like GCam: viewfinder, 12 MP RAW, 200 MP RAW and a small stream in one session, the sensor mode on the still only
        Kind[] kinds = {new Kind("cells", W, h, 3, 3, 3, still, true), new Kind("sorted", W, h, 1, 1, 1, Way.sorted(), false), new Kind("mp50", W / 2, h / 2, 3, 3, 3, fifty, true), new Kind("photos", W, h, 9, 3, 0, still, true).pause(1500), new Kind("six", W, h, 6, 3, 0, still, true).pause(1)};
        for (int n = 0; n < kinds.length && !stop; n++) {
            Kind k = kinds[n]; if (k.name.equals("mp50") && !"3".equals(cam)) continue; screen.step(mm(cam), n + 1, kinds.length); String s; long t = SystemClock.elapsedRealtime();
            try { if (d == null) { d = device(cam); finder(d); SystemClock.sleep(300); } gate.set(40, 1); s = frames(d, k); } catch (Throwable e) { s = e instanceof Bad ? e.getMessage() : e.toString(); }
            if (sick == null && !s.contains("no picture")) try { finder(d); for (int i = 0; i < 40 && back == 0 && sick == null; i++) SystemClock.sleep(50); s += "; viewfinder back after " + back + " ms"; } catch (Throwable e) { sick = "viewfinder: " + e.getMessage(); }
            if (sick != null || s.contains("no picture")) { if (sick != null) s += " (" + sick + ")"; close(d); d = null; }
            s += "; " + (SystemClock.elapsedRealtime() - t) + " ms in all"; say(k.name + ": " + s); result.add(k.name + ": " + s);
        }
        text("result.txt", String.join("\n", result)); if (d == null && !stop) { d = device(cam); finder(d); } return d;
    }
    private static boolean ready(CaptureResult r) { Integer f = r.get(CaptureResult.CONTROL_AF_STATE), e = r.get(CaptureResult.CONTROL_AE_STATE); return (f == null || f == 2 || f == 4 || f == 6) && (e == null || e == 2 || e == 4); }

    private String frames(CameraDevice d, final Kind k) throws Exception {
        final LinkedBlockingQueue<Pic> pictures = new LinkedBlockingQueue<>(); final LinkedBlockingQueue<TotalCaptureResult> results = new LinkedBlockingQueue<>(); final LinkedBlockingQueue<String> lost = new LinkedBlockingQueue<>(); ImageReader y = small(), raw = k.beside ? watch12(ImageReader.newInstance(4080, k.h * W / k.w / 4, 32, 4)) : null, r = ImageReader.newInstance(k.w, k.h, 32, k.each + 1, 0x1000000L); Map<String, byte[]> pieces = new LinkedHashMap<>(); long t0 = SystemClock.elapsedRealtime();
        try {
            r.setOnImageAvailableListener(new ImageReader.OnImageAvailableListener() { public void onImageAvailable(ImageReader r) { try { Image i = r.acquireNextImage(); if (i != null) pictures.add(new Pic(i)); } catch (Throwable t) { lost.add("picture: " + t); } } }, hand);
            List<Surface> l = new ArrayList<>(); if (k.beside) { l.add(to); l.add(raw.getSurface()); } l.add(r.getSurface()); l.add(y.getSurface()); if (finder != null) try { finder.stopRepeating(); } catch (Throwable t) { say("viewfinder: " + t); } finder = null;
            CaptureRequest.Builder p = null; if (!k.beside) { p = d.createCaptureRequest(2); keys(p, k.way, k.way.onSession); } CameraCaptureSession s = session(d, l, p == null ? null : p.build()); long t1 = SystemClock.elapsedRealtime(); if (k.beside) { repeat(d, s, t1, raw.getSurface()); for (int n = 0; n < 40 && back == 0 && sick == null; n++) SystemClock.sleep(50); SystemClock.sleep(300); say("viewfinder in the same session: " + back + " ms"); if (k.keep > 0) small12(d, s, raw, k); s.stopRepeating(); } if (k.way.decide) decide(d, s, y, k.way);
            CaptureRequest.Builder b = d.createCaptureRequest(2); b.addTarget(r.getSurface()); shot(b, k.way);
            long t2 = SystemClock.elapsedRealtime(); CameraCaptureSession.CaptureCallback cb = new CameraCaptureSession.CaptureCallback() {
                public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest q, TotalCaptureResult x) { results.add(x); }
                public void onCaptureFailed(CameraCaptureSession s, CaptureRequest q, CaptureFailure f) { lost.add("camera failed, reason " + f.getReason()); }
                public void onCaptureBufferLost(CameraCaptureSession s, CaptureRequest q, Surface u, long frame) { lost.add("camera lost a picture"); }
            }; send(s, b, k, cb);
            StringBuilder at = new StringBuilder(); String kind = null; long seen = t2; int n = 0; say(k.name + ": session after " + (t1 - t0) + " ms, sent after " + (t2 - t0) + " ms; " + gate + "; " + free());
            long low = mb(), before = low; int sent = k.each; for (int gone = 0; n + gone < k.n; ) {
                if (n + gone >= sent) { sent += k.each; if (k.pause > 0) { long t = SystemClock.elapsedRealtime(); repeat(d, s, t, raw.getSurface()); while (back == 0 && sick == null && SystemClock.elapsedRealtime() - t < 5000) SystemClock.sleep(5); SystemClock.sleep(k.pause); s.stopRepeating(); say("viewfinder in between: first picture after " + back + " ms, stopped after " + (SystemClock.elapsedRealtime() - t)); seen = SystemClock.elapsedRealtime(); } send(s, b, k, cb); } low = Math.min(low, mb());
                Pic i = pictures.poll(20, TimeUnit.MILLISECONDS); for (String x; (x = lost.poll()) != null; ) { say(x); if (x.startsWith("camera lost")) gone++; } if (i == null) { if (stop) throw new Bad("stopped"); if (sick != null || SystemClock.elapsedRealtime() - seen > (n == 0 ? FIRST : NEXT)) break; continue; }
                try { n++; if (k.pause == 0 && n + gone >= sent && n + gone < k.n) { sent += k.each; send(s, b, k, cb); } at.append(n > 1 ? ", " : "").append(i.at - t2); String c = look(i.i, k, n, pieces); seen = SystemClock.elapsedRealtime(); if (kind == null) kind = c; else if (!c.equals(kind)) kind += " / " + c; } finally { i.i.close(); }
            }
            if (kind == null) throw new Bad("no picture, free memory " + before + " -> " + low + " MB"); for (Map.Entry<String, byte[]> e : pieces.entrySet()) put(e.getKey(), e.getValue()); TotalCaptureResult x = results.poll(1, TimeUnit.SECONDS); if (x != null) { say(k.name + ": " + x.get(CaptureResult.SENSOR_EXPOSURE_TIME) + " ns ISO " + x.get(CaptureResult.SENSOR_SENSITIVITY) + ", sensor mode " + seamless(x)); StringBuilder m = new StringBuilder(); for (CaptureResult.Key<?> c : x.getKeys()) { Object v; try { v = x.get(c); } catch (Throwable e) { v = e; } m.append(c.getName()).append(" = ").append(show(v, 400)).append('\n'); } text(k.name + "_result.txt", m); }
            return kind + ", " + n + " of " + k.n + " picture(s) after " + at + " ms, session " + (t1 - t0) + " ms, free memory " + before + " -> " + low + " MB";
        } finally { for (Pic i; (i = pictures.poll()) != null; ) i.i.close(); r.close(); y.close(); if (raw != null) raw.close(); }
    }
    /** GCam meters and shows the 12 MP RAW stream: how is it in this session? One frame with the exposure of the photo */
    private volatile boolean want12; private final LinkedBlockingQueue<String> got12 = new LinkedBlockingQueue<>(); private volatile byte[] piece12;
    private ImageReader watch12(ImageReader r) {
        r.setOnImageAvailableListener(new ImageReader.OnImageAvailableListener() { public void onImageAvailable(ImageReader r) {
            Image i = null; try {
                i = r.acquireLatestImage(); if (i == null || !want12) return; want12 = false; Image.Plane p = i.getPlanes()[0]; Raw f = new Raw(p.getBuffer(), i.getWidth(), i.getHeight(), p.getRowStride(), 32); int[] v = new int[40000]; short[] a = new short[f.w]; double[] m = new double[4]; int n = 0;
                for (int j = 0; j < 100; j++) for (int q = 0; q < 2; q++) { f.row(0, (j * 7159 % (f.h / 2)) * 2 + q, f.w & ~7, a, 0); for (int c = 0; c < 400; c++) m[q * 2 + (c & 1)] += a[c * 10 & ~1 | c & 1] & 0xffff; if (q == 0) for (int c = 0; c < 400; c++) v[n++] = a[c * 10 & ~1 | c & 1] & 0xffff; } java.util.Arrays.sort(v);
                short[] s = f.square(f.w / 2 - 256 & ~7, f.h / 2 - 256 & ~7, 512); piece12 = Raw.bytes(s);
                got12.add(f.w + "x" + f.h + ", " + p.getRowStride() + " bytes a row, taken at " + i.getTimestamp() + "; darkest " + v[40] + ", middle " + v[20000] + ", brightest " + v[39960] + " " + v[39999] + "; means " + Math.round(m[0] / 20000) + " " + Math.round(m[1] / 20000) + " " + Math.round(m[2] / 20000) + " " + Math.round(m[3] / 20000));
            } catch (Throwable t) { got12.add("12 MP: " + t); } finally { if (i != null) i.close(); }
        } }, hand); return r;
    }
    private void small12(CameraDevice d, CameraCaptureSession s, ImageReader raw, Kind k) throws Exception {
        TotalCaptureResult a = last; StringBuilder x = new StringBuilder(); if (a != null) for (CaptureResult.Key<?> c : a.getKeys()) { Object v; try { v = a.get(c); } catch (Throwable e) { v = e; } x.append(c.getName()).append(" = ").append(show(v, 400)).append('\n'); } text(k.name + "_viewfinder_result.txt", x);
        CaptureRequest.Builder b = d.createCaptureRequest(1); b.addTarget(to); b.addTarget(raw.getSurface()); b.set(CaptureRequest.CONTROL_AE_MODE, 0); b.set(CaptureRequest.SENSOR_EXPOSURE_TIME, exposure); b.set(CaptureRequest.SENSOR_SENSITIVITY, iso); if (focus != null) { b.set(CaptureRequest.CONTROL_AF_MODE, 0); b.set(CaptureRequest.LENS_FOCUS_DISTANCE, focus); }
        final LinkedBlockingQueue<TotalCaptureResult> q = new LinkedBlockingQueue<>(); s.setRepeatingRequest(b.build(), new CameraCaptureSession.CaptureCallback() { public void onCaptureCompleted(CameraCaptureSession s, CaptureRequest r, TotalCaptureResult t) { q.add(t); } }, hand);
        TotalCaptureResult r = null; for (int n = 0; n < 8 && (r = q.poll(1, TimeUnit.SECONDS)) != null; n++) { } SystemClock.sleep(150); got12.clear(); want12 = true; String g = got12.poll(2, TimeUnit.SECONDS); say("12 MP RAW beside it, " + (r == null ? "no result" : r.get(CaptureResult.SENSOR_EXPOSURE_TIME) + " ns ISO " + r.get(CaptureResult.SENSOR_SENSITIVITY) + ", white " + r.get(CaptureResult.SENSOR_DYNAMIC_WHITE_LEVEL) + ", mode " + seamless(r)) + ": " + (g == null ? "nothing came" : g)); if (piece12 != null) put("small_" + k.name + "_512.bin", piece12); piece12 = null;
    }
    private void send(CameraCaptureSession s, CaptureRequest.Builder b, Kind k, CameraCaptureSession.CaptureCallback cb) throws Exception { List<CaptureRequest> q = new ArrayList<>(); for (int n = 0; n < k.each; n++) { if (k.way.ids) ids(b); q.add(b.build()); } s.captureBurst(q, cb, hand); }
    private static long mb() { try { return Long.parseLong(free().split(" ")[0]); } catch (Throwable t) { return 0; } }

    /** fast: only copies; the file is written when all pictures are there */
    private String look(Image i, Kind k, int n, Map<String, byte[]> pieces) {
        Image.Plane p = i.getPlanes()[0]; Raw f = new Raw(p.getBuffer(), i.getWidth(), i.getHeight(), p.getRowStride(), 32); int s = SIZE * k.w / W; int[] cx = {50, 27, 75}, cy = {50, 30, 70}; String c = null;
        for (int j = 0; j < 3; j++) {
            if (j > 0 && n > 1) break; int part = W / k.w, x = (W * cx[j] / 100 - SIZE / 2 & ~15) / part, y = (f.h * part * cy[j] / 100 - SIZE / 2 & ~15) / part; short[] a = f.square(x, y, s); if (j == 0) { if (!Raw.any(a)) return "nothing in the picture"; double[] m = Raw.beside(a, s); int e = Raw.cell(m); c = e == 1 ? "sorted" : "CELLS OF " + e + " x " + e; say(String.format(Locale.US, "%s %d: %dx%d, taken at %d, beside %.1f %.1f %.1f %.1f, noise %.1f", k.name, n, f.w, f.h, i.getTimestamp(), m[0], m[1], m[2], m[3], Raw.noise(a, s))); }
            if (n <= k.keep) pieces.put(k.name + "_" + n + "_x" + x + "_y" + y + "_" + s + ".raw", Raw.bytes(a));
        }
        return c;
    }
}

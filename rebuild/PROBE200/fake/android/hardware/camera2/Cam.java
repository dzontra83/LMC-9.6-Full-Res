package android.hardware.camera2; 
/** a camera to try the test app with: what each way does is told by a name */
public final class Cam {
    public static final java.util.List<String> errors = java.util.Collections.synchronizedList(new java.util.ArrayList<>()); public static final java.util.List<android.media.ImageReader> readers = java.util.Collections.synchronizedList(new java.util.ArrayList<>()); public static final java.util.List<Object[]> shots = java.util.Collections.synchronizedList(new java.util.ArrayList<>());
    public interface What { String of(int n, String cam, CaptureRequest session, CaptureRequest still); } public static What what; public static int opened, failOpen, live, n; static volatile Dev cur; public static boolean live() { return cur != null; }
    static void open(String id, CameraDevice.StateCallback c, android.os.Handler h) throws CameraAccessException {
        if (cur != null) errors.add("opened twice"); if (android.hardware.vivocamera.VivoCameraManager.m.get(40) != 1 && what.of(0, id, null, null).equals("strict")) errors.add("opened without key 40"); if (failOpen > 0) { failOpen--; if (failOpen % 2 == 0) throw new CameraAccessException("in use"); h.later(() -> c.onError(new Dev(id, c, h), 2), 20); return; }
        opened++; Dev d = new Dev(id, c, h); cur = d; h.later(() -> { android.hardware.vivocamera.VivoCameraManager.m.put(33, 1); c.onOpened(d); }, 30);
    }
    static final class Dev extends CameraDevice { Ses now;
        final String id; final StateCallback c; final android.os.Handler h; boolean closed, slow; Dev(String id, StateCallback c, android.os.Handler h) { this.id = id; this.c = c; this.h = h; }
        public CaptureRequest.Builder createCaptureRequest(int t) { if (closed) throw new IllegalStateException("CameraDevice was already closed"); return new CaptureRequest.Builder(t); }
        public void close() { if (closed) return; if (slow) android.os.SystemClock.sleep(300); closed = true; if (cur == this) cur = null; }
        public void createCaptureSession(android.hardware.camera2.params.SessionConfiguration f) {
            boolean big = f.l.stream().anyMatch(o -> o.s.reader != null && o.s.reader.w >= 8160); Ses s = new Ses(this, f); if (now != null) { now.rep = false; now.over = true; } now = s; if (big) { n++; s.no = n; }
            h.later(() -> f.e.execute(() -> { if (big && "refused".equals(what.of(s.no, id, f.q, null))) f.c.onConfigureFailed(s); else if (big && "silent".equals(what.of(s.no, id, f.q, null))) return; else f.c.onConfigured(s); }), 20);
        }
    }
    static final class Ses extends CameraCaptureSession {
        final Dev d; final android.hardware.camera2.params.SessionConfiguration f; int no; volatile boolean rep, over; Ses(Dev d, android.hardware.camera2.params.SessionConfiguration f) { this.d = d; this.f = f; }
        public void close() {} public void stopRepeating() { rep = false; }
        TotalCaptureResult result(CaptureRequest q, long ts) { TotalCaptureResult r = new TotalCaptureResult(); r.m.put("android.sensor.exposureTime", q.m.getOrDefault("android.sensor.exposureTime", 12000000L)); r.m.put("android.sensor.sensitivity", q.m.getOrDefault("android.sensor.sensitivity", 1600)); r.m.put("android.sensor.timestamp", ts); r.m.put("android.lens.focusDistance", 1.5f); r.m.put("android.control.afState", 2); r.m.put("android.control.aeState", 2); r.m.put("vcf.parameter.seamlessMode", new int[] {768}); return r; }
        public int setRepeatingRequest(CaptureRequest q, CaptureCallback c, android.os.Handler h) { if (over) throw new IllegalStateException("Session has been closed"); rep = true; run(q, c, h); return 1; } void run(CaptureRequest q, CaptureCallback c, android.os.Handler h) { h.later(() -> { if (!rep || d.closed) return; long ts = System.nanoTime(); c.onCaptureCompleted(this, q, result(q, ts)); for (android.view.Surface u : q.to) if (u.reader != null && u.reader.w == 4080) { android.media.ImageReader r = u.reader; if (!r.closed && r.q.size() < 2) { r.q.add(new Pic(r, ts, "sorted")); r.hd.post(() -> { if (!r.closed) r.l.onImageAvailable(r); }); } } run(q, c, h); }, 15); }
        public int captureBurst(java.util.List<CaptureRequest> l, CaptureCallback c, android.os.Handler h) {
            if (d.closed || over) throw new IllegalStateException("CameraDevice was already closed"); if (rep) errors.add("still while it repeats"); String w = what.of(no, d.id, f.q, l.get(0)); shots.add(new Object[] {no, d.id, f.q, l, f.l.size(), new java.util.TreeMap<>(android.hardware.vivocamera.VivoCameraManager.m)});
            if (w.equals("crash") || w.equals("4") && l.size() > 3) { android.hardware.vivocamera.VivoCameraManager.m.put(40, 0); h.later(() -> d.c.onDisconnected(d), 60); return 1; } if (w.equals("nothing")) { d.slow = true; return 1; } if (w.equals("error")) { h.later(() -> d.c.onError(d, 4), 60); return 1; } if (w.equals("failed")) { for (CaptureRequest q : l) h.later(() -> c.onCaptureFailed(this, q, new CaptureFailure()), 30); return 1; }
            for (int i = 0; i < l.size(); i++) { CaptureRequest q = l.get(i); final int k = i; h.later(() -> { if (d.closed) return; if (w.equals("lost first") && k == 0) { c.onCaptureBufferLost(this, q, q.to.get(0), 0); return; } long ts = System.nanoTime(); c.onCaptureCompleted(this, q, result(q, ts)); android.media.ImageReader r = q.to.get(0).reader; if (q.to.size() != 1 || r.w < 8160) errors.add("wrong targets"); if (r.closed) return; Pic p = new Pic(r, ts, w.equals("empty first") ? k == 0 ? "empty" : "4" : w.equals("lost first") ? "4" : w); r.q.add(p); r.hd.post(() -> { if (r.closed) p.drop(); else r.l.onImageAvailable(r); }); }, 60 + 40 * i); }
            return 1;
        }
    }
    static java.nio.ByteBuffer room; static String filled = ""; static int fw, fs;
    /** one buffer for all, painted again only when something else is wanted */
    static synchronized java.nio.ByteBuffer paint(int w, int h, int f, String what) {
        int st = f == 37 ? w / 4 * 5 : 2 * w; String key = w + "x" + h + " " + f + " " + what; if (room == null) room = java.nio.ByteBuffer.allocateDirect(2 * 16320 * 12288); if (key.equals(filled)) return room; filled = key; room.clear(); java.util.Random rnd = new java.util.Random(1); int c = what.equals("sorted") || what.equals("corner") ? 1 : what.equals("empty") ? 0 : Integer.parseInt(what); byte[] line = new byte[st]; int[] v = new int[w];
        for (int y = 0; y < h; y++) { for (int x = 0; x < w; x++) { if (c == 0 || what.equals("corner") && (x >= 4080 || y >= 3072)) { v[x] = 0; continue; } int a = y / c & 1, b = x / c & 1; v[x] = (a + b == 0 ? 180 : a + b == 1 ? 300 : 140) + ((x * 31 + y * 17) * 7919 >> 5 & 15); }
            if (f == 37) for (int x = 0, i = 0; x < w; x += 4, i += 5) { int low = 0; for (int j = 0; j < 4; j++) { line[i + j] = (byte) (v[x + j] >> 2); low |= (v[x + j] & 3) << 2 * j; } line[i + 4] = (byte) low; } else for (int x = 0; x < w; x++) { line[2 * x] = (byte) v[x]; line[2 * x + 1] = (byte) (v[x] >> 8); }
            room.position(y * st); room.put(line); }
        room.clear(); return room;
    }
    static final class Pic extends android.media.Image {
        final android.media.ImageReader r; final long ts; final String what; boolean closed; Pic(android.media.ImageReader r, long ts, String what) { this.r = r; this.ts = ts; this.what = what; } void drop() {}
        public int getWidth() { return r.w; } public int getHeight() { return r.h; } public long getTimestamp() { return ts; } public void close() { if (closed) errors.add("picture closed twice"); closed = true; r.done(); }
        public Plane[] getPlanes() { return new Plane[] {new Plane() { public java.nio.ByteBuffer getBuffer() { return paint(r.w, r.h, r.f, what); } public int getRowStride() { return r.f == 37 ? r.w / 4 * 5 : 2 * r.w; } }}; }
    }
}

import android.hardware.camera2.*; import android.media.Image; import java.io.*; import java.lang.reflect.*; import java.nio.*; import java.nio.file.*; import java.util.*; import java.util.zip.*;
/** X96_511, the test of the camera: which cells a frame has, the mean of each place of an 8 x 8 cell, what lies in the file is what was in the frame */
public class Raw512 {
    static final int W = 16320, H = 12256, RS = 2 * W; static int bad; static void check(boolean ok, String s) { bad += ok ? 0 : 1; System.out.println((ok ? "ok    " : "WRONG ") + s); }
    static float[] g = new float[1 << 20]; static double[] gain = new double[64];
    /** a scene with edges and texture, colour cells of n x n, every place of an 8 x 8 cell a little different, noise */
    static void frame(ByteBuffer b, int n) {
        int k = 1; short[] row = new short[W]; double[] c = {.42, 1, .64};
        for (int y = 0; y < H; y++) { for (int x = 0; x < W; x++) { int p = y / n & 1, q = x / n & 1, i = p == 0 ? q == 0 ? 0 : 1 : q == 0 ? 1 : 2; double l = (180 + 120 * Math.sin(x / 900.0) * Math.cos(y / 700.0) + ((x / 37 + y / 53 & 3) == 0 ? 60 : 0)) * c[i] * (1 + gain[(y & 7) * 8 + (x & 7)]); row[x] = (short) Math.max(0, Math.min(1023, Math.round(64 + l + .5 * Math.sqrt(l) * g[(k = k * 1103515245 + 12345) >>> 12]))); } b.position(y * RS); b.asShortBuffer().put(row); }
        b.position(0);
    }
    static Object get(Object o, String n) throws Exception { Field f = X96Raw512.class.getDeclaredField(n); f.setAccessible(true); return f.get(o); }
    static void set(Object o, String n, Object v) throws Exception { Field f = X96Raw512.class.getDeclaredField(n); f.setAccessible(true); f.set(o, v); }
    public static void main(String[] a) throws Exception {
        Random r = new Random(9); for (int i = 0; i < g.length; i++) g[i] = (float) r.nextGaussian(); for (int i = 0; i < 64; i++) gain[i] = .05 * (r.nextDouble() - .5);
        final ByteBuffer b = ByteBuffer.allocateDirect(RS * H).order(ByteOrder.LITTLE_ENDIAN); final int[] open = {0};
        class Pic extends Image { public int getWidth() { return W; } public int getHeight() { return H; } public long getTimestamp() { return 5; } public void close() { open[0]--; } public Plane[] getPlanes() { return new Plane[] {new Plane() { public ByteBuffer getBuffer() { return b.duplicate(); } public int getRowStride() { return RS; } }}; } }
        X96Big508.Shot x = new X96Big508.Shot(); x.cam = "3"; x.et = 2400000; x.iso = 50; x.light = 2; x.s = new CameraCaptureSession() { public CameraDevice getDevice() { return null; } public int capture(CaptureRequest q, CaptureCallback c, android.os.Handler h) { return 0; } public int captureBurst(List<CaptureRequest> l, CaptureCallback c, android.os.Handler h) { return 0; } public int setRepeatingRequest(CaptureRequest q, CaptureCallback c, android.os.Handler h) { return 0; } public void stopRepeating() {} public void close() {} };
        X96Raw512 t = new X96Raw512(x);
        int[] cells = {1, 1, 4, 2};
        for (int n = 0; n < 3; n++) {
            frame(b, cells[n]); double[] d = X96Raw512.beside(b, RS, H); check(X96Raw512.cell(d) == cells[n], "cells of " + cells[n] + " x " + cells[n] + " told from the pixels beside each other: " + X96Raw512.cell(d) + " " + String.format(Locale.US, "%.0f %.0f %.0f %.0f", d[0], d[1], d[2], d[3]));
            long s = System.nanoTime(); byte[] m = X96Raw512.places(b, RS, H); s = (System.nanoTime() - s) / 1000000; FloatBuffer f = ByteBuffer.wrap(m).order(ByteOrder.LITTLE_ENDIAN).asFloatBuffer(); double far = 0, off = 0; boolean ok = m.length == 48 * 64 * 64 * 4;
            for (int[] q : new int[][] {{0, 0}, {20, 31}, {47, 63}}) for (int i = 0; i < 64; i++) { long u = 0; int z = 0; for (int y = q[0] * 256 + i / 8; y < Math.min(H, q[0] * 256 + 256); y += 8) for (int c = q[1] * 256 + i % 8; c < Math.min(W, q[1] * 256 + 256); c += 8, z++) u += b.getShort(y * RS + 2 * c); off = Math.max(off, Math.abs(f.get((q[0] * 64 + q[1]) * 64 + i) - (double) u / z)); }
            check(ok && off < .01, "   mean of each place of an 8 x 8 cell, " + m.length / 1024 + " KB in " + s + " ms, off by " + String.format(Locale.US, "%.4f", off));
            open[0]++; set(t, "n", n); set(t, "left", 1); set(t, "nth", 0); set(t, "sent", X96Big508.now() - 4000); set(t, "got", X96Big508.now()); set(t, "pic", new Pic()); Method q = X96Raw512.class.getDeclaredMethod("store"); q.setAccessible(true); s = System.nanoTime(); q.invoke(t); check(open[0] == 0 && (Integer) get(t, "n") == (n < 2 ? n + 1 : n), "   kept in " + (System.nanoTime() - s) / 1000000 + " ms, the picture is closed, the next one can come");
        }
        t.shut(); t.shut(); File f = (File) get(t, "file"); check(f != null && f.length() > 1000000, "the file: " + f + ", " + f.length() / 1048576 + " MB"); Map<String, byte[]> m = new LinkedHashMap<>();
        try (ZipFile z = new ZipFile(f)) { for (Enumeration<? extends ZipEntry> e = z.entries(); e.hasMoreElements(); ) { ZipEntry q = e.nextElement(); m.put(q.getName(), z.getInputStream(q).readAllBytes()); } }
        int[] want = {9, 1, 9}; String[] w = {"1_now", "2_small+mode", "3_bare+mode"}; for (int n = 0; n < 3; n++) { int c = 0; for (String k : m.keySet()) if (k.startsWith(w[n] + "_x")) c++; check(c == want[n] && m.containsKey(w[n] + "_places_64x48x64.f32") == (n != 1), "   " + w[n] + ": " + c + " pieces"); }
        boolean same = true; int k = 0; for (Map.Entry<String, byte[]> e : m.entrySet()) if (e.getKey().startsWith("3_bare+mode_x")) { String[] q = e.getKey().split("[_x.]+"); int x0 = Integer.parseInt(q[2]), y0 = Integer.parseInt(q[3].substring(1)), s = Integer.parseInt(q[4]); same &= e.getValue().length == 2 * s * s && x0 % 8 == 0 && y0 % 8 == 0; for (int y = 0; y < s; y += 17) for (int i = 0; i < s; i += 13, k++) same &= (e.getValue()[2 * (y * s + i)] & 255 | (e.getValue()[2 * (y * s + i) + 1] & 255) << 8) == b.getShort((y0 + y) * RS + 2 * (x0 + i)); }
        check(same && k > 50000, "   what lies in it is what was in the frame (" + k + " pixels compared)"); String s = new String(m.get("info.txt"), "UTF-8"); check(s.contains("CELLS OF 4 x 4") && s.contains("colours in order") && s.contains("4800000 ns ISO 50"), "   the words are in it"); System.out.print(s.replaceAll("(?m)^", "        ")); f.delete();
        System.out.println(bad == 0 ? "ALL OK" : bad + " WRONG"); System.exit(bad);
    }
}

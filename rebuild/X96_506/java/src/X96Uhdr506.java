import java.io.File;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;

/**
 * X96_506: a photo with a LUT stays an Ultra HDR photo. GCam writes such a photo as a JPEG with a second small JPEG behind it, the gain map (how much brighter every place may shine on an HDR screen), and two notes in front
 * that tell where it is: XMP ("Container") and MPF. LMC's LUT step reads the picture, puts the LUT on it and writes a new JPEG: map and notes were gone. Here they are put into the new file, right before it takes the place of the
 * photo: the map byte for byte, the XMP as it is (GCam's report in it stays too), the MPF with the new places. The map says "times", so it fits the picture with the LUT as well.
 * The new file is changed in place, the photo itself is still there under its name until LMC renames it: whatever happens, no photo is lost. Nothing is done without a map, when the picture has another size (a frame of the
 * watermark) or when the file is not built as expected. Off: x96_lutuhdr506_off.txt
 */
public final class X96Uhdr506 {
    private X96Uhdr506() {}
    static final String OFF = "x96_lutuhdr506_off.txt";
    private static final byte[] XMP = "http://ns.adobe.com/xap/1.0/\0".getBytes(StandardCharsets.ISO_8859_1), MORE = "http://ns.adobe.com/xmp/extension/\0".getBytes(StandardCharsets.ISO_8859_1), MPF = "MPF\0".getBytes(StandardCharsets.ISO_8859_1);

    /** the part of a JPEG in front of the picture data */
    private static final class Head { final List<byte[]> xmp = new ArrayList<>(); byte[] mpf; long mpfAt; long pictureAt; int size; String note = ""; }

    /** LutHelper.applyLutToFile, the new file is finished: photo = as GCam saved it, lut = the new one that takes its place next */
    public static void keep(File photo, File lut) {
        try {
            if (photo == null || lut == null || acquire.flag154(OFF)) return; long t = System.nanoTime(); String s = put(photo, lut);
            if (s != null) acquire.lg("X96_506 " + photo.getName() + ": " + s + ", " + (System.nanoTime() - t) / 1000000 + " ms (off: " + OFF + ")");
        } catch (Broken e) { throw new IllegalStateException(e.getMessage()); }                     // the new file is half written: LMC's step fails, the photo stays, 495 tries again
        catch (Throwable e) { acquire.lg("X96_506 " + photo.getName() + ": LUT photo without UHDR: " + e); }
    }
    private static final class Broken extends RuntimeException { Broken(String s) { super(s); } }

    /** null: not an Ultra HDR photo; else what was done */
    static String put(File photo, File lut) throws IOException {
        byte[] map, front; Head h, n; int inMpf = 0; long was;
        try (RandomAccessFile f = new RandomAccessFile(photo, "r")) {
            h = head(f); if (h.mpf == null || !h.note.contains("hdrgm:Version") || !h.note.contains("\"GainMap\"")) return null;
            ByteBuffer b = ByteBuffer.wrap(h.mpf); int o = 8, e = entries(b, o); if (e < 0) return "LUT photo without UHDR, the photo's MPF is not as expected";
            long size = b.getInt(e + 16 + 4) & 0xffffffffL, at = h.mpfAt + o + (b.getInt(e + 16 + 8) & 0xffffffffL);
            if (size < 100 || size > 30000000 || at <= h.pictureAt || at + size > f.length() || !h.note.contains("\"" + size + "\"")) return "LUT photo without UHDR, no gain map where the photo says (" + at + ", " + size + " bytes)";
            map = new byte[(int) size]; f.seek(at); f.readFully(map); if (map[0] != -1 || map[1] != -40 || map[map.length - 2] != -1 || map[map.length - 1] != -39) return "LUT photo without UHDR, that is no gain map";
        }
        try (RandomAccessFile f = new RandomAccessFile(lut, "rw")) {
            n = head(f); was = f.length(); if (n.size != h.size) return "LUT photo without UHDR, other picture size (watermark frame?)"; if (n.mpf != null || n.note.contains("hdrgm:")) return "LUT photo has its own gain map";
            f.seek(was - 2); if (f.read() != 255 || f.read() != 0xd9) return "LUT photo without UHDR, the new file has no end";
            int len = h.mpf.length; for (byte[] x : h.xmp) len += x.length; ByteBuffer b = ByteBuffer.allocate(len); for (byte[] x : h.xmp) b.put(x); int m = b.position(); b.put(h.mpf); front = b.array();
            long first = was + len, tiff = n.pictureAt + m + 8; ByteBuffer q = ByteBuffer.wrap(front, m, h.mpf.length).slice(); int e = entries(q, 8); if (first + map.length > Integer.MAX_VALUE) return "LUT photo without UHDR, too large";
            q.putInt(e + 4, (int) first); q.putInt(e + 16 + 8, (int) (first - tiff));
            // the map first: if there is no room for it, the file goes back to what it was
            try { f.setLength(first + map.length); f.seek(first); f.write(map); } catch (IOException x) { f.setLength(was); throw x; }
            try {
                byte[] buf = new byte[1 << 20]; for (long to = was; to > n.pictureAt; ) { int k = (int) Math.min(buf.length, to - n.pictureAt); to -= k; f.seek(to); f.readFully(buf, 0, k); f.seek(to + len); f.write(buf, 0, k); }       // the picture data move back, last part first
                f.seek(n.pictureAt); f.write(front);
            } catch (Throwable x) { throw new Broken("X96_506 UHDR not written: " + x); }
        }
        return "LUT photo keeps its UHDR, gain map " + map.length / 1000 + " kB";
    }

    /** where the two pictures are listed in an MPF part (its TIFF starts at o); -1: not as expected. Sets the byte order */
    private static int entries(ByteBuffer b, int o) {
        int n = b.capacity(); if (n < o + 10) return -1; b.order(b.get(o) == 'I' ? ByteOrder.LITTLE_ENDIAN : ByteOrder.BIG_ENDIAN); int d = o + b.getInt(o + 4); if (d < o + 8 || d + 2 > n) return -1; int k = b.getShort(d), two = -1, at = -1;
        for (int i = 0; i < k && d + 14 + 12 * i <= n; i++) { int p = d + 2 + 12 * i, tag = b.getShort(p) & 0xffff; if (tag == 0xb001) two = b.getInt(p + 8); if (tag == 0xb002 && b.getInt(p + 4) == 32) at = o + b.getInt(p + 8); }
        return two == 2 && at > o && at + 32 <= n ? at : -1;
    }

    private static boolean starts(byte[] s, byte[] w) { if (s.length < 4 + w.length) return false; for (int i = 0; i < w.length; i++) if (s[4 + i] != w[i]) return false; return true; }

    private static Head head(RandomAccessFile f) throws IOException {
        Head h = new Head(); f.seek(0); if (f.read() != 255 || f.read() != 0xd8) throw new IOException("no JPEG"); long p = 2; long end = f.length();
        while (true) {
            f.seek(p); if (f.read() != 255) throw new IOException("part at " + p); int m = f.read(), n = f.readUnsignedShort(); if (m < 0xc0 || n < 2 || p + 2 + n > end) throw new IOException("part " + m + " at " + p);
            boolean app = m >= 0xe0 && m <= 0xef || m == 0xfe; if (!app && h.pictureAt == 0) h.pictureAt = p;                  // the first one that is not a note
            if (m == 0xc0 || m == 0xc1 || m == 0xc2) { f.read(); h.size = f.readInt(); return h; }                                // height and width
            if (m == 0xda) throw new IOException("no size");
            if (m == 0xe1 || m == 0xe2) {
                byte[] s = new byte[2 + n]; f.seek(p); f.readFully(s);
                if (starts(s, XMP)) { h.xmp.add(s); h.note += new String(s, StandardCharsets.ISO_8859_1); } else if (starts(s, MORE)) h.xmp.add(s); else if (starts(s, MPF)) { h.mpf = s; h.mpfAt = p; }
            }
            p += 2 + n;
        }
    }
}

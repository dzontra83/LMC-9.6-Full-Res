import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.RandomAccessFile;
import java.util.zip.GZIPInputStream;

/**
 * X96_501, log only: the LUT step writes a new JPEG, and GCam's own report, which every photo carries, does not get into it. What it says about the merge goes into the log before that: one line.
 * The report: extended XMP, HdrPlusMakernote, base64, "HDRP" and a version byte, 64 bit words mixed with a number sequence, gzip.
 */
final class X96Report501 {
    private X96Report501() {}

    static void say(String path) {
        try {
            if (acquire.lvl225() == 0) return;
            File f = new File(path); String s = text(f); if (s == null) return;
            acquire.lg("X96_501 GCam's report of " + f.getName() + ": " + after(s, "Merge frame count: ") + " frames, average merge factor " + after(s, "Average merge factor: ") + ", SNR of the reference " + after(s, "Base frame SNR: ") + ", merged " + after(s, "Merged frame SNR (estimate): ")
                    + ", noise at the end " + after(s, "Noise model at FinishRaw: "));
        } catch (Throwable t) { acquire.lg("X96_501 GCam's report: " + t); }
    }

    /** the rest of the line after the last k; it is about the photo itself, those before it about the small first one */
    private static String after(String s, String k) { int i = s.lastIndexOf(k); if (i < 0) return "?"; i += k.length(); int j = s.indexOf('\n', i); return s.substring(i, j < 0 || j > i + 120 ? Math.min(s.length(), i + 120) : j).trim(); }

    /** null: the photo has none */
    static String text(File f) throws java.io.IOException {
        byte[] b; try (RandomAccessFile r = new RandomAccessFile(f, "r")) { b = new byte[(int) Math.min(r.length(), 1 << 20)]; r.readFully(b); }
        ByteArrayOutputStream x = new ByteArrayOutputStream(); final String ID = "http://ns.adobe.com/xmp/extension/";
        for (int p = 2; p + 4 < b.length && (b[p] & 255) == 255 && (b[p + 1] & 255) != 0xda; ) {
            int n = (b[p + 2] & 255) << 8 | b[p + 3] & 255; if (n < 2 || p + 2 + n > b.length) break;
            if ((b[p + 1] & 255) == 0xe1 && n > 2 + 75 && new String(b, p + 4, ID.length(), "ISO-8859-1").equals(ID)) x.write(b, p + 4 + 75, n - 2 - 75); p += 2 + n;
        }
        String s = x.toString("ISO-8859-1"), k = "HdrPlusMakernote=\""; int i = s.indexOf(k); if (i < 0) return null; i += k.length(); int j = s.indexOf('"', i); if (j < 0) return null;
        byte[] d = java.util.Base64.getMimeDecoder().decode(s.substring(i, j)); long key = 0x2515606b4a7791cdL;
        for (int o = 5; o < d.length; o += 8) { key ^= key >>> 12; key ^= key << 25; key ^= key >>> 27; key *= 0x2545F4914F6CDD1DL; for (int c = 0; c < 8 && o + c < d.length; c++) d[o + c] ^= (byte) (key >>> 8 * c); }
        ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] q = new byte[16384];
        try (GZIPInputStream z = new GZIPInputStream(new ByteArrayInputStream(d, 5, d.length - 5))) { for (int n; (n = z.read(q)) > 0; ) o.write(q, 0, n); } catch (java.io.EOFException e) { /* what came is enough */ }
        return o.toString("ISO-8859-1");
    }
}

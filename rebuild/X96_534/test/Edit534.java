import java.io.*;
/** X96Look533.edit, what the still between two lenses gets: java Edit534 PICTURE OUT, seven numbers a run */
public class Edit534 { public static void main(String[] a) throws Exception { byte[] p = new FileInputStream(a[0]).readAllBytes(), o = new byte[p.length]; OutputStream f = new BufferedOutputStream(new FileOutputStream(a[1])); float[] c = new float[3];
    for (int k = 2; k + 6 < a.length; k += 7) { int[] v = new int[7]; for (int i = 0; i < 7; i++) v[i] = Integer.parseInt(a[k + i]); float[] r = X96Look533.tone(v); for (int i = 0; i < p.length; i += 3) { for (int j = 0; j < 3; j++) c[j] = (p[i + j] & 255) / 255f; X96Look533.edit(c, v, r); for (int j = 0; j < 3; j++) o[i + j] = (byte) (int) (c[j] * 255 + .5f); } f.write(o); } f.close(); } }

package com.google.googlex.gcam;
/** test stub: one map, somewhere in memory; counts what is made and deleted, may fail */
public class GcamModuleJNI {
    public static long map, data; public static int w, h, xs, ys, c, made, gone; public static boolean fail;
    public static long ShotMetadata_hdr_gain_map_get(long a, ShotMetadata b) { return a == 77 ? map : 0; }
    public static long InterleavedImageU8_write_view(long a, InterleavedImageU8 b) { made++; return a + 1; }
    public static long InterleavedWriteViewU8_read_view(long a, InterleavedWriteViewU8 b) { made++; return a + 1; }
    static void at(long a) { if (a != map + 2) throw new Error("wrong view"); }
    public static long InterleavedReadViewU8_data(long a, InterleavedReadViewU8 b) { at(a); return data; }
    public static int InterleavedReadViewU8_width(long a, InterleavedReadViewU8 b) { at(a); return w; }
    public static int InterleavedReadViewU8_height(long a, InterleavedReadViewU8 b) { at(a); return h; }
    public static int InterleavedReadViewU8_channels(long a, InterleavedReadViewU8 b) { at(a); return c; }
    public static int InterleavedReadViewU8_x_stride(long a, InterleavedReadViewU8 b) { at(a); if (fail) throw new RuntimeException("test"); return xs; }
    public static int InterleavedReadViewU8_y_stride(long a, InterleavedReadViewU8 b) { at(a); return ys; }
    public static int InterleavedReadViewU8_c_stride(long a, InterleavedReadViewU8 b) { at(a); return 1; }
    public static void delete_InterleavedReadViewU8(long a) { at(a); gone++; }
    public static void delete_InterleavedWriteViewU8(long a) { if (a != map + 1) throw new Error("wrong view"); gone++; }
}

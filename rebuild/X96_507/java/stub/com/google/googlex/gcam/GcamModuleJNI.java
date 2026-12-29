package com.google.googlex.gcam;
/** stub */ public class GcamModuleJNI {
    public static final native long ShotMetadata_hdr_gain_map_get(long a, ShotMetadata b);
    public static final native long InterleavedImageU8_write_view(long a, InterleavedImageU8 b);
    public static final native long InterleavedWriteViewU8_read_view(long a, InterleavedWriteViewU8 b);
    public static final native long InterleavedReadViewU8_data(long a, InterleavedReadViewU8 b);
    public static final native int InterleavedReadViewU8_width(long a, InterleavedReadViewU8 b);
    public static final native int InterleavedReadViewU8_height(long a, InterleavedReadViewU8 b);
    public static final native int InterleavedReadViewU8_channels(long a, InterleavedReadViewU8 b);
    public static final native int InterleavedReadViewU8_x_stride(long a, InterleavedReadViewU8 b);
    public static final native int InterleavedReadViewU8_y_stride(long a, InterleavedReadViewU8 b);
    public static final native int InterleavedReadViewU8_c_stride(long a, InterleavedReadViewU8 b);
    public static final native void delete_InterleavedReadViewU8(long a);
    public static final native void delete_InterleavedWriteViewU8(long a);
}

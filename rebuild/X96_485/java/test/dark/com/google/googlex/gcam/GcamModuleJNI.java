package com.google.googlex.gcam;
public class GcamModuleJNI { public static volatile boolean kept; public static void ShotParams_base_frame_override_index_set(long a, ShotParams p, int i) { if (a != p.a) throw new IllegalStateException("SIGSEGV"); if (i >= 0 || !kept) ShotParams.memory.put(a, i); } }

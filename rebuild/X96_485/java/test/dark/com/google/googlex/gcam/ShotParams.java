package com.google.googlex.gcam;
/** GCam's settings of a photo: "no choice" from the start */
public class ShotParams { public static final java.util.Map<Long, Integer> memory = new java.util.concurrent.ConcurrentHashMap<>(); private static final java.util.concurrent.atomic.AtomicLong next = new java.util.concurrent.atomic.AtomicLong(0x7000001000L); public long a = next.getAndAdd(0x200); { memory.put(a, -1); } }

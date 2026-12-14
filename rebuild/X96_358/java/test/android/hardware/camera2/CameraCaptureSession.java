package android.hardware.camera2; public class CameraCaptureSession { public static class CaptureCallback { } public int sent; public java.util.List last;
  public int captureBurst(java.util.List l, CaptureCallback c, android.os.Handler h) { sent++; last = l; return 1; } }

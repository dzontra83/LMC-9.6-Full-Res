package android.hardware.camera2; public abstract class CameraDevice implements AutoCloseable { public abstract String getId(); public abstract void close();
  public abstract CaptureRequest.Builder createCaptureRequest(int t) throws CameraAccessException; public void createCaptureSession(android.hardware.camera2.params.SessionConfiguration c) throws CameraAccessException { } }

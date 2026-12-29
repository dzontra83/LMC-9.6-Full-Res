package android.hardware.camera2; 
public abstract class CameraDevice implements AutoCloseable { public abstract CaptureRequest.Builder createCaptureRequest(int t) throws CameraAccessException; public void createCaptureSession(android.hardware.camera2.params.SessionConfiguration c) throws CameraAccessException {} public abstract void close();
    public abstract static class StateCallback { public abstract void onOpened(CameraDevice d); public abstract void onDisconnected(CameraDevice d); public abstract void onError(CameraDevice d, int e); } }

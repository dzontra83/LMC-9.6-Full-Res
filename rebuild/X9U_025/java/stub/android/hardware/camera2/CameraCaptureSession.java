package android.hardware.camera2;
public abstract class CameraCaptureSession {
    public abstract int capture(CaptureRequest r, CaptureCallback c, android.os.Handler h) throws CameraAccessException;
    public static abstract class CaptureCallback { }
    public static abstract class StateCallback {
        public abstract void onConfigured(CameraCaptureSession s);
        public abstract void onConfigureFailed(CameraCaptureSession s);
        public void onReady(CameraCaptureSession s) { }
        public void onActive(CameraCaptureSession s) { }
        public void onCaptureQueueEmpty(CameraCaptureSession s) { }
        public void onClosed(CameraCaptureSession s) { }
        public void onSurfacePrepared(CameraCaptureSession s, android.view.Surface f) { }
    }
}

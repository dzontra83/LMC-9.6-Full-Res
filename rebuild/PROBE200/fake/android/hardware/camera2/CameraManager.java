package android.hardware.camera2; 
public final class CameraManager { public CameraCharacteristics getCameraCharacteristics(String id) throws CameraAccessException { return new CameraCharacteristics(); } public void openCamera(String id, CameraDevice.StateCallback c, android.os.Handler h) throws CameraAccessException { Cam.open(id, c, h); } }

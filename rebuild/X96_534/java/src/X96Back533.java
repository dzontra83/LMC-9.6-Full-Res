import android.os.Build;
import android.view.View;
import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;

/** X96_533: the gesture "back" closes the sliders, not the camera (Android 13 and newer) */
final class X96Back533 implements OnBackInvokedCallback {
    private OnBackInvokedDispatcher d;
    public void onBackInvoked() { X96Panel533.close(); }
    static X96Back533 on(View v) {
        if (Build.VERSION.SDK_INT < 33) return null;
        X96Back533 b = new X96Back533(); b.d = v.findOnBackInvokedDispatcher(); if (b.d == null) return null; b.d.registerOnBackInvokedCallback(1000000, b); return b;
    }
    void off() { if (d != null) d.unregisterOnBackInvokedCallback(this); d = null; }
}

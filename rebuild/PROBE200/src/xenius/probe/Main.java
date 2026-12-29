package xenius.probe;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.graphics.SurfaceTexture;
import android.net.Uri;
import android.os.Bundle;
import android.view.TextureView;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;

/** A viewfinder, the two lenses, a button. The camera runs only while the app is in front */
public final class Main extends Activity implements Probe.Screen {
    private TextureView view; private TextView big; private Button lens35, lens85, go, send; private volatile Photo photo; private volatile Uri file; private String cam = "3"; private boolean busy, front;

    private Button button(LinearLayout l, String s, final Runnable r, LinearLayout.LayoutParams p) { Button b = new Button(this); b.setText(s); b.setOnClickListener(new View.OnClickListener() { public void onClick(View v) { r.run(); } }); l.addView(b, p); return b; }
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b); getWindow().addFlags(128); float dp = getResources().getDisplayMetrics().density; int m = Math.round(16 * dp), wide = getResources().getDisplayMetrics().widthPixels * 4 / 5;
        LinearLayout l = new LinearLayout(this); l.setOrientation(1); l.setBackgroundColor(Color.BLACK); l.setPadding(m, 3 * m, m, m); l.setGravity(1);
        view = new TextureView(this); l.addView(view, new LinearLayout.LayoutParams(wide, wide * 4 / 3));
        LinearLayout r = new LinearLayout(this); r.setOrientation(0); l.addView(r, new LinearLayout.LayoutParams(-1, -2));
        lens35 = button(r, "35 mm", new Runnable() { public void run() { lens("3"); } }, new LinearLayout.LayoutParams(0, -2, 1)); lens85 = button(r, "85 mm", new Runnable() { public void run() { lens("5"); } }, new LinearLayout.LayoutParams(0, -2, 1));
        go = button(l, "Shoot", new Runnable() { public void run() { Photo p = photo; if (p == null) { front(); return; } if (busy) return; busy = true; send.setVisibility(8); big.setTextColor(Color.WHITE); big.setText("Hold still ..."); p.take = true; } }, new LinearLayout.LayoutParams(-1, -2));
        send = button(l, "Share the file", new Runnable() { public void run() { share(); } }, new LinearLayout.LayoutParams(-1, -2)); send.setVisibility(8);
        big = new TextView(this); big.setTextColor(Color.WHITE); big.setTextSize(14); big.setPadding(0, m / 2, 0, 0); big.setText("Starting ..."); l.addView(big, new LinearLayout.LayoutParams(-1, 0, 1)); setContentView(l);
    }
    private void lens(String c) { if (busy) return; cam = c; Photo p = photo; if (p != null) p.want = c; }
    private void front() {
        if (!front || photo != null) return; if (checkSelfPermission("android.permission.CAMERA") != 0) { requestPermissions(new String[] {"android.permission.CAMERA"}, 1); return; }
        busy = false; Photo p = new Photo(getApplicationContext(), this, cam); photo = p; new Thread(p, "photo").start();
    }
    @Override protected void onStart() { super.onStart(); front = true; front(); }
    @Override protected void onStop() { super.onStop(); front = false; Photo p = photo; photo = null; if (p != null) p.stop = true; }
    @Override public void onRequestPermissionsResult(int code, String[] what, int[] how) { if (how.length > 0 && how[0] == 0) front(); else big.setText("The test needs the camera permission."); }
    private void share() { try { Intent i = new Intent("android.intent.action.SEND"); i.setType("application/zip"); i.putExtra("android.intent.extra.STREAM", file); i.addFlags(1); startActivity(Intent.createChooser(i, "Share")); } catch (Throwable t) { big.setText("Not shared: " + t + ". The file is in Download."); } }

    // Probe.Screen, called by the thread of the camera
    public void line(String s) { }
    public void step(final String lens, final int n, final int of) {
        runOnUiThread(new Runnable() { public void run() {
            if (photo == null) return; if (n > 0) { big.setText(n < 4 ? "Hold still ... " + n + " of " + of : "You can move the phone now. Leave the app open, up to 30 s more ... " + n + " of " + of); return; } boolean is35 = lens.startsWith("35"); lens35.setTextColor(is35 ? Color.GREEN : Color.WHITE); lens85.setTextColor(is35 ? Color.WHITE : Color.GREEN);
            if (!busy) big.setText(n == -1 ? "Camera starts ..." : lens.replace("mm", " mm") + ". Best in daylight, on bricks, roofs, branches. Wait until it is sharp, press Shoot and hold still for about 10 s.");
        } });
    }
    public SurfaceTexture view() { return view.getSurfaceTexture(); }
    public void done(final String s, final String name, final Uri f) {
        runOnUiThread(new Runnable() { public void run() {
            busy = false; file = f; if (f == null) photo = null; big.setTextColor(s.contains("CELLS OF 4") ? Color.GREEN : Color.WHITE); StringBuilder b = new StringBuilder(); for (String l : s.split("\n")) if (l.startsWith("cells") || l.startsWith("sorted") || l.startsWith("mp50")) b.append(l).append('\n'); big.setText((f == null ? s : "Done. " + (b.length() == 0 ? s : b) + "File in Download: " + name)); send.setVisibility(f == null ? 8 : 0);
        } });
    }
}

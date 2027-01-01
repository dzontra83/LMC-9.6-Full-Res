import android.app.ActivityThread;
import android.content.SharedPreferences;
import android.graphics.Bitmap;
import android.opengl.GLES30;
import android.os.SystemClock;
import java.nio.ByteBuffer;
import java.util.ArrayDeque;

/** X96_533, X96_534, the sliders: how they stand, and what they do in the viewfinder (GPU step of X96Lut492) and in the photo (native/look533.c, on the finished picture, before the JPEG is made).
 *  All at 0: neither of them is touched. The values stay until they are changed, also when the app is closed. Off: x96_look533_off.txt, then start the app again. */
public final class X96Look533 extends Thread {
    static final String OFF = "x96_look533_off.txt", FILE = "x96look533"; static final int N = 7, MOST = 20, LOT = 64;
    static final String[] NAME = {"Contrast", "Shadows", "Saturation", "Vibrance", "Tint", "Exposure", "WB"};
    private static volatile int[] now; private static volatile boolean gone; private static int there; private static ByteBuffer none;      // now: in half steps, -20 to 20; replaced as a whole, never changed in place
    private static final ArrayDeque<int[]> shots = new ArrayDeque<>();

    /** the viewfinder's shader: X96_492's, with the sliders before the LUT (the photo gets its LUT after them too). The numbers are those of native/look533.h */
    static final String FS = "#version 300 es\n#extension GL_OES_EGL_image_external_essl3 : require\nprecision highp float;precision highp sampler3D;uniform samplerExternalOES cam;uniform sampler3D lut;uniform float amount;uniform vec4 e0;uniform vec4 e1;in vec2 p;out vec4 o;"
        + "float F(float u){u=clamp(u,1./1024.,1.);float v=u;if(e1.z!=0.){float G=exp2(2.*e1.z),x=pow(v,2.2);v=min(pow(G*x/(1.+(G-1.)*x),1./2.2),1.);}float w=1.-v,q;w*=w;float s=v*(1.+(e0.y>0.?1.2:.6)*e0.y*w*w);if(e0.z>0.){float g=exp2(.8*e0.z);q=s<.42?.42*pow(s/.42,g):1.-.58*pow(max(1.-s,0.)/.58,g);}else q=s+e0.z*1.52*s*(1.-s)*(s-.42);return q/u;}"
        + "vec3 E(vec3 c){const vec3 Y=vec3(.299,.587,.114);if(e1.w!=0.){float u=(e1.w>0.?.1:.12)*e1.w,v=(e1.w>0.?-.2:-.22)*e1.w,w=min(4.-4.*dot(c,Y),1.);c.r*=1.+u*(u>0.?min(w,4.-4.*c.r):w);c.b*=1.+v*(v>0.?min(w,4.-4.*c.b):w);}if(e0.x!=0.){float w=(1.-min(c.r,min(c.g,c.b)))*10.*e0.x;w=e0.x>0.?min(w,e0.x):max(w,e0.x);c=min(c*(1.+vec3(.05,-.08,.05)*w),1.);}"
        + "if(e0.y!=0.||e0.z!=0.||e1.z!=0.)c*=min(F(dot(c,Y)),F(max(c.r,max(c.g,c.b))));"
        + "if(e0.w!=0.||e1.x!=0.){float y=dot(c,Y),m=max(c.r,max(c.g,c.b)),q=min(c.r,min(c.g,c.b)),k=1.-(m-q)/max(m,.001),a=e0.w*(e0.w>0.?.8:1.)+e1.x*(e1.x>0.?.9:.72)*k*k;"
        + "if(a>0.)a=min(a*min(y/.06,1.),max(1./max(max((m-y)/max(1.-y,.0001),(y-q)/max(y,.0001)),.0001)-1.,0.));else a=max(a,-1.);c+=(c-y)*a;}return clamp(c,0.,1.);}"
        + "void main(){vec3 c=clamp(texture(cam,p).rgb,0.,1.);if(e1.y>0.)c=E(c);o=vec4(mix(c,texture(lut,c*(63./64.)+.5/64.).rgb,amount),1.);}";

    // ---- how they stand

    static int[] get() { int[] v = now; return v != null ? v : load(); }
    static boolean gone() { get(); return gone; }
    static boolean on() { int[] v = get(); for (int i = 0; i < N; i++) if (v[i] != 0) return true; return false; }

    private static int[] load() {
        synchronized (shots) {
            if (now != null) return now;
            int[] v = new int[N];
            try { gone = acquire.flag154(OFF); if (!gone) { SharedPreferences s = ActivityThread.currentApplication().getSharedPreferences(FILE, 0); for (int i = 0; i < N; i++) v[i] = fit(s.getInt(NAME[i], 0)); } }
            catch (Throwable t) { say("settings: " + t); }
            now = v; if (gone) say("switched off: " + OFF); return v;
        }
    }
    static int fit(int v) { return v < -MOST ? -MOST : v > MOST ? MOST : v; }
    /** -> it was another value */
    static boolean set(int i, int v) { int[] a = get().clone(); v = fit(v); if (gone || a[i] == v) return false; a[i] = v; now = a; return true; }
    /** the finger is off the slider */
    static void keep() {
        int[] v = get(); say("sliders: " + text(v));
        try { SharedPreferences.Editor e = ActivityThread.currentApplication().getSharedPreferences(FILE, 0).edit(); for (int i = 0; i < N; i++) e.putInt(NAME[i], v[i]); e.apply(); } catch (Throwable t) { say("settings: " + t); }
    }
    static String num(int v) { int a = v < 0 ? -v : v; return v == 0 ? "0" : (v < 0 ? "-" : "+") + a / 2 + ((a & 1) != 0 ? ".5" : ".0"); }
    static String text(int[] v) { String s = ""; for (int i = 0; i < N; i++) if (v[i] != 0) s += (s.length() > 0 ? ", " : "") + NAME[i] + " " + num(v[i]); return s.length() > 0 ? s : "all 0"; }
    static void say(String s) { try { acquire.lg("X96_533 " + s); } catch (Throwable t) { } }

    // ---- the viewfinder, called by X96Lut492

    /** only the sliders, no LUT: a table that is not looked at */
    static ByteBuffer plain() { if (none == null) none = ByteBuffer.allocateDirect(LOT * LOT * LOT * 4); return none; }
    /** how much of the LUT: nothing of that table */
    static float much(ByteBuffer t, float a) { return t == none ? 0 : a; }
    /** on the GPU thread, right before a picture is drawn */
    static void draw(int prog) {
        int[] v = get(); boolean on = on(); GLES30.glUniform4f(GLES30.glGetUniformLocation(prog, "e0"), v[4] * .05f, v[1] * .05f, v[0] * .05f, v[2] * .05f); GLES30.glUniform4f(GLES30.glGetUniformLocation(prog, "e1"), v[3] * .05f, on ? 1 : 0, v[5] * .05f, v[6] * .05f);
    }
    /** the small still that GCam shows while it changes the lens, before its LUT */
    static void still(Bitmap b) {
        try {
            int[] v = get(); if (!on() || !X96Lut492.photo()) return;
            int w = b.getWidth(), h = b.getHeight(); int[] px = new int[w * h], t = new int[LOT * LOT * LOT]; b.getPixels(px, 0, w, 0, 0, w, h); float[] r = tone(v), c = new float[3];
            for (int i = 0; i < t.length; i++) { c[0] = (i & 63) / 63f; c[1] = (i >> 6 & 63) / 63f; c[2] = (i >> 12) / 63f; edit(c, v, r); t[i] = (int) (c[0] * 255 + .5f) << 16 | (int) (c[1] * 255 + .5f) << 8 | (int) (c[2] * 255 + .5f); }
            for (int i = 0; i < px.length; i++) { int q = px[i]; px[i] = q & 0xff000000 | t[((q & 255) * 63 + 127) / 255 << 12 | ((q >> 8 & 255) * 63 + 127) / 255 << 6 | ((q >> 16 & 255) * 63 + 127) / 255]; }
            b.setPixels(px, 0, w, 0, 0, w, h);
        } catch (Throwable e) { say("still: " + e); }
    }
    static float[] tone(int[] v) {
        float[] r = new float[1026]; double s = v[1] * .05, k = v[0] * .05, g = Math.pow(2, .8 * k), G = Math.pow(2, v[5] * .1);
        for (int i = 1; i <= 1024; i++) { double x = i / 1024d, z = Math.pow(x, 2.2), e = v[5] == 0 ? x : Math.pow(G * z / (1 + (G - 1) * z), 1 / 2.2), w = (1 - e) * (1 - e), y = e * (1 + (s > 0 ? 1.2 : .6) * s * w * w); y = k > 0 ? y < .42 ? .42 * Math.pow(y / .42, g) : 1 - .58 * Math.pow(Math.max(1 - y, 0) / .58, g) : y + k * 1.52 * y * (1 - y) * (y - .42); r[i] = (float) (y / x); }
        r[0] = r[1]; r[1025] = r[1024]; return r;
    }
    private static float at(float[] r, float v) { v *= 1024; int i = (int) v; return r[i] + (r[i + 1] - r[i]) * (v - i); }
    static void edit(float[] c, int[] v, float[] r) {
        float R = c[0], G = c[1], B = c[2], t = v[6] * .05f;
        if (t != 0) { float u = (t > 0 ? .1f : .12f) * t, o = (t > 0 ? -.2f : -.22f) * t, w = Math.min(4 - 4 * (.299f * R + .587f * G + .114f * B), 1); R *= 1 + u * (u > 0 ? Math.min(w, 4 - 4 * R) : w); B *= 1 + o * (o > 0 ? Math.min(w, 4 - 4 * B) : w); }
        t = v[4] * .05f;
        if (t != 0) { float w = (1 - Math.min(R, Math.min(G, B))) * 10 * t; w = t > 0 ? Math.min(w, t) : Math.max(w, t); R = Math.min(R * (1 + .05f * w), 1); G = Math.min(G * (1 - .08f * w), 1); B = Math.min(B * (1 + .05f * w), 1); }
        if (v[0] != 0 || v[1] != 0 || v[5] != 0) { float f = Math.min(at(r, .299f * R + .587f * G + .114f * B), at(r, Math.max(R, Math.max(G, B)))); R *= f; G *= f; B *= f; }
        if (v[2] != 0 || v[3] != 0) {
            float y = .299f * R + .587f * G + .114f * B, m = Math.max(R, Math.max(G, B)), q = Math.min(R, Math.min(G, B)), p = 1 - (m - q) / Math.max(m, .001f), a = v[2] * (v[2] > 0 ? .04f : .05f) + v[3] * (v[3] > 0 ? .045f : .036f) * p * p;
            if (a > 0) a = Math.min(a * Math.min(y / .06f, 1), Math.max(1 / Math.max(Math.max((m - y) / Math.max(1 - y, .0001f), (y - q) / Math.max(y, .0001f)), .0001f) - 1, 0)); else a = Math.max(a, -1);
            R += (R - y) * a; G += (G - y) * a; B += (B - y) * a;
        }
        c[0] = Math.max(Math.min(R, 1), 0); c[1] = Math.max(Math.min(G, 1), 0); c[2] = Math.max(Math.min(B, 1), 0);
    }

    // ---- the photo

    /** acquire.apply("acquire"): the shutter was pressed. A photo gets what the viewfinder showed then, also when the sliders move on before it is through */
    public static void press() {
        try {
            int[] v = get(), s = new int[N + 1]; if (X96Lut492.photo()) System.arraycopy(v, 0, s, 0, N); s[N] = (int) (SystemClock.elapsedRealtime() / 1000);
            synchronized (shots) { if (shots.size() >= 16) shots.poll(); shots.add(s); }
        } catch (Throwable t) { say("press: " + t); }
    }
    /** photos come out in the order they were taken; one that never came is forgotten after a minute and a half */
    private static int[] turn() {
        int t = (int) (SystemClock.elapsedRealtime() / 1000); synchronized (shots) { int[] s; while ((s = shots.poll()) != null) if (t - s[N] < 90) return s; } return get();
    }

    private final long p; private final int w, y0, y1, ys; private final int[] v; int done;
    private X96Look533(long p, int w, int y0, int y1, int ys, int[] v) { super(FILE); this.p = p; this.w = w; this.y0 = y0; this.y1 = y1; this.ys = ys; this.v = v; }
    @Override public void run() { done = part(p, w, y0, y1, ys, v[0], v[1], v[2], v[3], v[4], v[5], v[6]); }
    private static native int part(long p, int w, int y0, int y1, int ys, int contrast, int shadows, int sat, int vib, int tint, int expo, int wb);

    /** acquire.rg, the last step on the finished picture: first pixel; width, height; steps to the next pixel, row, colour; colours */
    public static void go(long p, int w, int h, int xs, int ys, int cs, int ch) {
        try {
            int[] v = turn(); boolean any = false; for (int i = 0; i < N; i++) any |= v[i] != 0; if (!any) return;
            if (ch != 3 || xs != 3 || cs != 1) { say("this kind of picture is not known (" + xs + " " + cs + " " + ch + "), no sliders in it"); return; }
            synchronized (FILE) { if (there == 0) { there = -1; System.loadLibrary(FILE); there = 1; } if (there < 0) return; }
            long t = SystemClock.elapsedRealtime(); int n = 4, rows = 0; X96Look533[] a = new X96Look533[n]; boolean cut = false;
            for (int i = n - 1; i >= 0; i--) { a[i] = new X96Look533(p, w, (int) ((long) h * i / n), (int) ((long) h * (i + 1) / n), ys, v); if (i == 0) a[i].run(); else try { a[i].start(); } catch (Throwable e) { a[i].run(); } }
            for (int i = 1; i < n; i++) while (true) try { a[i].join(); break; } catch (InterruptedException e) { cut = true; }
            if (cut) Thread.currentThread().interrupt();
            for (int i = 0; i < n; i++) rows += a[i].done;
            say("in the photo: " + text(v) + "; " + rows + " of " + h + " rows, " + (SystemClock.elapsedRealtime() - t) + " ms (off: " + OFF + ")");
        } catch (Throwable e) { say("photo without the sliders: " + e); }
    }
}

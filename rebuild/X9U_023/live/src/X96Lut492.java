import android.app.ActivityThread;
import android.graphics.Bitmap;
import android.hardware.HardwareBuffer;
import android.opengl.EGL14;
import android.opengl.EGLConfig;
import android.opengl.EGLContext;
import android.opengl.EGLDisplay;
import android.opengl.EGLSurface;
import android.opengl.GLES30;
import android.os.Environment;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.SystemClock;
import com.gcam.lut.processor.LutUtils;
import com.google.android.libraries.oliveoil.gl.EGLImage;
import java.io.File;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.util.ArrayDeque;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import mod.Fix.Pref;
import mod.lens.LensValue;
import mod.lens.mdmitriev.AuxButtonsLayout;

/** X96_492. FILTERS on = the chosen LUT is in the viewfinder too, not only in the saved photo.
 *  GCam takes every viewfinder picture from the camera itself and hands it to the display (nrj.u). There, and only there, the picture is swapped for a copy with the LUT;
 *  camera, session, lens switch and photos are not touched. FILTERS off, a video, or anything that goes wrong: GCam's own picture is shown.
 *  X9U_023: the same way for the grey viewfinder of 3x and 10x, see X96View023; a LUT comes after it.
 *  The table is the 64x64x64 one that LMC makes from the .cube file for the saved photo (r2.a), read the same way, same strength. */
public final class X96Lut492 {
    static final String OFF = "x96_lutview492_off.txt", ON = "pref_gcam_lut_key", AMOUNT = "pref_lut_strength_key", WHICH = "pref_lut_selection_key";
    static final int N = 64, MOST = 8; private static final float[] PLAIN = new float[11];                  // no veil to take off
    private static X96Lut492 live; private static boolean dead; private static int late;   // dead: it failed, this run of the app shows the plain viewfinder
    private static String sign, name = ""; private static float amount; private static long seen, asked;     // what a photo taken now would get
    private static volatile ByteBuffer tab; private static volatile String tabFor; private static String tabFile; private static int tabMs;

    static final String VS = "#version 300 es\nout vec2 p;void main(){p=vec2(gl_VertexID&1,gl_VertexID>>1);gl_Position=vec4(p*2.-1.,0.,1.);}";
    static final String FS = "#version 300 es\n#extension GL_OES_EGL_image_external_essl3 : require\nprecision highp float;precision highp sampler3D;uniform samplerExternalOES cam;uniform sampler3D lut;uniform float amount;in vec2 p;out vec4 o;" + X96View023.GRADE
        + "void main(){vec3 c=clamp(texture(cam,p).rgb,0.,1.);if(gain>0.)c=grade(c);o=vec4(mix(c,texture(lut,c*(63./64.)+.5/64.).rgb,amount),1.);}";

    // ---- called by GCam's viewfinder (nrj)

    /** the viewfinder starts: the LUT is read ahead, so that the first picture has it */
    public static void begin() {
        try { new Thread("x96lut492t") { @Override public void run() { String n; try { synchronized (X96Lut492.class) { n = ask(SystemClock.elapsedRealtime(), true); } if (n != null) read(n); } catch (Throwable t) { say("begin: " + t); } } }.start(); } catch (Throwable t) { say("begin: " + t); }
    }

    /** b = the picture GCam is about to show, o = what it closes when that picture is off the screen again: the picture to show */
    public static HardwareBuffer look(HardwareBuffer b, ows o) { try { return next(b, o); } catch (Throwable e) { fail(e); return b; } }

    private static synchronized HardwareBuffer next(HardwareBuffer b, ows o) throws Throwable {
        long now = SystemClock.elapsedRealtime(); final String n = now - asked > 500 || now - seen > 300 ? ask(now, false) : null;       // other lens, other LUT, FILTERS
        if (n != null) new Thread("x96lut492t") { @Override public void run() { read(n); } }.start();
        seen = now; ByteBuffer t = tab; if (name.length() == 0 || !name.equals(tabFor)) t = null; if (dead || !photo()) return b; X96View023.Ask q = X96View023.ask(); if (t == null && q == null) return b;
        if (live == null) live = new X96Lut492();
        Out r = live.show(b, t, t == null ? 0 : amount, q, now); if (r == null) return b;
        o.d(r); return r.hb;
    }

    /** the small still that GCam shows while it changes the lens or the mode */
    public static void still(Bitmap b) {
        try {
            ByteBuffer t = tab; float a; synchronized (X96Lut492.class) { if (name.length() == 0 || !name.equals(tabFor)) t = null; if (dead || !photo()) return; a = amount; }
            if (t == null && !X96View023.soon()) return;
            int w = b.getWidth(), h = b.getHeight(); int[] px = new int[w * h]; b.getPixels(px, 0, w, 0, 0, w, h); int k = Math.round(a * 256); X96View023.still(px); if (t == null) { b.setPixels(px, 0, w, 0, 0, w, h); return; }
            for (int i = 0; i < px.length; i++) {
                int c = px[i], r = c >> 16 & 255, g = c >> 8 & 255, l = c & 255, q = (((l * 63 + 127) / 255 * N + (g * 63 + 127) / 255) * N + (r * 63 + 127) / 255) * 4;
                px[i] = c & 0xff000000 | mix(r, t.get(q), k) << 16 | mix(g, t.get(q + 1), k) << 8 | mix(l, t.get(q + 2), k);
            }
            b.setPixels(px, 0, w, 0, 0, w, h);
        } catch (Throwable e) { say("still: " + e); }
    }

    static int mix(int c, byte l, int k) { int v = c + ((((l & 255) - c) * k + 128) >> 8); return v < 0 ? 0 : v > 255 ? 255 : v; }

    // ---- what to show

    /** as MyLutProcessor does for a photo: FILTERS, chosen LUT and strength of this lens and profile. -> the LUT to be read, null = nothing to do */
    private static String ask(long now, boolean start) {
        asked = now; int on = Pref.MenuValue(LensValue.SetLensKeyValue(ON)); String key = LensValue.SetLensKeyValue(ON), s = key + '=' + on + (on == 0 ? "" : ' ' + Pref.getStringValue(Pref.getKey(WHICH)) + ' ' + Pref.getStringValue(Pref.getKey(AMOUNT)));
        if (s.equals(sign) && !start) return null;
        boolean same = s.equals(sign); sign = s; String n = "", why = null;
        if (on != 0) {
            if (dead) why = "it failed before in this run"; else if (acquire.flag154(OFF)) why = OFF;
            else { n = LutUtils.getSelectedLut(ActivityThread.currentApplication()); if (n == null || n.length() == 0) { n = ""; why = "no LUT chosen"; } }
            String k = Pref.getKey(AMOUNT); Pref.SetDefaultMenuString(k, "1.0"); try { amount = Float.parseFloat(Pref.getStringValue(k)); } catch (RuntimeException e) { amount = 1; }
        }
        name = n; if (why != null && !same) say("FILTERS on, plain viewfinder: " + why);
        if (n.length() == 0) return null;
        if (!same) say("FILTERS on (" + key + "): '" + n + "' " + Math.round(amount * 100) + " % in the viewfinder");
        return start || !n.equals(tabFor) ? n : null;
    }

    /** modes whose pictures LMC runs through the LUT; a video is not */
    static boolean photo() { int m = AuxButtonsLayout.GetMode; return m == 0 || m == 1 || m == 6 || m == 7 || m == 10 || m == 15 || m == 16; }
    static void say(String s) { try { acquire.lg("X96_492 " + s); } catch (Throwable t) { } }

    /** LMC's lookup picture (512 x 512, 8 x 8 tiles of 64 x 64: red to the right, green down, blue from tile to tile) as r, g, b order bytes */
    static void unfold(int[] px, ByteBuffer o) {
        for (int b = 0; b < N; b++) for (int g = 0; g < N; g++) for (int r = 0, q = ((b >> 3) * N + g) * 512 + (b & 7) * N; r < N; r++) {
            int c = px[q + r]; o.put((byte) (c >> 16)).put((byte) (c >> 8)).put((byte) c).put((byte) 255);
        }
        o.flip();
    }

    /** a LUT that cannot be read = plain picture, as in the photo */
    private static void read(String n) {
        synchronized (AMOUNT) {
            long t = SystemClock.elapsedRealtime(); File f = new File(Environment.getExternalStorageDirectory().getAbsolutePath() + "/LMC/9.6/LUTS/" + n); String k = n + ' ' + f.length() + ' ' + f.lastModified();
            if (k.equals(tabFile)) return;
            try {
                if (!f.exists()) throw new IllegalStateException("no such file");
                Bitmap b = r2.a.c(f.getPath()); int[] px = new int[512 * 512]; b.getPixels(px, 0, 512, 0, 0, 512, 512); b.recycle();
                ByteBuffer o = ByteBuffer.allocateDirect(N * N * N * 4).order(ByteOrder.nativeOrder()); unfold(px, o); tabFor = null; tab = o; tabMs = (int) (SystemClock.elapsedRealtime() - t); tabFor = n;
            } catch (Throwable e) { say("LUT '" + n + "' cannot be read (" + e + "): plain viewfinder"); }
            tabFile = k;
        }
    }

    private static void fail(Throwable t) {
        X96Lut492 l; synchronized (X96Lut492.class) { l = live; live = null; dead = true; sign = null; name = ""; }
        StackTraceElement[] s = t.getStackTrace(); say("failed: " + t + (s.length > 0 ? " at " + s[0] : "") + "; plain viewfinder until the app starts again"); if (l != null) l.end();
    }

    // ---- the GPU side: one thread, its own context, a few pictures that go round

    /** one picture for the display; close() = off the screen */
    static final class Out implements pci {
        final X96Lut492 own; final HardwareBuffer hb; final int w, h; EGLImage img; int fbo, rbo; boolean lost;
        Out(X96Lut492 l, int w, int h) {
            own = l; this.w = w; this.h = h; long u = 0x100 | 0x200 | 0x800;                                                     // GPU reads, GPU writes, display shows it
            hb = HardwareBuffer.create(w, h, 1, 1, HardwareBuffer.isSupported(w, h, 1, 1, u) ? u : 0x300);
        }
        @Override public void close() { own.back(this); }
        void drop() { try { if (img != null) img.close(); hb.close(); } catch (Throwable t) { say("closing: " + t); } }
    }

    private final HandlerThread th = new HandlerThread("x96lut492", -8); private final Handler h; private final ArrayDeque<Out> free = new ArrayDeque<>();
    private EGLDisplay d; private EGLContext ec; private EGLSurface pb; private int prog, ua, uh, ug, um, look, lfbo; private ByteBuffer seenPx; private int tcam, tlut, made, shown, slow, plain; private ByteBuffer up; private boolean over; private long sum, worst; private volatile long last;

    private X96Lut492() { th.start(); h = new Handler(th.getLooper()); h.postDelayed(new Runnable() { public void run() {
        if (over) return; if (SystemClock.elapsedRealtime() - last < 3000) { h.postDelayed(this, 1500); return; }
        synchronized (X96Lut492.class) { if (live == X96Lut492.this) live = null; } end(); } }, 3000); last = SystemClock.elapsedRealtime(); }

    private Out show(final HardwareBuffer b, final ByteBuffer t, final float a, final X96View023.Ask q, final long now) throws Throwable {
        last = now; final Out o = take(b.getWidth(), b.getHeight()); if (o == null) { plain++; return null; }
        final CountDownLatch c = new CountDownLatch(1); final Throwable[] bad = new Throwable[1]; long n = SystemClock.elapsedRealtimeNanos();
        if (!h.post(new Runnable() { public void run() { try { draw(b, o, t, a, q, now); } catch (Throwable e) { bad[0] = e; } synchronized (o) { if (o.lost) back(o); else c.countDown(); } } })) throw new IllegalStateException("thread gone");
        if (!c.await(600, TimeUnit.MILLISECONDS)) synchronized (o) { if (c.getCount() > 0) { o.lost = true; plain++; if (++late >= 3) throw new IllegalStateException("GPU busy for 600 ms, three times"); return null; } }
        if (bad[0] != null) { back(o); throw bad[0]; }
        long ns = SystemClock.elapsedRealtimeNanos() - n; sum += ns; worst = Math.max(worst, ns); if (ns > 40000000) slow++;
        if (shown++ == 0) say("live picture: " + o.w + "x" + o.h + " format 0x" + Integer.toHexString(b.getFormat()) + (t == null ? ", no LUT" : ", table read in " + tabMs + " ms") + (q == null ? "" : ", veil off") + ", first one took " + ns / 1000000 + " ms");
        return o;
    }

    private synchronized Out take(int w, int h) {
        while (!free.isEmpty()) { Out o = free.poll(); if (o.w == w && o.h == h) return o; made--; away(o); }
        if (made >= MOST) return null;
        Out o = new Out(this, w, h); made++; return o;
    }

    /** another size (format 4:3 <-> 16:9): the old pictures go */
    private void away(final Out o) { h.post(new Runnable() { public void run() { if (!over && o.fbo != 0) { GLES30.glDeleteFramebuffers(1, new int[] {o.fbo}, 0); GLES30.glDeleteRenderbuffers(1, new int[] {o.rbo}, 0); } o.drop(); } }); }

    private synchronized void back(Out o) { o.lost = false; if (over) o.drop(); else free.add(o); }

    private static void need(boolean ok, String what) { if (!ok) throw new IllegalStateException(what + " failed, EGL 0x" + Integer.toHexString(EGL14.eglGetError())); }

    private void start() {
        d = EGL14.eglGetDisplay(0); int[] k = new int[2]; need(EGL14.eglInitialize(d, k, 0, k, 1), "eglInitialize"); EGLConfig[] c = new EGLConfig[1];
        need(EGL14.eglChooseConfig(d, new int[] {0x3040, 0x40, 0x3033, 1, 0x3024, 8, 0x3023, 8, 0x3022, 8, 0x3021, 8, 0x3038}, 0, c, 0, 1, k, 0) && k[0] > 0, "eglChooseConfig");      // ES 3, 8 8 8 8
        EGLContext x = EGL14.eglCreateContext(d, c[0], EGL14.EGL_NO_CONTEXT, new int[] {0x3098, 3, 0x3100, 0x3101, 0x3038}, 0);                    // high priority: photos are processed on the same GPU
        if (x == null || x == EGL14.EGL_NO_CONTEXT) x = EGL14.eglCreateContext(d, c[0], EGL14.EGL_NO_CONTEXT, new int[] {0x3098, 3, 0x3038}, 0);
        need(x != null && x != EGL14.EGL_NO_CONTEXT, "eglCreateContext"); ec = x;
        pb = EGL14.eglCreatePbufferSurface(d, c[0], new int[] {0x3057, 1, 0x3056, 1, 0x3038}, 0); need(EGL14.eglMakeCurrent(d, pb, pb, ec), "eglMakeCurrent"); look = make(X96View023.FS); prog = make(FS);
        GLES30.glGenRenderbuffers(1, k, 0); GLES30.glBindRenderbuffer(0x8D41, k[0]); GLES30.glRenderbufferStorage(0x8D41, 0x8058, X96View023.W, X96View023.H); int lr = k[0];
        GLES30.glGenFramebuffers(1, k, 0); lfbo = k[0]; GLES30.glBindFramebuffer(0x8D40, lfbo); GLES30.glFramebufferRenderbuffer(0x8D40, 0x8CE0, 0x8D41, lr); seenPx = ByteBuffer.allocateDirect(X96View023.W * X96View023.H * 4);
        GLES30.glUseProgram(look); GLES30.glUniform1i(GLES30.glGetUniformLocation(look, "cam"), 0);
        GLES30.glUseProgram(prog); ua = GLES30.glGetUniformLocation(prog, "amount"); uh = GLES30.glGetUniformLocation(prog, "haze"); ug = GLES30.glGetUniformLocation(prog, "gain"); um = GLES30.glGetUniformLocation(prog, "mat"); GLES30.glUniform1i(GLES30.glGetUniformLocation(prog, "cam"), 0); GLES30.glUniform1i(GLES30.glGetUniformLocation(prog, "lut"), 1);
        GLES30.glGenTextures(2, k, 0); tcam = k[0]; tlut = k[1]; GLES30.glPixelStorei(0x0CF5, 4); side(0x84C0, 0x8D65, tcam); side(0x84C1, 0x806F, tlut); GLES30.glTexParameteri(0x806F, 0x8072, 0x812F);
    }

    private static int make(String fs) {
        int[] k = new int[1]; int p = GLES30.glCreateProgram();
        for (int i = 0; i < 2; i++) {
            int s = GLES30.glCreateShader(i == 0 ? 0x8B31 : 0x8B30); GLES30.glShaderSource(s, i == 0 ? VS : fs); GLES30.glCompileShader(s);
            GLES30.glGetShaderiv(s, 0x8B81, k, 0); if (k[0] == 0) throw new IllegalStateException("shader " + i + ": " + GLES30.glGetShaderInfoLog(s));
            GLES30.glAttachShader(p, s); GLES30.glDeleteShader(s);
        }
        GLES30.glLinkProgram(p); GLES30.glGetProgramiv(p, 0x8B82, k, 0); if (k[0] == 0) throw new IllegalStateException("pram: " + GLES30.glGetProgramInfoLog(p));
        return p;
    }

    private static void side(int unit, int kind, int t) {
        GLES30.glActiveTexture(unit); GLES30.glBindTexture(kind, t); for (int p : new int[] {0x2800, 0x2801}) GLES30.glTexParameteri(kind, p, 0x2601); for (int p : new int[] {0x2802, 0x2803}) GLES30.glTexParameteri(kind, p, 0x812F);
    }

    private void draw(HardwareBuffer b, Out o, ByteBuffer t, float a, X96View023.Ask q, long now) {
        if (ec == null) start();
        if (t != null && up != t) { GLES30.glActiveTexture(0x84C1); ByteBuffer r = t.duplicate(); r.position(0); GLES30.glTexImage3D(0x806F, 0, 0x8058, N, N, N, 0, 0x1908, 0x1401, r); up = t; }
        int[] k = new int[1];
        if (o.fbo == 0) {
            o.img = new EGLImage(o.hb); GLES30.glGenRenderbuffers(1, k, 0); o.rbo = k[0]; GLES30.glBindRenderbuffer(0x8D41, o.rbo); EGLImage.attachToRbo(o.img.b);
            GLES30.glGenFramebuffers(1, k, 0); o.fbo = k[0]; GLES30.glBindFramebuffer(0x8D40, o.fbo); GLES30.glFramebufferRenderbuffer(0x8D40, 0x8CE0, 0x8D41, o.rbo);
            int s = GLES30.glCheckFramebufferStatus(0x8D40); if (s != 0x8CD5) throw new IllegalStateException("picture for the display, GL 0x" + Integer.toHexString(s));
        }
        EGLImage in = new EGLImage(b);
        try {
            GLES30.glActiveTexture(0x84C0); GLES30.glBindTexture(0x8D65, tcam); EGLImage.attachToTexture(in.b); float[] g = PLAIN;
            if (q != null) {
                if (X96View023.due(q, now)) { GLES30.glUseProgram(look); GLES30.glBindFramebuffer(0x8D40, lfbo); GLES30.glViewport(0, 0, X96View023.W, X96View023.H); GLES30.glDrawArrays(5, 0, 4); seenPx.position(0); GLES30.glReadPixels(0, 0, X96View023.W, X96View023.H, 0x1908, 0x1401, seenPx); X96View023.learn(seenPx, q, now); }
                g = X96View023.now(q, now);
            }
            GLES30.glUseProgram(prog); GLES30.glUniform1f(uh, g[0]); GLES30.glUniform1f(ug, g[1]); GLES30.glUniformMatrix3fv(um, 1, true, g, 2);
            GLES30.glBindFramebuffer(0x8D40, o.fbo); GLES30.glViewport(0, 0, o.w, o.h); GLES30.glUniform1f(ua, a);
            GLES30.glDrawArrays(5, 0, 4); GLES30.glFinish(); int e = GLES30.glGetError(); if (e != 0) throw new IllegalStateException("GL 0x" + Integer.toHexString(e));
        } finally { in.close(); }
    }

    /** nothing shown for three seconds, or it failed: GPU memory back; pictures still on the screen follow when GCam closes them */
    private void end() { h.post(new Runnable() { public void run() {
        synchronized (X96Lut492.this) { if (over) return; over = true; for (Out o : free) o.drop(); free.clear(); }
        if (shown > 0) say("viewfinder, own pictures: " + shown + " pictures, " + sum / shown / 10000 / 100f + " ms each, longest " + worst / 1000000 + " ms, " + slow + " over 40 ms, " + plain + " as they came, " + made + " in turn");
        try { if (ec != null) { EGL14.eglMakeCurrent(d, EGL14.EGL_NO_SURFACE, EGL14.EGL_NO_SURFACE, EGL14.EGL_NO_CONTEXT); if (pb != null) EGL14.eglDestroySurface(d, pb); EGL14.eglDestroyContext(d, ec); } EGL14.eglReleaseThread(); } catch (Throwable t) { say("closing: " + t); }
        th.quitSafely(); } }); }
}

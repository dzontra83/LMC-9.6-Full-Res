package android.graphics; import java.util.*;
/** only writes down what it was asked to draw, the numbers bit for bit; for the run on the phone model (../../verify533.py) */
public class Canvas { public float ox, oy; public ArrayList<String> log = new ArrayList<>();
 private void say(String n, Paint p, String t, float[] a) { StringBuilder b = new StringBuilder(n); for (int i = 0; i < a.length; i++) b.append(' ').append(Float.floatToIntBits(a[i])); log.add(b.append(t).append(" #").append(p.c).append(' ').append("" + p.s).append(' ').append(Float.floatToIntBits(p.w)).toString()); }
 public void drawRect(float l, float t, float r, float b, Paint p) { say("rect", p, "", new float[]{l, t, r, b}); }
 public void drawRoundRect(RectF q, float x, float y, Paint p) { say("round", p, "", new float[]{q.left, q.top, q.right, q.bottom, x, y}); }
 public void drawCircle(float x, float y, float r, Paint p) { say("circle", p, "", new float[]{x, y, r}); }
 public void drawArc(RectF q, float a, float s, boolean c, Paint p) { say("arc", p, c ? " pie" : " open", new float[]{q.left, q.top, q.right, q.bottom, a, s}); }
 public void drawText(String s, float x, float y, Paint p) { say("text", p, " " + s + " " + p.a + (p.f == Typeface.DEFAULT_BOLD ? " bold" : ""), new float[]{x, y, p.size}); } }

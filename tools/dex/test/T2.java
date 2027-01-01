public class T2 implements Runnable {
    static volatile boolean z; private int q; final float[] a = {1, 2.5f, -3}; static int[] cnt = new int[3]; T2 next; long big = 5; double dd = 2.25; byte[] by = new byte[4]; boolean[] bo = new boolean[3]; short sh; char ch = 'x'; static long h;
    interface Say { long say(int a, long b, double c); }
    class In implements Say { int w = q + 1; public long say(int a, long b, double c) { q += a; return a * 31L + b * 7 + (long) (c * 100) + q * 3 + w; } }
    static void put(long v) { h = h * 1000003 ^ v; }
    static int fib(int n) { return n < 2 ? n : fib(n - 1) + fib(n - 2); }
    static int pk(int i) { int r = 0; switch (i) { case 5: r++; case 6: r += 2; break; case 7: r = 9; break; case 8: r = -1; } return r; }
    static int sw(int i) { switch (i) { case 0: return 10; case 1: return 11; case 2: case 3: return 12; case 1000: return 13; default: return i < 0 ? 14 : 15; } }
    static double mix(int i, long l, float f, double d) { double r = i * 2 - l / 3 + f * 1.5f; r += d > 1 ? d : -d; r -= (int) (f * 10) ^ (i << 3); r += (l >>> 2) & 0xffL; r += (byte) i + (short) (i * 1000) + (char) i; r += i % 3 + l % 5; return r + (i > f ? i : f) + (l > i ? 1 : 0) + ~i - (-l) + -d; }
    static int tr(int i) { int b = 0; try { if (i == 1) throw new IllegalStateException("one"); if (i == 2) { int y = 0; b = 5 / y; } b += 1; } catch (IllegalStateException e) { b += 10; } catch (ArithmeticException e) { b += 100; } finally { b += 1000; } return b; }
    static int nest(int i) { int b = 0; for (int k = 0; k < 3; k++) try { b += 2; try { if (i == k) throw new IllegalStateException(); b += 5 / (i - 1 - k); } catch (ArithmeticException e) { b += 100; if (i == 3) continue; } finally { b *= 3; if (b > 90000) break; } b++; } catch (IllegalStateException e) { b += 7; } return b; }
    static int both(Object o, int i) { synchronized (T2.class) { synchronized (o) { if (i > 3) return i; try { i = 7 / i; } catch (RuntimeException e) { return -5; } } i++; } return i; }
    int lock(int n) { int r = 0; synchronized (this) { for (int i = 0; i < n; i++) { if (i == 3) continue; if (i == 8) break; r += i; } } return r; }
    static long sum(long... v) { long s = 0; for (long x : v) s += x; return s; }
    public void run() { q++; big += q; dd *= q; a[1] += q; by[1] = (byte) (200 + q); bo[2] = !bo[2]; sh += 70000 * q; ch++; cnt[q % 3]++; int[][] g = {{1, 2}, {3}}; g[1][0]++; q += g[1][0] + g.length + g[0].length; z = q > 3; }
    public static long all() {
        for (int i = -2; i < 9; i++) { put(sw(i)); put(pk(i)); } put(sw(1000)); put(fib(10)); put(tr(0)); put(tr(1)); put(tr(2)); for (int i = 0; i < 5; i++) { put(nest(i)); put(both("x", i)); } T2 t = new T2(); Say s = t.new In(); put(s.say(3, -7L, 1.5)); put(s.say(1, 0x123456789L, -.25)); t.run(); t.run(); t.next = t; t.next.q++; put(t.next.next.q); put(t.big); put((long) (t.dd * 1000)); put((long) t.a[1]); put(t.by[1]); put(t.bo[2] ? 1 : 2); put(t.sh); put(t.ch); put(z ? 3 : 4); put(t.lock(12)); put(sum(1, 2, 3L)); put(cnt[0] + cnt[1] * 10 + cnt[2] * 100);
        for (int i = -3; i < 4; i++) for (long l = -9; l < 10; l += 6) put((long) (mix(i, l, i * .75f + l, l * .25) * 1000)); long p = t.big++ + ++t.big; int x = t.q++ * 2, y = x = 5; put(p); put(x + y); put((long) t.a[0]++); put((long) t.a[0]); put(1.5 < p ? 1 : 0); Object o = x > 3 ? (Object) t : new int[2]; put(o instanceof T2 ? 5 : 6);
        final int k = 4; Runnable r = new Runnable() { int m = k; public void run() { m += k; cnt[0] = m; } }; r.run(); put(cnt[0]); long[] w = {1, 2}; w[1] += w[0]++ * 3; put(w[1]); put(w[0]); return h;
    }
    public static void main(String[] z) { System.out.println(all()); }
}

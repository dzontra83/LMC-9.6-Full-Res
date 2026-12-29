/* X96_497 (own code): two steps on GCam's finished picture. The 14 mm picture (uw497.h, class X96Uw497) and the tone of warm light (glow497.h, class X96Glow497). No libc, no imports. */
#include "uw497.h"
#include "glow497.h"
#define JNI(t, n) __attribute__((visibility("default"))) t Java_##n
/** a new picture: q first pixel; steps to the next pixel, row, colour. 0: known, the steps can follow */
JNI(int, X96Uw497_start)(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs) { (void)env; (void)cls; int r = setup((u8 *)q, w, h, xs, ys, cs); if (!r) weights(); return r; }
/** 0 measure, 2 move the colours, 4 correct the lens: both halves, at the same time if you like; 1, 3 before 2 and 4, once: what the halves need of each other */
JNI(int, X96Uw497_step)(void *env, void *cls, int k, int half) {
    (void)env; (void)cls; half &= 1;
    if (k == 0) { measure(half); return nspots[half]; }
    if (k == 1) { fit(); keep_half(); return U.a[0] != 0 || U.b[0] != 0 || U.a[1] != 0 || U.b[1] != 0; }
    if (k == 2) return shift(half);
    if (k == 3) { keep_full(); return 0; }
    return k == 4 ? correct(half) : -1;
}
/** for the log: 0 tiles; 1, 2 how far red / blue were off at the short side's end (0.75 of half the width), 3, 4 at the long side's end, 100ths of a px of a 50 MP photo */
JNI(int, X96Uw497_said)(void *env, void *cls, int i) { (void)env; (void)cls; return i == 0 ? U.spots : (int)(100 * off((i - 1) & 1, i > 2 ? 1.f : .75f)); }
/** -> pixels changed; -1: this kind of picture is not known */
JNI(int, X96Glow497_warm)(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs) { (void)env; (void)cls; return warm((u8 *)q, w, h, xs, ys, cs); }

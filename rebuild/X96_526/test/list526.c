/* GCam's exposure search with its own list and with the taught one, all of it, half of it, a little of it, run by the ARM64 interpreter of X96_523/test/finish. Both libraries come out of the APK. From X96_524/test/list524.c.
 *   GCAM=libgcastartup.so ARM=libx96learn524.so ./list526 SCENES [N]     SCENES: records of 88 bytes, first those for the highlights (as many as the first int says), then those for the room
 * 1 our likeness against GCam's own function; 2 the whole search (0x5a8401c) for every scene, the 28 numbers handed in, brightness and likeness against find524(), and the shares against each other; 3 what goes to the log;
 * 4 off again: GCam's list as it was; 5 a changed word, no write access: no, and nothing changed */
#define LIBONLY 1
#include "finish.c"
#include "../../../X96_526/native/learn526.h"
static u64 S_on5, S_say5; static int calls, texts; static char said_[2048];
static scene now; static float TET = 20;
static void h_measure(cpu *p) { float *light = (float *)p->x[4]; *light = now.light; *(float *)p->x[3] = now.mean; }                             /* 0x5a83184: x3 mean, x4 light of the scene */
static void h_cut(cpu *p) { memcpy((void *)p->x[3], now.h, 56); calls++; }                                                                      /* 0x5a83b70: x3 the 28 numbers */
static void h_one(cpu *p) { p->v[0].fs[0] = 1; p->v[0].d[1] = 0; }                                                                               /* what comes after the search: exposures out of the brightness, not looked at here */
static void h_no(cpu *p) { p->x[0] = 0; } static void h_nop(cpu *p) { (void)p; }
static void h_str(cpu *p) { strncpy(said_, (char *)p->x[1], sizeof said_ - 1); texts++; p->x[0] = p->x[1]; }
static float likeG(const scene *a, const scene *b, int room) { static scene A, B; A = *a; B = *b; P.x[0] = (u64)&A; P.x[1] = (u64)&B; P.x[2] = room; P.x[31] = (u64)stk + (16 << 20) - 4096; if (a64_run(&P, BASE + 0x5afc530)) { printf("stopped: %s\n", a64_why); exit(3); } return P.v[0].fs[0]; }
static float R[64];
static void search(const scene *s, int room) {                                         /* GCam's whole step for one kind; its result: brightness at 8, likeness at 12, light at 20 */
    static u8 in[0x200], view[72], set[128]; static u64 way[2]; now = *s; memset(set, 0, sizeof set); memset(R, 0, sizeof R); in[0x104] = s->face; *(float *)(in + 0x100) = 14.61f; *(float *)(in + 0x108) = s->clip;
    way[0] = way[1] = 0; *(u64 *)(set + 8) = *(u64 *)(BASE + 0x90e5370); *(float *)(set + 0x1c) = TET; *(u64 *)(set + 0x48) = 0; *(float *)(set + 0x2c) = 1e9f; *(float *)(set + 0x30) = 0; *(float *)(set + 0x34) = 0;
    P.x[0] = room; P.x[1] = (u64)in; P.x[2] = (u64)view; P.x[3] = (u64)set; P.x[4] = (u64)R; P.x[5] = room ? (u64)(R + 32) : 0; P.x[31] = (u64)stk + (16 << 20) - 4096; if (a64_run(&P, BASE + 0x5a8401c)) { printf("search stopped: %s at %llx\n", a64_why, (unsigned long long)(a64_where - BASE)); exit(3); }
}
static int deny = -1, asked; static void sysd(cpu *p) { if (p->x[8] == 226 && asked++ == deny) { p->x[0] = (u64)-13; return; } if (p->x[8] == 222 && deny == 100) { p->x[0] = (u64)-12; return; } sysc(p); }
static int on(int much) { u64 x[4] = {0, 0, BASE, much}; return arm_call(S_on5, x, 4); }
static char *say(int i) { static u64 table[232], env; table[167] = BASE + 0x100; env = (u64)table; said_[0] = 0; P.x[0] = (u64)&env; P.x[1] = 0; P.x[2] = i; P.x[31] = (u64)stk + (16 << 20) - 4096; if (a64_run(&P, BASE2 + S_say5)) { printf("say stopped: %s\n", a64_why); exit(3); } return P.x[0] ? said_ : 0; }
static u64 sum(void) { u64 h = 1469598103934665603ull; const u64 *q = (const u64 *)(BASE + 0x5a80000); for (size_t i = 0; i < 0x90000 / 8; i++) h = (h ^ q[i]) * 1099511628211ull; return h; }
int main(int c, char **v) {
    setvbuf(stdout, 0, _IOLBF, 0); int bad = 0, n[2]; FILE *f = fopen(v[1], "rb"); if (!f || fread(n, 4, 2, f) != 2) return 2; scene *s = malloc((n[0] + n[1]) * 88); if (fread(s, 88, n[0] + n[1], f) != (size_t)(n[0] + n[1])) return 2; int most = c > 2 ? atoi(v[2]) : 60;
    boot(); a64_sys = sysd; if (!elf_load(getenv("ARM"), BASE2)) return 5; S_on5 = sym2("Java_X96Learn524_on"); S_say5 = sym2("Java_X96Learn524_say"); mprotect((void *)(BASE + 0x5a00000), 0x200000, 3);
    u64 h0 = sum();
    /* 5 first, on an untouched library */
    static const u32 W[] = {0x5afd2f8, 0x5a83b70, 0x5afc530, 0x5a84130, 0x5a84140, 0x5a84144, 0x5a842fc, 0x5a84360, 0x5a845c8, 0x5a881a0, 0x5a881ac, 0x5a88130}; int cases = 0;
    for (unsigned i = 0; i < sizeof W / 4; i++) { u32 *w = (u32 *)(BASE + W[i]), old = *w; *w = old ^ 1; u64 h1 = sum(); int r = on(100); cases++; if (r >= 0 || sum() != h1) { printf("word %x: gives %d\n", W[i], r); bad++; } *w = old; }
    for (int d = 0; d < 3; d++) { deny = d == 2 ? 100 : d; asked = 0; int r = on(100); cases++; if (r >= 0 || sum() != h0) { printf("denied %d: gives %d, changed %d\n", d, r, sum() != h0); bad++; } } deny = -1;
    u64 z[4] = {0, 0, 0, 100}; if (arm_call(S_on5, z, 4) >= 0) bad++; printf("%s 5. changed words, no write access, no memory: %d cases, no and nothing changed\n", bad ? "WRONG" : "ok   ", cases + 1);
    u64 g = *(u64 *)(BASE + 0x90e5370); u8 *o = (u8 *)g; const scene *gs = *(const scene **)(o + 0x20), *gl = *(const scene **)(o + 0x50); int nl = *(int *)(o + 0x48); 
    /* 1 */
    { double worst = 0; int k = 0, hit = 0; srand(3); for (int room = 0; room < 2; room++) for (int i = 0; i < 6000; i++) { const scene *l = room ? gl : gs; int N = room ? nl : *(int *)(o + 0x18), a = rand() % N, b = a + rand() % 400 - 200; if (b < 0 || b >= N) b = rand() % N; scene x = l[a], y = l[b]; if (i % 3 == 0) { x.clip = (rand() % 100) / 90.f; y.clip = (rand() % 100) / 90.f; } if (i % 50 == 0) y = x; float p = likeG(&x, &y, room), q = like524(&x, &y, room); double e = p > q ? p - q : q - p; if (e > worst) worst = e; k++; hit += p > 0; } int no = worst > 1e-3; bad += no; printf("%s 1. likeness, %d pairs of GCam's own scenes, %d not 0: biggest difference %.6f of 40\n", no ? "WRONG" : "ok   ", k, hit, worst); }
    /* 2, with GCam's list and then with ours */
    a64_hook(BASE + 0x5a83184, h_measure); a64_hook(BASE + 0x5a83b70, h_cut); a64_hook(BASE + 0x5a82574, h_nop); a64_hook(BASE + 0x5a826bc, h_nop); a64_hook(BASE + 0x5a828c8, h_nop); a64_hook(BASE + 0x5a8207c, h_one); a64_hook(BASE + 0x5a829ec, h_no); a64_hook(BASE + 0x5a8aeac, h_one); a64_hook(BASE + 0x5a82b90, h_nop); a64_hook(BASE + 0x5afc34c, h_one); a64_hook(BASE + 0x5b00904, h_one); a64_hook(BASE + 0x100, h_str);
    float T0[2][400], T1[400]; static const int MUCH[] = {0, 100, 50, 5, 100, 0};
    for (int turn = 0; turn < 6; turn++) {
        int much = MUCH[turn], r = on(much); if (r != (turn ? 2 : 1)) { printf("WRONG on(%d) gives %d\n", much, r); bad++; } double wt = 0, wl = 0, moved = 0, far = 0, most_ = 0; int m = 0; const scene *l = *(const scene **)(o + 0x50); int N = *(int *)(o + 0x48);
        for (int room = 0; room < 2; room++) for (int i = 0; i < n[room] && i < most; i++) {
            const scene *q = s + (room ? n[0] : 0) + i; search(q, room); struct found a = room ? find524(l, N, q, 1) : find524(gs, 5008, q, 0); double e = fabs(a.t - R[2]), d = fabs((a.best > a.own ? a.best : a.own) - R[3]); if (e > wt) wt = e; if (d > wl) wl = d; m++;
            if (!room) { if (!turn) T0[0][i] = R[2]; else if (R[2] != T0[0][i]) bad++; continue; }
            if (!turn) T0[1][i] = R[2]; else moved += R[2] - T0[1][i]; if (fabs(R[2] - T0[1][i]) > most_) most_ = fabs(R[2] - T0[1][i]); if (turn == 1) T1[i] = R[2]; else if (turn == 4 && R[2] != T1[i]) bad++; }
        for (int i = 1; i < N; i++) if (l[i].light < l[i - 1].light) far = 1;
        int no = wt > .02 || wl > .002 || far || (much ? N <= 23839 || l == gl : N != 23839 || l != gl || moved != 0); bad += no; int k = n[1] < most ? n[1] : most; static double all; if (turn == 1) all = moved / k; if (much == 50 && fabs(moved / k - all / 2) > .35 * fabs(all)) { bad++; no = 1; } if (much == 5 && most_ > 6) { bad++; no = 1; }
        printf("%s %d. %3d %% of what was taught: %d scenes, %d in the list; brightness off by %.4f at most, likeness by %.5f; the room %+.1f on average against GCam's own, %.1f at most\n", no ? "WRONG" : "ok   ", turn == 5 ? 4 : 2, much, m, N, wt, wl, moved / k, most_);
        if (turn == 1 || turn == 2) {
            on(much); for (int room = 0; room < 2; room++) for (int i = 0; i < n[room] && i < most; i++) search(s + (room ? n[0] : 0) + i, room);
            int k2 = 0; char *t; for (int i = 0; i < 20; i++) if ((t = say(i))) { k2++; if (i < 1 || i == 15) printf("      %.*s\n", 330, t); }
            on(much); int none = say(0) != 0; search(s + n[0], 1); search(s + n[0], 1); static scene near; near = s[n[0]]; near.h[3] += 3; search(&near, 1); search(s, 0); int two = !!say(0) + !!say(1) + !!say(2);
            printf("%s 3. %d lines at most; after a new press %s; the same scene twice, one nearly the same and another one: %d lines\n", k2 > 8 && k2 <= 16 && !none && two == 2 ? "ok   " : "WRONG", k2, none ? "still there" : "none", two); bad += !(k2 > 8 && k2 <= 16) || none || two != 2; }
    }
    printf(bad ? "WRONG: %d\n" : "all right\n", bad); return bad != 0;
}

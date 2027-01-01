/* The switch of X96_522 on a GCam library with one word changed, or with memory that may not be written: must say no and change nothing. words522.inc comes from finish522.py */
#define LIBONLY 1
#include "finish.c"
#include "words522.inc"
static int deny = -1, asked; static void sysd(cpu *p) { if (p->x[8] == 226 && asked++ == deny) { p->x[0] = (u64)-13; return; } sysc(p); }
static u64 sum(void) { u64 h = 1469598103934665603ull; const u64 *q = (const u64 *)(BASE + 0x4600000); for (size_t i = 0; i < (0x5b00000 - 0x4600000) / 8; i++) h = (h ^ q[i]) * 1099511628211ull; return h; }
static int on_(void) { u64 x[4] = {0, 0, BASE, 1}; return arm_call(S_on, x, 4); }
int main(void) {
    boot(); a64_sys = sysd; if (!elf_load(getenv("ARM"), BASE2)) return 5; S_on = sym2("Java_X96Light521_on"); mprotect((void *)(BASE + 0x4600000), 0x1500000, 3); u64 h0 = sum(); int bad = 0, n = 0;
    for (int i = 0; WORDS_[i]; i++) { u32 *w = (u32 *)(BASE + WORDS_[i]), old = *w; *w = old ^ 1; u64 h1 = sum(); int r = on_(); n++; if (r >= 0 || sum() != h1) { printf("word %x: gives %d, %s\n", WORDS_[i], r, sum() != h1 ? "something changed" : "nothing changed"); bad++; } *w = old; }
    for (deny = 0; deny < 7; deny++) { asked = 0; int r = on_(); n++; if (r >= 0 || sum() != h0) { printf("no write access %d: gives %d, changed %d\n", deny, r, sum() != h0); bad++; } }
    deny = -1; u64 x[4] = {0, 0, 0, 1}; int r0 = arm_call(S_on, x, 4); if (r0 >= 0) bad++; int r1 = on_(), c1 = sum() != h0, r2 = on_(); printf("%d cases, %d wrong; no library: %d; untouched library: %d (changed %d), again %d\n", n, bad, r0, r1, c1, r2); return bad || r1 != 1 || !c1 || r2 != 2;
}

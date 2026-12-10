
/* X96_283: independent per-frame fixed-pattern correction. */
#include "stripe283.h"
__attribute__((visibility("default"))) int Java_X96Cfa187_z(void *env, void *cls, long long addr, int w, int h, int rs) {
    (void)env; (void)cls; return stripe283((unsigned short *)(__UINTPTR_TYPE__)addr,w,h,rs);
}

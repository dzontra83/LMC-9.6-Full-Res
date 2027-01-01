/* res525.h for Python on a desk: the step on a whole picture, band by band, in any order of the bands (order != 0: from the last to the first, as threads could do it) */
#include <stdlib.h>
#include "../native/res525.h"
int step525(half *p, int w, int h, float frames, const float *top, float clean, int order, long *count) {
    struct merged m = {p, w, h, 4L * w, frames, {top[0], top[1], top[2]}, grain525(clean), 0, 0}; limits525(&m); struct count525 c = {0, 0}; int bands = (h + HIGH525 - 1) / HIGH525; float *edge = calloc((size_t)(bands + 1) * edge525(w), sizeof *edge), *t = calloc(room525(w), sizeof *t); if (!edge || !t) return 0;
    for (int i = 0; i <= bands; i++) border525(&m, i, edge, t);
    for (int i = 0; i < bands; i++) band525(&m, order ? bands - 1 - i : i, edge, t, &c);
    count[0] = c.few; count[1] = c.calm; free(edge); free(t); return bands;
}

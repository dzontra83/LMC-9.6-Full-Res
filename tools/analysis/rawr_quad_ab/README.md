# Rawr's newer quad stages vs our ER (2026-12-07, not ported)

Rawr (GPL-3.0, `LICENSE-RAWR`) changed its remosaic three times after the version our `quad.c` follows. Its Detail
remosaic itself is unchanged since the colour line (#128) and block moments (#139), which our ER already has. The
three new stages run around Detail, only for lenses with "Correct per-position response" (`photoPhaseFit`, 2×2
on-chip-lens quads such as the X200 Ultra main). Rawr's X300 Ultra profile does not turn them on.

| Rawr | Stage |
|---|---|
| #164 `QuadGainField.h` | per-frame gain field: 16 surfaces (block phase × position), quadratic + 32×24 grid |
| #166 `QuadDisparity.h` | phase-detect disparity: block split regressed on the gradient, removed where the shift explains it |
| #169 `QuadConvert.h` | thin-feature stage after Detail |

## Result on four 50 MP main dumps (owner's z1, z3 ×2, z4)

The variants are: our ER before denoise (CPU reference, auto QSC + Detail), then the same with disparity, disparity +
thin, and thin only. The maze metric is the RMS of the high-passed Gr − Gb in the Bayer output, split into flat
cells and edge cells. The 4-px number is the green-plane energy at a 4-px period, relative to its neighbours.

| Dump | ours: flat / edge | + disparity | + disp + thin | 4-px x (ours → disp → thin) |
|---|---|---|---|---|
| z1 | 2.78 / 15.49 | 2.69 / 11.61 | 2.66 / 12.71 | 1.72 → 1.71 → 1.41 |
| z3 | 3.73 / 12.12 | 3.20 / 10.82 | 3.18 / 13.17 | 1.61 → 1.63 → 1.36 |
| z4 | 2.03 / 6.22 | 2.01 / 5.25 | 2.03 / 5.33 | 1.61 → 1.58 → 1.48 |
| z3 high ISO | 5.17 / 10.30 | 4.77 / 10.14 | 4.77 / 10.00 | 3.04 → 3.43 → 3.36 |

- **Gain field:** after our auto QSC, what remains is ±1–3 % with no pattern by quadrant. On z3 it isn't active.
- **Disparity:** the maze metric goes down, but crops at 3–6× show no visible gain. It also adds bright dots next to
  clipped highlights. On the high-ISO dump it leaves smooth halos around edges and a stronger 4-px grid.
- **Thin stage:** the 4-px grid goes down, but the maze at edges goes up.
- **Cost:** on 2 host threads, the disparity stage took 1.1–1.6 s and the thin stage 1.7–2.6 s per frame. Both are CPU
  only; neither is in the GPU ER path.

Decision: not ported. Still open: the UW (50 MP 2×2 OCL), where these stages may apply. Testing it needs UW dumps
(`x96_rawdump214_on.txt`, close focus, ER).

## Run

    git clone <rawr> /path/rawr                    # imaging headers: app/src/main/cpp/imaging
    g++ -O2 -std=c++17 -pthread -shared -fPIC -I/path/rawr/app/src/main/cpp/imaging rawrlib.cpp -o rawrlib.so
    cc -O2 -shared -fPIC -I../../../rebuild/X96_265/tbin -o er_ref.so ../../er_gpu/er_ref.c -lm
    python3 ab2.py X96RAW_..._id3_8192x6144_rs16384_q1_m3.raw16 tag     # writes /tmp/tag_{A,B,C,D}.u16
    python3 cmp4.py tag

`ab2.py` takes 8192 × 6144 main dumps (8160 × 6128 active area). For UW dumps, change the sizes and set the QSC
bit in `er_ref`'s width word (see `quad_prepare`).

# X96_442

441 (20:55, 4 photos 85 / 35 / 14 / 85): patcher follows the lens (libpatch lens = _3 / "" / _2 / _3, UW values in
libgcam memory). But the wait ended ~0.5 s after each switch: the new session reset removes X96PT, and 441 treated that
as "next shot". So 35 mm (last 1.8 s) and 14 mm (last 4.3 s) finished with the next lens patches (main and 85 mm patch
values are identical, so the 85 mm photo was not affected). 442: classes5 acquire.rg stamps X96RG442 at each final RGB;
libgcam re-patch waits for that (or idle); LMC frame data switches when a real next shot is planned (non-null X96PT).

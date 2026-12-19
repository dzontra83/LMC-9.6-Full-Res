# X96_440

439: all lenses switch (relist ok). 35 mm shot, switch to 85 mm while processing: saved. Then every shot failed:
libgcam CheckPayloadBaseFrameSize: frame 8160x6144 vs active area 8160x6128 (camera 3). Lila.b(type) =
Gcam_FindFirstCamera(type); main (11.56 mm) and 85 mm share a camera type, so the first one in the vector (start lens)
was used. 440: Lila.b returns System property Gcam#provide (index of the selected lens, set by classes7 gidx from the
first camera list = vector order) when present, else the original lookup. Lgf.x (unused androidx helper) is the reader.

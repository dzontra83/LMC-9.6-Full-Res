# X96_441

440 (20:44-20:45, 4 photos 85 / 35 / 14 / 85): all saved, HDR+ metadata index right (gidx), Xenius per-lens rules right
(main burst AF, 4080x3064 / 4096x3072 meters). But LMC per-lens state stayed on the start lens: libpatch lens=_3 for the
35 mm and 14 mm shots (LensValue.suffix_back is set once in mod.lens.utils.<init>; update_data.UpdateData / RamPatcher
use it). 441: on a switch, new mod.lens.utils() + update_data.UpdateData(pnu of the new lens); immediately if nothing is
processing, else on a thread when the previous photo finishes (hdr_processing 0) or the next shot is planned (X96PT).

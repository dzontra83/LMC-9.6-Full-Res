# 200 MP on the X300 Ultra: measurements behind X96_513 and its plan

Needs gcc, numpy, scipy, Pillow. All of it is made-up sensor data (cells of 4 x 4, one lens over 2 x 2 pixels), so the right answer is known. Results and what follows from them: [handoff](../../docs/X96_513_HANDOFF.md).

| Script | Question |
|---|---|
| `lines.py` | tint of a thin dark line by where it falls on the cells; `ADD=8 python3 lines.py` with another offset |
| `blown.py` | the light across a blown edge, true and as our sorting gives it |
| `burst.py PHOTO.jpg ...` | 1, 3, 6, 16 frames: each put in order alone, or every value put to its true place. 50 MP photos serve as scenes |
| `host.py` | compiles `rebuild/X96_513/native/cell513.c` for this machine |

Mind the trap: a colour measure that first makes a full-colour picture from the sorted frame has errors of its own (12 % on such lines, with a perfect frame too). `lines.py` compares the values at their own places.

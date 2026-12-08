# X200 Ultra probe v9: vivo key 1 and the state the vivo camera leaves behind

Install `X200PROBE9_UNSIGNED.apk` (`com.xenius.camprobe9`) and run it **twice**, saving `Download/x200probe9.txt`
after each run (the second run overwrites it):

1. **Cold:** reboot, don't open any camera app, run the probe. Send the file.
2. **Warm:** open the vivo camera, take one 50 MP photo with the main camera, close the vivo camera, then run the
   probe. Send the file.

## Why

v8 changed the picture: even the first session failed (main 4/12, tele 3/12), and a stalled burst closes the
session. So "only the first session works" was wrong. What differs is the vivo state at start:

| Run | Keys at start | First burst |
|---|---|---|
| v5 | key1=2 key33=2 | main 12/12 |
| v7 | key1=1 key33=2 | main 12/12 |
| v8 A | key1=0 key33=-1 | main 4/12 |

Setting key 33 to 2 ourselves didn't help (v7/v8). So the good runs probably inherited something from the vivo
camera: key 1, or another vivo key that we haven't read yet.

## What v9 does

- It logs **every vivo key 0–127** (except -1 / -999) at start, before each test and after each test.
- Tests (main unless noted, one 12-frame burst, viewfinder on, frames closed on arrival):

  | T | Setup |
  |---|---|
  | 1 | key 1 = 2 + key 33 = 2 |
  | 2 | key 1 = 1 + key 33 = 2 |
  | 3 | key 33 = 2 only (as in v7/v8) |
  | 4 | tele, key 1 = 2 + key 33 = 2 |

The key dumps of the warm run show what the vivo camera sets. If T1 or T2 gets 12/12 in the cold run, key 1 is the
switch.

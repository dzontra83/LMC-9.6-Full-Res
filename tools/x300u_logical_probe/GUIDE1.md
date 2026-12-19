# X300U logical camera probe 1 (`mklogical1.py`, from front probe 3)

Question: can GCam's port run on logical camera 0 (physical 4 + 3 + 5) and still get per-lens RAW, DCG and 50 MP?
Dump facts (x96cam, 2026-12-19): logical 0 / 2 / 11 = [4 3 5], 10 = [4 3 9]; RAW + LOGICAL_MULTI_CAMERA; activePhysicalId
in results; multi-resolution RAW streams; forceSensorMode a request and session key on 0; 3 / 4 / 5 conflict with 0.
AE compensation step 1/10 EV (range +-40). Camera 7 = rear 5.2 MP colour-sensing camera (2880x1800, RAW 1440x900).

Same sequence as the Xenius 50 MP pull (front probe 3: key40 = 1, vivo session keys, YUV 320x240 companion, 1.5 s AE
warm-up, decision frame, still with still keys + forceSensorMode int[] + manual 30 ms ISO 800); the only change is
`cam` = 0 and the RAW reader's OutputConfiguration bound with `setPhysicalCameraId(phy)`.

| T | camera | RAW bound to | RAW16 | forceSensorMode | recipe |
|---|---|---|---|---|---|
| 1 | 3 | – | 4080x3064 | 17 | control: physical DCG still |
| 2 | 0 | – | 4080x3064 | none | logical default |
| 3 | 0 | 3 | 4080x3064 | none | logical -> main |
| 4 | 0 | 5 | 4080x3072 | none | logical -> tele |
| 5 | 0 | 4 | 4096x3072 | none | logical -> UW |
| 6 | 0 | 3 | 4080x3064 | 17 | logical -> main, DCG |
| 7 | 7 | – | 1440x900 | none | colour-sensing camera |
| 8 | 3 | – | 8192x6144 | 3 | control: physical main 50 MP |
| 9–11 | 0 | 3 / 5 / 4 | 8192x6144 | 3 / 1 / 4 | logical 50 MP |

Risky (50 MP on the logical camera) last: front probe 3 showed a full-size failure can restart the camera provider.
Each test logs configure result, still size / format, exposure, activePhysicalId, physical result ids, dynamic white
and black level, and the native pixel check (max, clipped share, 2x2 quad test).
Build: `OUT=... python3 mklogical1.py` -> unsigned APK (owner signs). Output: Download/x96logical1.txt.

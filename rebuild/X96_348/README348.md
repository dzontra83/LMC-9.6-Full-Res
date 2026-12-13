# X96_348 — main DCG overexposure: post-RAW boost 100

Exact parent: X96_347 (`92ef0c2e…182e`). Only `classes5.dex` changes (`X96V.pv`, startup marker). Default on.

Owner 2026-12-13 11:25: main DCG overexposes in ZSL and HDR+e; tele DCG fine. Log 771887a2: all 11 low-ISO main DCG
shots report `CONTROL_POST_RAW_SENSITIVITY_BOOST = 200` (`X96_162 … refBoost=200`); tele DCG and main non-DCG report
100. GCam applies the post-RAW boost as digital gain after the RAW → main DCG pictures 1 stop brighter than exposed.
(Also seen: the main DCG window shot 11:20:55 clipped → magenta fringes on stems/leaves; the 50 MP shot at 1/480 s had none.)

Change: in `X96V.pv`, main camera (X96ID "3") requests that carry `vivo.control.forceSensorMode` (DCG XML) get
`android.control.postRawSensitivityBoost = 100` — preview / ZSL (intent 1 / 5) and still / HDR+e (intent 2).
Post-RAW boost does not change the RAW. Log once per process: `X96_348 DCG main: post-RAW boost requested 100 (driver reported 200)`.

Test: main DCG ZSL + HDR+e of a bright scene; `X96_162 … refCamera=3 … refBoost=100` and a picture ~1 stop darker.
If refBoost stays 200, the driver ignores the request → next: override the value GCam reads from the results.

`python3 build348.py XENIUS_X96_347_UNSIGNED.apk XENIUS_X96_348_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal.
- classes5 SHA256 `e9cf7099c5cc5550a5d47914ab9e0061e6454b401ffbcdd70f0644729f65f1ec`
- APK SHA256 `785bc25052ffb1ebf94054eacdba639bbacb9a26b169ba2471b1d6e9883fed11`
Unsigned; the owner signs.

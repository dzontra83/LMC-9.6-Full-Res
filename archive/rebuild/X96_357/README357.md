# X96_357 — noise-model cuts off by default (267 ZSL scaling, 243 HDR+e daylight x0.5)

Exact parent: X96_356 (`30098d98…ff868`). Only `classes5.dex` changes (`acquire.nzw267`, `acquire.apply`, startup marker).

Owner 2026-12-14: colour blotches in dark areas at ISO 400–900 ("insufficient noise model coeff"). Logs showed the 50 MP
noise model GCam receives is too low (stock S ~0.6–1.1e-3 vs measured ~2e-3), and 267 scaled it down further in ZSL
(S x~0.47, O x~0.22); 243 halves it in HDR+e daylight. Owner tested both `_off` markers, then asked for them as default.
Noise strength itself is now tuned in the LMC XML (Grain Intensity / Shadow Cleanliness / Dynamic ISO noise model).

| | 356 default | 357 default | old behaviour back with |
|---|---|---|---|
| 267 ZSL profile follows frame ISO | on | **off** | `Download/x96_noiseiso267_on.txt` |
| 243 HDR+e daylight noise x0.5 | on | **off** | `Download/x96_hdrenoise243_on.txt` |

242's night HDR+e x0.5 is unchanged. Implementation: marker strings renamed to `*_on.txt` and the branch after `flag154`
flipped (`if-nez` → `if-eqz`) in both places; nothing else.

`python3 build357.py XENIUS_X96_356_UNSIGNED.apk XENIUS_X96_357_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); all other methods equal; APK CRC, byte equality, alignment PASS.
- classes5 SHA256 `0ac23ac7d83d41f14ba3f77521fd333ffd033fdc004d732d844f8d6aad97f182`
- APK SHA256 `780880d38e16a357e502168959cf1fb50b581ecf8016551787c0f92baeb73bf3`

# gcam_shotlog — GCam's own processing report from a JPEG

Every GCam HDR+ JPEG carries GCam's report of how it was made (extended XMP `GCamera:HdrPlusMakernote`, obfuscated
with xorshift64* and gzipped protobuf). It is the most direct evidence we have of what GCam really did:

- which library ran (`Gcam version: 1.0.J0qZ96xxx` = the J0qZ custom lib; a plain number = the APK's stock lib),
- tuning / sensor ID (`sensor ID 14` = what the GID14 patcher tables apply to),
- merge method and frame count, base frame, SNR estimates,
- **black levels and noise model at FinishRaw**, WB channel gains, LTM / dehaze / HDR gain,
- per frame (`--frames`): exposure, analog / digital gain, black level, noise model S / O.

```sh
python3 -I tools/gcam_shotlog/gcam_shotlog.py IMG_x.jpg --frames      # writes IMG_x.jpg.shotlog.txt next to it
```

How it solved things (Dec 2026):
- X96_375: Martin's purple DCG night shadows — report showed `Black levels at FinishRaw: {1024 …}` (XML manual black)
  while the tele DCG driver black is 1028–1030.75.
- Motion profile photos 4× smaller — report showed `Gcam version: 1.0.695519190` (stock lib) instead of J0qZ: LMC
  loads the library at app start from a per-profile key (see the X96_378 handoff).

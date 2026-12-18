# X96_306 — per-camera active RAW50 geometry

Exact X96_305 helper as parent (305 was exact 292 capture baseline plus the optional first-shot key40 gate). Existing 8192×6144 GPU_DATA_BUFFER ImageReader and native pool remain allocated at the working dimensions, but the pixels delivered to GCam describe only the active area. The HAL allocation is not itself the sensor's valid photosite rectangle.

| Camera | GCam active dimensions | RAW10 packed row stride | RAW16 source/pool row stride |
|---|---|---|---|
| ID3 main | 8160×6128 | 10200 | 16384 (or original plane stride for direct wrapper) |
| ID4 UW | 8192×6144 | 10240 | 16384 |
| ID5 tele | 8160×6144 | 10200 | 16384 (or original plane stride for direct wrapper) |
| ID9 TC | 8160×6144 | 10200 | 16384 (or original plane stride for direct wrapper) |

Evidence: X96_215/216 edge probes and the owner's December 10 Camera2 logs (max array 16320×12256 main; 8192×6144 UW; 16320×12288 tele and TC). ID9 geometry also follows the existing 5/9 tele alias; independently inspect real TC RAW pixels during device testing. The original physical stream dimensions are still logged as 8192×6144. Do not mistake this for the dimensions of the frames handed to GCam.

Changes: StaticMetadata pixel array, active area and maximum RAW dimensions; X96F/R/U store per-frame width and height, X96P/Q expose actual stride and bounded direct buffer views; SR/GR/ER packing uses correct width and height; SR/GR pass actual geometry to defects/highlights/probes; main hot-pixel pass bounds are corrected. The legacy edge-fill calls are removed and edge215 is inert. RAW16 GR1/SR1 main and tele use the existing RAW16 wrapper rather than returning padded Lpng directly; this changes GCam input from hardware-backed to plane-backed on those paths, a device-test risk. RAW16 stride is intentionally not confused with active width. ER native remosaic already processes the active region and writes to aligned pool. 273 failure stand-in still exists (synthetic 2x binned frame, view shifted to active origin); unexpected-stride/exception recovery may fall back to original input. No final JPEG crop, rescale, exposure, AF, noise, sensor mode or native-library changes. Geometry is only used by the existing 50 MP path. 305 experimental toggle retained.

Test: clear x96.txt, disable experimental gate for initial control, select 50 MP GR1, shoot main portrait and landscape, UW, tele, TC; inspect original JPEG dimensions and edge strip; then SR1, GR3/SR3 and ER, ZSL and HDR+e, check 12 MP unchanged. New log: `X96_306 RAW50 active metadata width=8160 height=6128` (camera-specific) and `X96_306 RAW16 active wrapper; HAL stride retained`. No `X96_216 EDGE_FILL` should appear. Send original JPEGs plus local Download/x96.txt; GCam may still apply its own crop, output size or reject a different logical size/stride. No on-device or ART verifier validation was possible.

Build against exact 292 unsigned APK and exact 305 DEX patch (extract helper as base.dex):
```
unzip -p XENIUS_X96_305_DEX_PATCH.zip classes5.dex > base.dex
python build306.py XENIUS_X96_292_UNSIGNED.apk XENIUS_X96_306_UNSIGNED.apk
python test306.py
python geometry_test306.py
```
The 305 parent DEX SHA256 is b4a5695a668df671b55cb30ec6d3836a95b161f1e0447878f38b1cf489c323ca. 306 DEX SHA256 2bcc041ff4ad0d88260eef6e76348684f60fc1cd01b3c577af5c9817e97a08cc. 306 full APK SHA256 b4cf5af46427f290d2a663a8cfafadc2f15880dbbfde1ee7b8ca4a84230de64b.

Validation: all 2563 APK entries compared, CRC and alignment pass, only classes5.dex changed; 23 expected methods changed and ten fields added, normalized remaining methods equal to exact 305; field table/membership, checksums, branches, try ranges and invoke bounds pass. Host mock interpreter executed actual wrapper instructions for each camera, checking rect, dimensions, stride, bounded buffer sizes and stand-in offset; all pass. Host tests cannot establish Android runtime, real camera output or GCam native acceptance.

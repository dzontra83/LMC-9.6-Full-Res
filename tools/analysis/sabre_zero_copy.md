# "SABRE: … Zero copy not supported. gpu_stride(64) != stride(1)" (2026-12-07)

We counted these errors in four owner logs (118 in all). **Every one came from a GR1 shot.** GR1 is the only 50 MP
mode that uses Sabre (`merge_method_override 1`). ER, SR and GR3 use merge 3 and never reach this code.

In GR1, `mg` returns GCam's own camera frame unchanged (RAW16 as delivered, QSC in place). GCam's `Lpng.f()` returns
that frame's real HardwareBuffer, and `ila.n` passes it to `nativeAddPayloadFrame` (`getAHardwareBufferPtr`). Our
X96F / X96R wrappers return no HardwareBuffer, but GR1 doesn't use them.

## What libgcastartup does (LMC 9.6 base APK)

The check is in `input_frame_aion.cc:34`, function at 0x361dfbc, called from `hardware_buffer_map.cc` at 0x3491ef8:

- It reads the input frame's buffer description at +0x8d8. If that is null, the stride defaults to 1.
- The GPU stride is computed at 0x5517a60 as `AlignUp(stride, 64)`. With a stride of 1 that is 64, so 64 ≠ 1 and
  zero copy is refused.
- For these RAW16 frames the description is never set, even though a HardwareBuffer is passed. The log's
  `stride(1)` is that default.
- Sabre then takes its fallback path (0x348d600) and works from the CPU view.

Sabre's own HardwareBuffer helper (0x34a992c) also accepts only RGBA/RGBX/RGB888, RGBA_FP16, BLOB and R8 formats, not
RAW16. That fits with zero copy not being set up for camera RAW16 frames.

## Conclusion

This is GCam's normal fallback for RAW16 input to Sabre, not something our code causes. The only lever we have is
the usage flags of the 50 MP RAW reader (now `1 << 24`, GPU_DATA_BUFFER). Whether those flags affect the description
is unproven, and changing them could break the 50 MP stream in every mode. Not changed. The cost is one copy per
frame, in GR1 only.

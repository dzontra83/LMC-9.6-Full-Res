# Xenius X96 build 403 — AF 9.7 temperature feed investigation

## Inputs and identity
Existing extracted com.vivo.stats.af_9.7.so, SHA-256
5cd7c490b8bc8e7c3d66350d0b30277fb90fdcb10eed1fec85c49508209ec14a.
Executable ELF PT_LOAD has identical file offset and virtual address. All offsets below are file offsets suitable for uprobes on this exact binary.
Tuning binaries from X300U_camera_research_02.tar.gz.
Prior runtime traces x96limit_32453.txt (Xenius) and x96limit_4760.txt (stock).

## Verified binary findings

- 0x79754 calls af_util_get_lens_sag_compensation.
- 0x79758–0x79760 loads a signed 32-bit field from AF context +0x7dfbc.
- 0x79764 subtracts the field from the gravity/sag output.
- 0x79778–0x79788 calculates and checks the upper allowed target: hi - sag + field.
- In af_process_frame, 0x9c7d0/0x9c7d8 establish x23 = context +0x7df58. 0x9c878 calls af_util_get_temperature_compensation (PLT 0xf39d0, export 0x416c8, implementation 0xb1000). 0x9c87c writes w0 at [x23,#0x64], i.e. context +0x7dfbc. This is the identified direct writer and explains the field's actual meaning.
- af_single_if_link at 0x44678 and 0xa10a0 exposes a pointer to this field in a linked child structure at +0x16c8. Indirect/whole-structure writes cannot be excluded by the static offset scan. The scan is not proof of exhaustive aliases.
- The temperature input itself is a different field, context +0x3e84. Initialization at 0x44a30/0x44a58 writes -1000 (sentinel). af_core_set_param's jump table at 0x10bd0 maps tag 41 (0x29) to branch 0x45df0. 0x45df4 reads parameter +8, and 0x45e14 stores it into context +0x3e84. Log string at 0x290df: "temperature %d".
- The compensation helper loads tuning pointer at context +0xc5c8, enable byte at tuning +0x15fc, temperature base/gap/ratio at +0x1600/+0x1604/+0x1608. It returns zero if disabled, sentinel -1000 or outside [-100,100]. Otherwise ARM64 FMSUB and FCVTZS implement the signed, truncated calculation:
  - T > base+gap: trunc(-ratio*(T-base-gap)).
  - T < base-gap: trunc(-ratio*(T-base+gap)).
  - Otherwise: 0.
- Standard IMX09E tuning object's file offset 0xc000 has enabled=1, base=34, gap=3, ratio=-6.0, upper=4000, lower=-2550, defocus max=4095. Other standard enabled profiles have the same thermal constants but upper=4096. The extracted thirdparty object at 0xc000 disables compensation, as does the engineer object at 0xc000.
- Static standard object with upper=4000 matches the recorded limit, but actual runtime selected object must still be established.

## Verified trace comparison
| | Xenius | Stock |
|---|---:|---:|
| Gate samples | 945 | 951 |
| Compensation values | -186 (945) | -12 (260), -6 (691) |
| Configured upper target | 4000 | 4000 |
| Effective upper target range | 3812–3823 | 3987–3995 |
| Outside-target rejection records | 382 | 50 |
| Fraction | 40.42% | 5.26% |

Difference in rejection rates is descriptive, not a controlled causal estimate: framing, temperature, and scene may differ.

## Predicted internal inputs
For that standard tuning profile, below 31, compensation = 6*(T-31). Therefore -186 corresponds exactly to T=0, -12 to T=29, -6 to T=30. This is a strong inference, not yet a runtime measurement of the actual temperature input or physical sensor temperature. The zero could be missing/default metadata, different use-case initialization, wrong sensor selection or another producer issue. None is proven yet.

## Next test (no APK)
Use X96_AF97_Temperature.sh before opening Xenius, Smart AF OFF, Full logging, 35 mm main, landscape distant subject for the 60-second window. It captures initialization, tag 41 setter, calculation inputs, exact compensation store, gate and rejection. An optional filtered entry probe records the caller before PAC if the device supports registration; provider map snapshots allow mapping caller addresses. Read-only sysfs thermal snapshots give raw values, not assumed units. The existing Vivo camera_config.xml maps internal camera id 0/main to cam_thermal_sensor0, id 2/wide to sensor2, id 3/tele to sensor3, id 4/etele to sensor4; these are not assumed to equal public Camera2 IDs.

The script guards the exact binary hash, verifies root and enforcing, uses its own tracefs instance/group, and removes only its own probes and instance on normal or trapped exit. Uprobes are transient instrumentation; they cause runtime breakpoint overhead and may be unsupported at individual instructions. Syntax checked with sh -n; actual device registration and capture not yet verified. No build, system property, vendor file, firmware, camera request or SELinux changes.

## Fix direction
If runtime confirms tag 41 supplies zero in Xenius while stock supplies 29/30 under comparable temperatures, trace the caller to the upstream producer and correct the temperature source/propagation using a supported route if available. Do not hardcode 29 or force the stock tuning, bypass rejection, or change firmware. If the upstream temperature producer cannot be controlled via the app, investigate a safe app-level fallback only after establishing causality. No fix has yet been tested.

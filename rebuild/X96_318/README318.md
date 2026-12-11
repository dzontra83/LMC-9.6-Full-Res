# X96_318 — tell the camera how the phone is held (landscape AF test)

Parent: exact X96_317 (`e7e01bb5…529c`). Only classes5.dex changes.

## Why
vivo's stock camera (`ImageRotationAddition.updateDeviceOrientation`) re-submits its **preview** request with
`android.jpeg.orientation = (sensorOrientation + deviceOrientation) % 360` every time the phone turns. GCam's activity is
portrait-locked (log: `orientation=1 rotation=0` always) and never puts the physical rotation into preview requests;
RawR/Ray likely don't either. With `key40=1` the HAL runs vivo-camera behaviour. Landscape AF trouble on all three
third-party apps, portrait fine, and nothing on OPPO fits a missing "how is the phone held" input. 316's
`advance_fullsize` was sent on device (log cb402716) and changed nothing.
Ruled out in VivoCamera.apk: laser data (HAL→app result only), `vivoSetAccelerometerData/GyroData` (panorama JNI only),
`vivo.control.deviceOrientation` (3rd-party algo result tag only).

## What (opt-in: Experimental item 6 / `Download/x96_ori318_on.txt`)
- `LX96V.sm` (each main preview result): registers once an accelerometer listener — GCam's own public class `idz`
  (implements SensorEventListener, `onSensorChanged` stores `values[0]` in field `l`), created and registered by
  reflection. x is snapped to device orientation 90 (x < −6 m/s²), 270 (x > 6), 0 (|x| < 3), else unchanged. On a
  change: `X96_318 device orientation=N` and `LX96V.ri()` re-sends the viewfinder request (like stock's submitParam).
- `LX96V.ov` (each main preview builder): sets `android.jpeg.orientation = (90 + device) % 360` (main sensor 90°) and
  logs `X96_318 preview android.jpeg.orientation=J (was OLD) device=N` when the value changes.
- `acquire.stopGyro205`: unregisters (`X96_318 accelerometer listener removed`). Regs 3→8, outs 2→3 (reloc306 got OUTS).
- Menu item 6 + `marker153` list entry.

## Checks
Methods equal; only sm, ov, stopGyro205, two X96E onClick and marker153 changed; branches on instructions; tyck 0;
disassembly read (float constants −6/6/3/−3); APK byte equality/alignment; reproducible.
- classes5 `ea69839456fcf591921d57616d8fb47193a6434f0377f2b788ffa31efc77970a`
- APK (unsigned) `ba2fa4a174214477004ebfdfd2faedc888368dc9355ab9f7e270eb522ab607ee`

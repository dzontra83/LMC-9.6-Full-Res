# Building

APKs are not stored here. Each build folder has a script that patches the **exact parent APK** (it checks the hashes), prints the SHA-256 of the result and gives the same file every time; the owner signs it.
Needs Python 3, a JDK 17 or newer, `apktool.jar` 2.12.1 (it brings smali / baksmali), and clang with ld.lld (LLVM 18) for the builds with native code. `sh java/build.sh d8.jar apktool.jar` in a build folder turns its `java/src` into `smali/` again; the smali is in the repository, so this is only needed after a change. From 533 on `sh java/build.sh` needs only a JDK: `tools/dex/java2smali.py` turns the class files into smali.

From the repository root, with the exact unsigned 446c APK (each script checks its parent's hashes):

```sh
python3 rebuild/X96_448/build448b.py XENIUS_X96_446c_UNSIGNED.apk XENIUS_X96_448b_UNSIGNED.apk
python3 rebuild/X96_448/build448d.py XENIUS_X96_448b_UNSIGNED.apk XENIUS_X96_448d_UNSIGNED.apk
python3 rebuild/X96_449/build449.py  XENIUS_X96_448d_UNSIGNED.apk XENIUS_X96_449_UNSIGNED.apk
python3 rebuild/X96_449/build449c.py XENIUS_X96_449_UNSIGNED.apk  XENIUS_X96_449c_UNSIGNED.apk
python3 rebuild/X96_451/build451.py  XENIUS_X96_449c_UNSIGNED.apk XENIUS_X96_451_UNSIGNED.apk
python3 rebuild/X96_452/build452.py  XENIUS_X96_451_UNSIGNED.apk XENIUS_X96_452_UNSIGNED.apk
python3 rebuild/X96_455/build455.py  XENIUS_X96_452_UNSIGNED.apk XENIUS_X96_455_UNSIGNED.apk   # 453 / 454 superseded
python3 rebuild/X96_457/build457.py  XENIUS_X96_455_UNSIGNED.apk XENIUS_X96_457_UNSIGNED.apk   # 456 superseded, 457 not a parent of 458
python3 rebuild/X96_458/build458.py  XENIUS_X96_455_UNSIGNED.apk XENIUS_X96_458_UNSIGNED.apk
python3 rebuild/X96_459/build459.py  XENIUS_X96_458_UNSIGNED.apk XENIUS_X96_459_UNSIGNED.apk
python3 rebuild/X96_460/build460.py  XENIUS_X96_459_UNSIGNED.apk XENIUS_X96_460_UNSIGNED.apk
python3 rebuild/X96_461/build461.py  XENIUS_X96_460_UNSIGNED.apk XENIUS_X96_461_UNSIGNED.apk
python3 rebuild/X96_462/build462.py  XENIUS_X96_461_UNSIGNED.apk XENIUS_X96_462_UNSIGNED.apk
python3 rebuild/X96_463/build463.py  XENIUS_X96_462_UNSIGNED.apk XENIUS_X96_463_UNSIGNED.apk
python3 rebuild/X96_464/build464.py  XENIUS_X96_463_UNSIGNED.apk XENIUS_X96_464_UNSIGNED.apk
python3 rebuild/X96_465/build465.py  XENIUS_X96_464_UNSIGNED.apk XENIUS_X96_465_UNSIGNED.apk
python3 rebuild/X96_466/build466.py  XENIUS_X96_465_UNSIGNED.apk XENIUS_X96_466_UNSIGNED.apk
python3 rebuild/X96_467/build467.py  XENIUS_X96_466_UNSIGNED.apk XENIUS_X96_467_UNSIGNED.apk apktool.jar
python3 rebuild/X96_468/build468.py  XENIUS_X96_467_UNSIGNED.apk XENIUS_X96_468_UNSIGNED.apk apktool.jar
python3 rebuild/X96_469/build469.py  XENIUS_X96_468_UNSIGNED.apk XENIUS_X96_469_UNSIGNED.apk apktool.jar
python3 rebuild/X96_470/build470.py  XENIUS_X96_469_UNSIGNED.apk XENIUS_X96_470_UNSIGNED.apk apktool.jar
python3 rebuild/X96_471/build471.py  XENIUS_X96_470_UNSIGNED.apk XENIUS_X96_471_UNSIGNED.apk apktool.jar
python3 rebuild/X96_472/build472.py  XENIUS_X96_471_UNSIGNED.apk XENIUS_X96_472_UNSIGNED.apk apktool.jar
python3 rebuild/X96_473/build473.py  XENIUS_X96_472_UNSIGNED.apk XENIUS_X96_473_UNSIGNED.apk apktool.jar
python3 rebuild/X96_475/build475.py  XENIUS_X96_473_UNSIGNED.apk XENIUS_X96_475_UNSIGNED.apk apktool.jar
python3 rebuild/X96_476/build476.py  XENIUS_X96_475_UNSIGNED.apk XENIUS_X96_476_UNSIGNED.apk apktool.jar
python3 rebuild/X96_477/build477.py  XENIUS_X96_476_UNSIGNED.apk XENIUS_X96_477_UNSIGNED.apk apktool.jar
python3 rebuild/X96_478/build478.py  XENIUS_X96_477_UNSIGNED.apk XENIUS_X96_478_UNSIGNED.apk apktool.jar
python3 rebuild/X96_479/build479.py  XENIUS_X96_478_UNSIGNED.apk XENIUS_X96_479_UNSIGNED.apk apktool.jar
python3 rebuild/X96_480/build480.py  XENIUS_X96_479_UNSIGNED.apk XENIUS_X96_480_UNSIGNED.apk apktool.jar
python3 rebuild/X96_481/build481.py  XENIUS_X96_480_UNSIGNED.apk XENIUS_X96_481_UNSIGNED.apk apktool.jar
python3 rebuild/X96_482/build482.py  XENIUS_X96_481_UNSIGNED.apk XENIUS_X96_482_UNSIGNED.apk apktool.jar
python3 rebuild/X96_483/build483.py  XENIUS_X96_482_UNSIGNED.apk XENIUS_X96_483_UNSIGNED.apk apktool.jar
python3 rebuild/X96_484/build484.py  XENIUS_X96_483_UNSIGNED.apk XENIUS_X96_484_UNSIGNED.apk apktool.jar
python3 rebuild/X96_485/build485.py  XENIUS_X96_484_UNSIGNED.apk XENIUS_X96_485_UNSIGNED.apk apktool.jar
python3 rebuild/X96_486/build486.py  XENIUS_X96_485_UNSIGNED.apk XENIUS_X96_486_UNSIGNED.apk apktool.jar
python3 rebuild/X96_487/build487.py  XENIUS_X96_486_UNSIGNED.apk XENIUS_X96_487_UNSIGNED.apk apktool.jar
python3 rebuild/X96_488/build488.py  XENIUS_X96_487_UNSIGNED.apk XENIUS_X96_488_UNSIGNED.apk apktool.jar
python3 rebuild/X96_489/build489.py  XENIUS_X96_488_UNSIGNED.apk XENIUS_X96_489_UNSIGNED.apk apktool.jar
python3 rebuild/X96_490/build490.py  XENIUS_X96_489_UNSIGNED.apk XENIUS_X96_490_UNSIGNED.apk apktool.jar   # also clang, ld.lld, llvm-objcopy, readelf
python3 rebuild/X96_491/build491.py  XENIUS_X96_490_UNSIGNED.apk XENIUS_X96_491_UNSIGNED.apk apktool.jar
python3 rebuild/X96_492/build492.py  XENIUS_X96_491_UNSIGNED.apk XENIUS_X96_492_UNSIGNED.apk apktool.jar
python3 rebuild/X96_493/build493.py  XENIUS_X96_492_UNSIGNED.apk XENIUS_X96_493_UNSIGNED.apk apktool.jar
python3 rebuild/X96_494/build494.py  XENIUS_X96_493_UNSIGNED.apk XENIUS_X96_494_UNSIGNED.apk apktool.jar
python3 rebuild/X96_495/build495.py  XENIUS_X96_494_UNSIGNED.apk XENIUS_X96_495_UNSIGNED.apk apktool.jar
python3 rebuild/X96_496/build496.py  XENIUS_X96_495_UNSIGNED.apk XENIUS_X96_496_UNSIGNED.apk apktool.jar
python3 rebuild/X96_497/build497.py  XENIUS_X96_496_UNSIGNED.apk XENIUS_X96_497_UNSIGNED.apk apktool.jar
python3 rebuild/X96_498/build498.py  XENIUS_X96_497_UNSIGNED.apk XENIUS_X96_498_UNSIGNED.apk apktool.jar
python3 rebuild/X96_499/build499.py  XENIUS_X96_498_UNSIGNED.apk XENIUS_X96_499_UNSIGNED.apk apktool.jar
python3 rebuild/X96_500/build500.py  XENIUS_X96_499_UNSIGNED.apk XENIUS_X96_500_UNSIGNED.apk apktool.jar
python3 rebuild/X96_501/build501.py  XENIUS_X96_500_UNSIGNED.apk XENIUS_X96_501_UNSIGNED.apk apktool.jar
python3 rebuild/X96_502/build502.py  XENIUS_X96_501_UNSIGNED.apk XENIUS_X96_502_UNSIGNED.apk apktool.jar
python3 rebuild/X96_503/build503.py  XENIUS_X96_502_UNSIGNED.apk XENIUS_X96_503_UNSIGNED.apk apktool.jar
python3 rebuild/X96_504/build504.py  XENIUS_X96_503_UNSIGNED.apk XENIUS_X96_504_UNSIGNED.apk apktool.jar
python3 rebuild/X96_505/build505.py  XENIUS_X96_504_UNSIGNED.apk XENIUS_X96_505_UNSIGNED.apk apktool.jar
python3 rebuild/X96_506/build506.py  XENIUS_X96_505_UNSIGNED.apk XENIUS_X96_506_UNSIGNED.apk apktool.jar
python3 rebuild/X96_507/build507.py  XENIUS_X96_506_UNSIGNED.apk XENIUS_X96_507_UNSIGNED.apk apktool.jar
python3 rebuild/X96_508/build508.py  XENIUS_X96_507_UNSIGNED.apk XENIUS_X96_508_UNSIGNED.apk apktool.jar
python3 rebuild/X96_509/build509.py  XENIUS_X96_508_UNSIGNED.apk XENIUS_X96_509_UNSIGNED.apk apktool.jar
python3 rebuild/X96_510/build510.py  XENIUS_X96_509_UNSIGNED.apk XENIUS_X96_510_UNSIGNED.apk apktool.jar
python3 rebuild/X96_511/build511.py  XENIUS_X96_510_UNSIGNED.apk XENIUS_X96_511_UNSIGNED.apk apktool.jar
python3 rebuild/X96_512/build512.py  XENIUS_X96_511_UNSIGNED.apk XENIUS_X96_512_UNSIGNED.apk apktool.jar
python3 rebuild/X96_513/build513.py  XENIUS_X96_512_UNSIGNED.apk XENIUS_X96_513_UNSIGNED.apk apktool.jar
python3 rebuild/X96_514/build514.py  XENIUS_X96_513_UNSIGNED.apk XENIUS_X96_514_UNSIGNED.apk apktool.jar
python3 rebuild/X96_515/build515.py  XENIUS_X96_514_UNSIGNED.apk XENIUS_X96_515_UNSIGNED.apk apktool.jar
python3 rebuild/X96_516/build516.py  XENIUS_X96_515_UNSIGNED.apk XENIUS_X96_516_UNSIGNED.apk   # no apktool.jar, no JDK: tools/dex/pysmali.py
python3 rebuild/X96_517/build517.py  XENIUS_X96_516_UNSIGNED.apk XENIUS_X96_517_UNSIGNED.apk   # the same
python3 rebuild/X96_518/build518.py  XENIUS_X96_517_UNSIGNED.apk XENIUS_X96_518_UNSIGNED.apk   # the same
python3 rebuild/X96_519/build519.py  XENIUS_X96_518_UNSIGNED.apk XENIUS_X96_519_UNSIGNED.apk   # clang and ld.lld from here to 530; no apktool.jar, no JDK
python3 rebuild/X96_520/build520.py  XENIUS_X96_519_UNSIGNED.apk XENIUS_X96_520_UNSIGNED.apk
python3 rebuild/X96_521/build521.py  XENIUS_X96_520_UNSIGNED.apk XENIUS_X96_521_UNSIGNED.apk
python3 rebuild/X96_522/build522.py  XENIUS_X96_521_UNSIGNED.apk XENIUS_X96_522_UNSIGNED.apk
python3 rebuild/X96_523/build523.py  XENIUS_X96_522_UNSIGNED.apk XENIUS_X96_523_UNSIGNED.apk
python3 rebuild/X96_524/build524.py  XENIUS_X96_523_UNSIGNED.apk XENIUS_X96_524_UNSIGNED.apk   # not for use, only the parent of 525
python3 rebuild/X96_525/build525.py  XENIUS_X96_524_UNSIGNED.apk XENIUS_X96_525_UNSIGNED.apk
python3 rebuild/X96_526/build526.py  XENIUS_X96_525_UNSIGNED.apk XENIUS_X96_526_UNSIGNED.apk
python3 rebuild/X96_527/build527.py  XENIUS_X96_526_UNSIGNED.apk XENIUS_X96_527_UNSIGNED.apk
python3 rebuild/X96_528/build528.py  XENIUS_X96_527_UNSIGNED.apk XENIUS_X96_528_UNSIGNED.apk
python3 rebuild/X96_529/build529.py  XENIUS_X96_528_UNSIGNED.apk XENIUS_X96_529_UNSIGNED.apk
python3 rebuild/X96_530/build530.py  XENIUS_X96_529_UNSIGNED.apk XENIUS_X96_530_UNSIGNED.apk
python3 rebuild/X96_531/build531.py  XENIUS_X96_530_UNSIGNED.apk XENIUS_X96_531_UNSIGNED.apk   # 531 and 532: no native code
python3 rebuild/X96_532/build532.py  XENIUS_X96_531_UNSIGNED.apk XENIUS_X96_532_UNSIGNED.apk
python3 rebuild/X96_533/build533.py  XENIUS_X96_532_UNSIGNED.apk XENIUS_X96_533_UNSIGNED.apk   # clang and ld.lld again; only the parent of 534
python3 rebuild/X96_534/build534.py  XENIUS_X96_533_UNSIGNED.apk XENIUS_X96_534_UNSIGNED.apk
# OPPO Find X9 Ultra: from X96_499, then each on the one before, 017 to 029
python3 rebuild/X9U_016/build016.py  XENIUS_X96_499_UNSIGNED.apk XENIUS_X9U_016_UNSIGNED.apk apktool.jar
python3 rebuild/X9U_017/build017.py  XENIUS_X9U_016_UNSIGNED.apk XENIUS_X9U_017_UNSIGNED.apk apktool.jar
# vivo X200 Ultra
python3 rebuild/X200U_V3_0/build200.py  XENIUS_X96_499_UNSIGNED.apk XENIUS_X200U_V3_0_UNSIGNED.apk apktool.jar
```

474 (from 473) is not a parent of any later build, but the scripts of 478 and 479 read its shader text.

- Parent chain for X96: 404 → … → 423 → 424–442 (soft lens switch) → 443 → 444 → 445d → 446c → 448b → 448d → 449 →
  449c → 451 → 452 → 455 → 458 → … → 473 → 475 → … → 515 → … → 518 → … → **534**. Each folder: build script(s), `SHA256SUMS.txt`, patch sources.
- Scripts assert the parent dex hashes, compare every unchanged method with the parent, and repack with all other APK
  entries byte-identical. Existing code is patched with `reloc306.py` (insert / replace bytecode blocks); new classes
  (`classes8.dex`: zoom chain) are generated with `tools/dex/xasm.py`. Checkers: `tools/dex/` (`tyck`, `outsck`,
  `dexlayck`, `refck`, since 531 `accck`: may this class call that method).

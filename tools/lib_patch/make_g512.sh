#!/system/bin/sh
# X96 / J0qZ96x GCam library: Tuning max_overall_gain 102 -> 512 (float at file offset 0x6AB7D4, .rodata pair
# (16.6, 102.0) loaded by the tuning constructor at 0x54B68A0 into Tuning +0x1F8 / +0x1FC).
# LMC loads the profile's Custom Library from /sdcard/LMC/9.6/LIB and copies it to files/ on every start, so patch a
# copy there and select it per profile (Settings -> Photo Processing -> Library Settings -> Custom Library).
# Original bytes 00 00 cc 42 (102.0). 512.0 = 00 00 00 44, 256.0 = 00 00 80 43.
cd /sdcard/LMC/9.6/LIB || exit 1
cp J0qZ96x.so J0qZ96x_g512.so
printf "\000\000\000\104" | dd of=J0qZ96x_g512.so bs=1 seek=$((0x6AB7D4)) conv=notrunc 2>/dev/null
dd if=J0qZ96x_g512.so bs=4 skip=$((0x6AB7D4/4)) count=1 2>/dev/null | od -An -tx1   # expect 00 00 00 44

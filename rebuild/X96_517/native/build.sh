#!/bin/sh
# ae517.c -> OUT.bin (the code that goes to 0x269900 of libx96cfa187.so) and OUT.elf (its symbols). Needs clang, ld.lld, llvm-objcopy.   sh build.sh OUT
set -eu
cd "$(dirname "$0")"; O=$1
clang --target=aarch64-linux-android29 -Os -fPIC -ffreestanding -fno-builtin -fno-stack-protector -nostdlib -fno-vectorize -fno-slp-vectorize -fno-unroll-loops -mno-outline-atomics -fno-asynchronous-unwind-tables -fno-strict-aliasing -Wall -Werror -c ae517.c -o "$O.o"
ld.lld -T ae517.ld --no-undefined -e d484 -o "$O.elf" "$O.o"; llvm-objcopy -O binary --only-section=.text "$O.elf" "$O.bin"; rm "$O.o"

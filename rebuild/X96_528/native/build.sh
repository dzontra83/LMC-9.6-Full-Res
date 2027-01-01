#!/bin/sh
# ae528.c -> OUT.bin (the code that goes to 0x269900 of libx96cfa187.so) and OUT.elf (its symbols); fin528.c -> libx96fin507.so (the name of 507 stays; no imports, 16 KB pages). Needs clang, ld.lld, llvm-objcopy (LLVM 18).   sh build.sh OUT [FIN.so]
set -eu
cd "$(dirname "$0")"; O=$1
clang --target=aarch64-linux-android29 -Os -fPIC -ffreestanding -fno-builtin -fno-stack-protector -nostdlib -fno-vectorize -fno-slp-vectorize -fno-unroll-loops -mno-outline-atomics -fno-asynchronous-unwind-tables -fno-strict-aliasing -Wall -Werror -c ae528.c -o "$O.o"
ld.lld -T ae528.ld --no-undefined -e d484 -o "$O.elf" "$O.o"; llvm-objcopy -O binary --only-section=.text "$O.elf" "$O.bin"; rm "$O.o"
[ $# -lt 2 ] || clang --target=aarch64-linux-android29 -march=armv8.2-a+dotprod -O3 -ffast-math -fPIC -ffreestanding -fno-builtin -fno-math-errno -fno-stack-protector -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -fno-asynchronous-unwind-tables -fno-ident -Wall -Werror -Wno-misleading-indentation -Wno-bitwise-instead-of-logical \
  -Wl,-soname,libx96fin507.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -Wl,--build-id=none -Wl,--no-undefined -s -o "$2" fin528.c

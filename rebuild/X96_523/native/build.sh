#!/bin/sh
# light523.c -> libx96light521.so, fin523.c -> libx96fin507.so (the names of 521 and 507 stay). No imports, 16 KB pages. Needs clang and ld.lld (LLVM 18).   sh build.sh LIGHT.so [FIN.so]
set -eu
cd "$(dirname "$0")"
clang --target=aarch64-linux-android29 -march=armv8.2-a+fp16 -O3 -ffast-math -fPIC -ffreestanding -fno-builtin -fno-math-errno -fno-stack-protector -mno-outline-atomics -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -fno-asynchronous-unwind-tables -fno-ident -fno-strict-aliasing -Wall -Werror -Wno-misleading-indentation \
  -Wl,-soname,libx96light521.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -Wl,--build-id=none -Wl,--no-undefined -s -o "$1" light523.c
[ $# -lt 2 ] || clang --target=aarch64-linux-android29 -march=armv8.2-a+dotprod -O3 -ffast-math -fPIC -ffreestanding -fno-builtin -fno-math-errno -fno-stack-protector -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -fno-asynchronous-unwind-tables -fno-ident -Wall -Werror -Wno-misleading-indentation -Wno-bitwise-instead-of-logical \
  -Wl,-soname,libx96fin507.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -Wl,--build-id=none -Wl,--no-undefined -s -o "$2" fin523.c

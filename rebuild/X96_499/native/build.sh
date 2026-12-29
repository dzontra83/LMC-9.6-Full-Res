#!/bin/sh
# str498.c -> libx96str498.so. No imports, 16 KB pages. Needs clang and ld.lld (LLVM 18).   sh build.sh OUT.so
set -eu
cd "$(dirname "$0")"
clang --target=aarch64-linux-android29 -march=armv8.2-a -O3 -fPIC -ffreestanding -fno-builtin -fno-stack-protector -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -fno-asynchronous-unwind-tables -fno-ident -Wall -Werror -Wno-misleading-indentation -Wframe-larger-than=300000 \
  -Wl,-soname,libx96str498.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -Wl,--build-id=none -Wl,--no-undefined -s -o "$1" str498.c

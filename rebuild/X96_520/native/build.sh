#!/bin/sh
# tone520.c -> libx96tone520.so. No imports, 16 KB pages. Needs clang and ld.lld (LLVM 18).   sh build.sh OUT.so
set -eu
cd "$(dirname "$0")"
clang --target=aarch64-linux-android29 -march=armv8.2-a+dotprod -O3 -ffast-math -fPIC -ffreestanding -fno-builtin -fno-math-errno -fno-stack-protector -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -fno-asynchronous-unwind-tables -fno-ident -fno-slp-vectorize -Wall -Werror -Wno-misleading-indentation -Wno-shift-op-parentheses \
  -Wl,-soname,libx96tone520.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -Wl,--build-id=none -Wl,--no-undefined -s -o "$1" tone520.c

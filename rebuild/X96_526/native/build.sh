#!/bin/sh
# learn526.c -> libx96learn524.so, near526.c -> libx96near526.so. No imports, 16 KB pages. Needs clang and ld.lld (LLVM 18).   sh build.sh learn|near OUT.so
set -eu
cd "$(dirname "$0")"
case "$1" in learn) S=learn526.c; N=libx96learn524.so; A=armv8.2-a; X= ;; near) S=near526.c; N=libx96near526.so; A=armv8.2-a; X=-ffp-contract=off ;; *) exit 2 ;; esac
clang --target=aarch64-linux-android29 -march=$A -O3 $X -fPIC -ffreestanding -fno-builtin -fno-math-errno -fno-stack-protector -mno-outline-atomics -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -fno-asynchronous-unwind-tables -fno-ident -fno-strict-aliasing -Wall -Werror -Wno-misleading-indentation \
  -Wl,-soname,$N -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -Wl,--build-id=none -Wl,--no-undefined -s -o "$2" $S

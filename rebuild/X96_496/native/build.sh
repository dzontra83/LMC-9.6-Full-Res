#!/bin/sh
# soft496.c -> libx96soft496.so. No imports, 16 KB pages. Needs clang and ld.lld (LLVM 18).   sh build.sh OUT.so
set -eu
cd "$(dirname "$0")"
clang --target=aarch64-linux-android29 -O2 -fPIC -ffreestanding -fno-builtin -fno-stack-protector -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -fno-asynchronous-unwind-tables -fno-ident -Wall -Werror -Wno-misleading-indentation \
  -Wl,-soname,libx96soft496.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -Wl,--build-id=none -Wl,--no-undefined -s -o "$1" soft496.c

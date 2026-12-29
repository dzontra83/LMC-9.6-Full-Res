#!/bin/sh
# sh run507.sh      (needs a JDK and clang, 2 GB of memory)
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); mkdir "$T/s" "$T/c" "$T/l"
clang -O3 -ffast-math -march=native -shared -fPIC -o "$T/l/libx96fin507.so" ../../native/fin507.c
cp -r ../../../X96_483/java/stub/. "$T/s/"; for n in 500 488 505; do cp -r ../../../X96_$n/java/stub/. "$T/s/"; done; cp -r ../stub/. "$T/s/"; cp -r stub/. "$T/s/"
javac -nowarn -Xlint:none -d "$T/c" -sourcepath "$T/s" ../src/*.java Run507.java 2>/dev/null
java -Xmx2g -Djava.library.path="$T/l" -cp "$T/c" Run507
java -Xmx2g -XX:MaxDirectMemorySize=2m -Djava.library.path="$T/l" -cp "$T/c" Run507 "no memory to be had: photo as in 506"
java -Xmx2g -Djava.library.path="$T/none" -cp "$T/c" Run507 "no library: photo as in 506, said once"

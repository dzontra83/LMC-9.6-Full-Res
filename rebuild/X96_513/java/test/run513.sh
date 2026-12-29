#!/bin/sh
# X96Big508 in a JVM: sh run513.sh PHOTO.jpg ...     (JDK 17+)
set -eu
cd "$(dirname "$0")/.."; T=$(mktemp -d); mkdir "$T/fake" "$T/stub" "$T/cls"
javac -nowarn -Xlint:none -d "$T/fake" $(find test/fake -name '*.java'); javac -nowarn -Xlint:none --release 17 -d "$T/stub" $(find stub -name '*.java'); javac -nowarn -Xlint:none --release 17 -cp "$T/stub" -d "$T/cls" src/*.java test/*.java
java -Xmx1g -XX:MaxDirectMemorySize=600m -cp "$T/fake:$T/cls:$T/stub" Noise513 && java -Xmx1g -XX:MaxDirectMemorySize=1300m -cp "$T/fake:$T/cls:$T/stub" Light513 && java -Xmx1g -XX:MaxDirectMemorySize=600m -cp "$T/fake:$T/cls:$T/stub" Frames513
[ $# -eq 0 ] || java -cp "$T/fake:$T/cls:$T/stub" Report513 "$@"

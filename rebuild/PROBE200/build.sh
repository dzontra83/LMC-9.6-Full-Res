#!/bin/sh
# the test app. Needs a JDK (17+), D8 (r8.jar, or the copy inside jadx-*-all.jar, which also brings apksig) and apktool.jar (aapt2 and Android's resources).   sh build.sh jadx-all.jar apktool.jar test.keystore OUT.apk
set -eu
cd "$(dirname "$0")"; D8=$1; AT=$2; KS=$3; OUT=$4; JH=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")"); T=$(mktemp -d); mkdir "$T/fake" "$T/cls" "$T/dex" "$T/tool" "$T/sign"
(cd "$T/tool" && unzip -q "$AT" "prebuilt/linux/aapt2_64" "prebuilt/android-framework.jar"); A=$T/tool/prebuilt/linux/aapt2_64; chmod +x "$A"
javac -nowarn -Xlint:none --release 17 -d "$T/fake" $(find fake -name '*.java')
javac -nowarn -Xlint:none --release 17 -cp "$T/fake" -d "$T/cls" src/xenius/probe/*.java
java -Xmx1g -cp "$D8" com.android.tools.r8.D8 --release --min-api 30 --lib "$JH" --classpath "$T/fake" --output "$T/dex" "$T"/cls/xenius/probe/*.class
"$A" compile --dir res -o "$T/res.zip"; "$A" link -I "$T/tool/prebuilt/android-framework.jar" --manifest AndroidManifest.xml -o "$T/a.apk" "$T/res.zip"
python3 -c "
import sys, zipfile
z = zipfile.ZipFile(sys.argv[1], 'a', zipfile.ZIP_DEFLATED); z.write(sys.argv[2], 'classes.dex'); z.close()" "$T/a.apk" "$T/dex/classes.dex"
javac -nowarn -cp "$D8" -d "$T/sign" Sign.java; java -cp "$D8:$T/sign" Sign "$KS" "$T/a.apk" "$OUT"; echo "$T"

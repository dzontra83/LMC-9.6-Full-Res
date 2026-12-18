#!/system/bin/sh
# Vivo V2562 X300U - stock camera cold-start test (read-only apart from taking photos).
# Each round: force-stop stock camera, open it, shoot after DELAY seconds, wait,
# and check whether the camera provider died (PID change / new tombstone).
# Usage: su -c 'sh /sdcard/Download/X96_StockCold.sh ROUNDS DELAY_S KEY "X1,Y1 X2,Y2"'
#   KEY: 25 = volume down (default, vivo shutter), 27 = camera key, or tap:X,Y
#   4th arg: taps done right after the viewfinder opens (e.g. select 50 MP), 1 s apart.
#   DELAY_S is counted after the last of those taps.
set -u
n=${1:-10}; d=${2:-2}; key=${3:-25}; pre=${4:-}
pkg=com.android.camera
out=/sdcard/Download/x96stockcold_$$.txt
[ "$(id -u)" = 0 ] || { echo "Need su"; exit 1; }
pid() { getprop init.svc_debug_pid.vendor.camera-provider; }
tomb() { ls -t /data/tombstones/tombstone_* 2>/dev/null | grep -v pb | head -1; }
photos() { ls /sdcard/DCIM/Camera 2>/dev/null | wc -l; }
shoot() {
 case "$key" in
  tap:*) xy=${key#tap:}; input tap ${xy%,*} ${xy#*,};;
  *) input keyevent "$key";;
 esac
}
{
 date; getprop ro.build.fingerprint
 echo "rounds=$n delay=$d key=$key pre=[$pre] provider=$(pid) tomb=$(tomb) photos=$(photos)"
} > "$out"
crashes=0
i=1
while [ "$i" -le "$n" ]; do
 am force-stop "$pkg"; sleep 2
 p0=$(pid); t0=$(tomb); f0=$(photos)
 am start -n "$pkg/.CameraActivity" >/dev/null 2>&1 || monkey -p "$pkg" -c android.intent.category.LAUNCHER 1 >/dev/null 2>&1
 if [ -n "$pre" ]; then
  sleep 2
  for xy in $pre; do input tap ${xy%,*} ${xy#*,}; sleep 1; done
 fi
 sleep "$d"
 shoot
 sleep 7
 p1=$(pid); t1=$(tomb); f1=$(photos)
 r="ok"
 if [ "$p0" != "$p1" ] || [ "$t0" != "$t1" ]; then
  r="CRASH"; crashes=$((crashes+1))
  ab=$(grep -m1 "Abort message" "$t1" 2>/dev/null)
  st=$(grep -m2 "#0[12] pc" "$t1" 2>/dev/null | sed 's/(BuildId.*//' | tr -s ' ' | tr '\n' '|')
  r="CRASH pid $p0->$p1 $t1 $ab $st"
 fi
 line="round $i $(date +%H:%M:%S) photos+$((f1-f0)) $r"
 echo "$line"; echo "$line" >> "$out"
 i=$((i+1))
done
am force-stop "$pkg"
echo "DONE crashes=$crashes/$n -> $out" | tee -a "$out"

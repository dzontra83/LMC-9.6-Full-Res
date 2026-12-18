#!/system/bin/sh
# Vivo V2562 X300U - read-only crash watcher. You operate the camera by hand.
# Prints a line for every new photo and every camera-provider death (with abort message).
# Usage: su -c 'sh /sdcard/Download/X96_CrashWatch.sh [SECONDS]'   (default 900 = 15 min)
set -u
secs=${1:-900}
out=/sdcard/Download/x96crashwatch_$$.txt
[ "$(id -u)" = 0 ] || { echo "Need su"; exit 1; }
pid() { getprop init.svc_debug_pid.vendor.camera-provider; }
tomb() { ls -t /data/tombstones/tombstone_* 2>/dev/null | grep -v pb | head -1; }
photos() { ls /sdcard/DCIM/Camera 2>/dev/null | wc -l; }
p=$(pid); t=$(tomb); f=$(photos); shots=0; crashes=0
echo "START $(date +%H:%M:%S) provider=$p tomb=$t photos=$f. Do your cold starts now. Ctrl+C or wait ${secs}s to stop." | tee "$out"
end=$(( $(date +%s) + secs ))
while [ "$(date +%s)" -lt "$end" ]; do
 sleep 1
 p1=$(pid); t1=$(tomb); f1=$(photos)
 if [ "$f1" -gt "$f" ]; then
  shots=$((shots + f1 - f))
  echo "$(date +%H:%M:%S) photo +$((f1 - f)) $(ls -t /sdcard/DCIM/Camera | head -1)" | tee -a "$out"
 fi
 if [ "$p1" != "$p" ] || [ "$t1" != "$t" ]; then
  crashes=$((crashes + 1))
  sleep 1; t1=$(tomb)
  echo "$(date +%H:%M:%S) CRASH provider $p->$p1 $t1 $(grep -m1 'Abort message' "$t1" 2>/dev/null) $(grep -m1 '#01 pc' "$t1" 2>/dev/null | sed 's/(BuildId.*//' | tr -s ' ')" | tee -a "$out"
 fi
 p=$p1; t=$t1; f=$f1
done
echo "DONE photos=$shots crashes=$crashes -> $out" | tee -a "$out"

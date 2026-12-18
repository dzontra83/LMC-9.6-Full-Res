#!/system/bin/sh
# Vivo V2562 X300U - armed watch for the class-B NULL StreamInfo crash.
# Same read-only probes as X96_StreamInfo_Origin.sh, but keeps tracing while
# you use the camera normally and auto-dumps the instant a new tombstone
# appears (the natural crash) or the time limit is hit. No forcing, no
# reboot, no vendor writes, SELinux untouched.
# Usage: su -c 'sh /sdcard/Download/X96_StreamInfo_Watch.sh [max_seconds]'
set -eu
umask 077
t=/sys/kernel/tracing
lib=/vendor/lib64/libvcf_session.so
g=x96watch_$$
ins=$t/instances/$g
out=/sdcard/Download/$g
events=""
MAX=${1:-900}            # hard cap, default 15 min
[ "$(id -u)" = 0 ] || { echo "Need su"; exit 1; }
mkdir "$out"
echo "Setting up. If setup fails see $out/errors.txt"
exec 2>"$out/errors.txt"
cleanup() {
 set +e
 if [ -d "$ins" ]; then
  echo 0 > "$ins/tracing_on"
  [ -e "$ins/events/$g/enable" ] && echo 0 > "$ins/events/$g/enable"
  rmdir "$ins" || echo "Check trace instance $ins" >&2
 fi
 for e in $events; do echo "-:$g/$e" >> "$t/uprobe_events" || echo "Check $g/$e" >&2; done
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
info() { date '+%Y-%m-%d %H:%M:%S %z'; cat /proc/uptime; getenforce
 getprop ro.build.fingerprint; getprop init.svc_debug_pid.vendor.camera-provider; }
info > "$out/info.txt"
sha256sum "$lib" >> "$out/info.txt"
case "$(sha256sum "$lib")" in
 10414f78418dc6200d48336bf44a53a701af34430645b755fa654894ab20be24*) ;;
 *) echo "Library mismatch. No probes installed."; exit 1;;
esac
[ -w "$t/uprobe_events" ] || { echo "Tracefs unavailable"; exit 1; }
mkdir "$ins"
echo 0 > "$ins/tracing_on"
echo 4096 > "$ins/buffer_size_kb"     # holds many captures until the crash
grep -qw boot "$ins/trace_clock" && echo boot > "$ins/trace_clock"
cat "$ins/trace_clock" >> "$out/info.txt"
probe() { key=$1; pc=$2; shift 2
 if ! echo "p:$g/$key $lib:0x$pc $*" >> "$t/uprobe_events"; then
  echo "Cannot register $key"; tail -n 8 "$t/error_log" >> "$out/errors.txt" || :; exit 1; fi
 events="$key $events"; }
probe node_enter 1d2b68 'node=%x22:x64 stream=+u24(%x22):x64 ctrl=+u32(%x22):x64 type=+u0(%x22):u32'
probe node_null  1d2b70 'node=%x22:x64 type=+u0(%x22):u32'
probe precrash_copy 1d32a8 'node=%x22:x64 stream=+u24(%x22):x64 ctrl=+u32(%x22):x64 type=+u0(%x22):u32 reqid=%x0:u32'
echo 1 > "$ins/events/$g/enable"
echo 1 > "$ins/tracing_on"
tomb_newest() { ls -1t /data/tombstones/tombstone_[0-9][0-9] 2>/dev/null | head -1; }
base_tomb=$(tomb_newest)
echo "ARMED - use the camera normally (first-shots, mode switches). Watching up to ${MAX}s."
echo "Will auto-dump when a crash tombstone appears. Output $out.tar.gz"
reason=timeout
i=0
while [ "$i" -lt "$MAX" ]; do
 sleep 5; i=$((i+5))
 now=$(tomb_newest)
 if [ "$now" != "$base_tomb" ]; then reason=crash; break; fi
done
echo 0 > "$ins/tracing_on"
cat "$ins/trace" > "$out/sinfo.txt"
echo "stop reason: $reason after ${i}s" >> "$out/info.txt"
info >> "$out/info.txt"
# if a new tombstone appeared, grab its header (read-only) for correlation
if [ "$reason" = crash ]; then
 nt=$(tomb_newest); echo "new tombstone: $nt" >> "$out/info.txt"
 head -n 40 "$nt" > "$out/new_tombstone_head.txt" 2>/dev/null || :
fi
cleanup; trap - EXIT INT TERM HUP; set -e
dmesg | grep -iE 'CAM_(INFO|ERR|WARN)|camx|smmu|iommu|page fault|cam_req_mgr|cam-isp' > "$out/kernel.txt" || :
logcat -b all -d -v threadtime -t 60000 | grep -Ei 'HAL buffer without streamInfo|CamX[ :]|vcf[ :]|camera.provider|olReqExe|createIOMap' > "$out/camera.txt" || :
echo "node_enter: $(grep -c 'node_enter:' "$out/sinfo.txt" || :)"
echo "node_null : $(grep -c 'node_null:'  "$out/sinfo.txt" || :)"
echo "type=1 seen: $(grep 'node_enter:' "$out/sinfo.txt" | grep -c 'type=1' || :)"
echo "HAL-buffer log: $(grep -c 'HAL buffer without streamInfo' "$out/camera.txt" || :)"
tar -czf "$out.tar.gz" -C "$out" .
echo "DONE ($reason) $out.tar.gz"

#!/system/bin/sh
# Vivo V2562 X300U - read-only StreamInfo-origin trace for the class-B NULL crash.
# Observes createIOMap node iteration. Captures POINTER VALUES only; never
# dereferences a null StreamInfo. No remount, no setenforce, no vendor writes.
set -eu
umask 077
t=/sys/kernel/tracing
lib=/vendor/lib64/libvcf_session.so
g=x96sinfo_$$
ins=$t/instances/$g
out=/sdcard/Download/$g
events=""
[ "$(id -u)" = 0 ] || { echo "Need su"; exit 1; }
mkdir "$out"
echo "Setting up. If setup fails see $out/errors.txt"
exec 2>"$out/errors.txt"
cleanup() {
 set +e
 if [ -d "$ins" ]; then
  echo 0 > "$ins/tracing_on"
  if [ -e "$ins/events/$g/enable" ]; then echo 0 > "$ins/events/$g/enable"; fi
  rmdir "$ins" || echo "Check trace instance $ins" >&2
 fi
 for e in $events; do echo "-:$g/$e" >> "$t/uprobe_events" || echo "Check $g/$e" >&2; done
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
info() {
 date '+%Y-%m-%d %H:%M:%S %z'
 cat /proc/uptime
 getenforce
 getprop ro.build.fingerprint
 getprop init.svc_debug_pid.vendor.camera-provider
}
info > "$out/info.txt"
sha256sum "$lib" >> "$out/info.txt"
case "$(sha256sum "$lib")" in
 10414f78418dc6200d48336bf44a53a701af34430645b755fa654894ab20be24*) ;;
 *) echo "Library mismatch. No probes installed. See $out"; exit 1;;
esac
[ -w "$t/uprobe_events" ] || { echo "Tracefs unavailable"; exit 1; }
mkdir "$ins"
echo 0 > "$ins/tracing_on"
echo 512 > "$ins/buffer_size_kb"
if grep -qw boot "$ins/trace_clock"; then echo boot > "$ins/trace_clock"; fi
cat "$ins/trace_clock" >> "$out/info.txt"
probe() {
 key=$1; pc=$2; shift 2
 if ! echo "p:$g/$key $lib:0x$pc $*" >> "$t/uprobe_events"; then
  echo "Cannot register $key. See $out"
  tail -n 8 "$t/error_log" >> "$out/errors.txt" || :
  exit 1
 fi
 events="$key $events"
}
# node_enter: EVERY node, at the loop guard 0x1d2b68 (ldr x8,[x22+0x18]).
#   stream = StreamInfo object ptr (the pointer that becomes NULL at crash).
probe node_enter 1d2b68 'node=%x22:x64 stream=+u24(%x22):x64 ctrl=+u32(%x22):x64 type=+u0(%x22):u32'
# node_null: fires ONLY on the fall-through taken when stream==NULL
#   (the "HAL buffer without streamInfo!!!" log branch, 0x1d2b70).
probe node_null  1d2b70 'node=%x22:x64 type=+u0(%x22):u32'
# precrash_copy: the type-1 path that copies the shared_ptr and calls
#   allocateTempBuffer (0x1d32a8). reqid from getRequestId just returned in x0.
probe precrash_copy 1d32a8 'node=%x22:x64 stream=+u24(%x22):x64 ctrl=+u32(%x22):x64 type=+u0(%x22):u32 reqid=%x0:u32'
echo 1 > "$ins/events/$g/enable"
echo 1 > "$ins/tracing_on"
echo "READY - take ONE cold first shot now. Wait 60 seconds. Output $out.tar.gz"
snapshot() {
 dmesg | grep -iE 'CAM_(INFO|ERR|WARN|DBG)|camx|smmu|iommu|iova|page fault|cam_req_mgr|cam-isp' > "$out/kernel_$1.txt" || :
}
sleep 22
snapshot early
sleep 38
echo 0 > "$ins/tracing_on"
cat "$ins/trace" > "$out/sinfo.txt"
info >> "$out/info.txt"
cleanup
trap - EXIT INT TERM HUP
set -e
snapshot late
logcat -b all -d -v threadtime -t 50000 | grep -Ei 'HAL buffer without streamInfo| X96[ :_]|CamX[ :]|vcf[ :]|camera.provider|olReqExe|ol request\(|createIOMap' > "$out/camera.txt" || :
echo "node_enter events: $(grep -c 'node_enter:' "$out/sinfo.txt" || :)"
echo "node_null  events: $(grep -c 'node_null:'  "$out/sinfo.txt" || :)"
echo "HAL-buffer-without-streamInfo log lines: $(grep -c 'HAL buffer without streamInfo' "$out/camera.txt" || :)"
tar -czf "$out.tar.gz" -C "$out" .
echo "DONE $out.tar.gz"

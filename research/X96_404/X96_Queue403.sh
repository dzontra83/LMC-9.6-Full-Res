#!/system/bin/sh
# Vivo V2562, read-only camera diagnostics. Temporary private tracefs events.
set -eu
umask 077
t=/sys/kernel/tracing
lib=/vendor/lib64/libvcf_session.so
g=x96queue_$$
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
core=/vendor/lib64/libvcf_core_utils.so
sha256sum "$core" >> "$out/info.txt"
case "$(sha256sum "$core")" in
 26e4c049e9c8c8e3e18722e5d927aebe869dc10ac1d8e3010a0d902c397a3c77*) ;;
 *) echo "Queue library mismatch. No probes installed."; exit 1;;
esac
[ -w "$t/uprobe_events" ] || { echo "Tracefs unavailable"; exit 1; }
mkdir "$ins"
echo 0 > "$ins/tracing_on"
echo 256 > "$ins/buffer_size_kb"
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
probe map_begin 190e50
probe demand 1e542c 'past=%x23:u32 future=%x28:u32'
probe both_ret 1e54c8 'rc=%x0:s32'
probe past_ret 1e5604 'rc=%x0:s32'
probe next_ret 1e576c 'rc=%x0:s32'
probe no_node 1e52e8
probe mapped_id 1e58b8 'req=%x0:u32'
probe map_ret 190e58 'rc=%x0:s32'
probe map_error 190e90 'rc=%x22:s32 flush=%x19:u32'
probe abort_id 191954 'req=%x0:u32 flush=%x19:u32'
lib=$core
# Only read the three scalar fields verified against this version of BufferInfo.
fields='rt=+u36(%x20):u32 buf=+u24(%x20):u32 meta=+u28(%x20):u32'
probe next_check 49fa8 "$fields"
probe inflight_check 4a300 "$fields"
probe next_failed 4a128 "$fields"
probe inflight_failed 4a480 "$fields"
probe queue_wait 523c0
probe queue_woke 523cc
probe prepare_missing 521a0
probe count_zero 52234
probe queue_error 526a4
echo 1 > "$ins/events/$g/enable"
echo 1 > "$ins/tracing_on"
echo "READY - take one shot now. Wait 60 seconds. Output $out.tar.gz"
snapshot() {
 dmesg | grep -iE 'CAM_(INFO|ERR|WARN|DBG)|camx|smmu|iommu|bus overflow|iova|page fault|cam-isp|cam-sensor|cam_vfe|cam_req_mgr|cam_csid' > "$out/kernel_$1.txt" || :
}
sleep 22
snapshot early
sleep 38
echo 0 > "$ins/tracing_on"
cat "$ins/trace" > "$out/rdi.txt"
info >> "$out/info.txt"
cleanup
trap - EXIT INT TERM HUP
set -e
snapshot late
logcat -b all -d -v threadtime -t 50000 | grep -Ei ' X96[ :_]|libgcam|CamX[ :]|vcf[ :]|camera.provider|V_olReqExe|ol request\(' > "$out/camera.txt" || :
echo "RDI returns: $(grep -c 'map_ret:' "$out/rdi.txt" || :)"
tar -czf "$out.tar.gz" -C "$out" .
echo "DONE $out.tar.gz"

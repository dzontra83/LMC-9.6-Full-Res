#!/system/bin/sh
# Read-only; no tracefs event changes, property changes or SELinux changes.
set -u
[ "$(id -u)" = 0 ] || { echo "Run with su -c"; exit 1; }
[ "$(getenforce)" = Enforcing ] || { echo "SELinux must be Enforcing"; exit 1; }
out="/sdcard/Download/x96render410_$$.txt"
{
  echo "X96 410 SurfaceFlinger latency and memory trace"
  echo "SELinux: $(getenforce)"
  for f in x96_stage356_on.txt x96_gentle329_off.txt x96_burst358_off.txt x96_vfpause191_on.txt; do
    if [ -e "/sdcard/Download/$f" ]; then echo "$f present"; else echo "$f absent"; fi
  done
} > "$out" || exit 1
echo "READY: switch to Xenius now; take one shot after 12s, keep preview open for 50s."
echo "$out"
sleep 4
i=0
while [ "$i" -lt 40 ]; do
  {
    echo "=== $(date +%s%3N) ==="
    echo "Uptime: $(cat /proc/uptime)"
    L=$(dumpsys SurfaceFlinger --list)
    B=$(echo "$L" | grep "SurfaceView.*snapcam.*(BLAST)" | head -1 | sed -n 's/.*#\([0-9]*\) parentId=.*/\1/p')
    N=""
    if [ -n "$B" ]; then
      N=$(echo "$L" | grep "buffer-flinger#.*parentId=$B}" | head -1 | cut -d"{" -f2 | cut -d" " -f1)
    fi
    echo "Preview layer: $N"
    if [ -n "$N" ]; then dumpsys SurfaceFlinger --latency "$N"; fi
    grep -E '^(MemAvailable|SwapFree):' /proc/meminfo
    if [ $((i % 3)) -eq 0 ]; then
      app=$(pidof org.codeaurora.snapcam 2>/dev/null || true)
      provider=$(getprop init.svc_debug_pid.vendor.camera-provider)
      server=$(pidof cameraserver 2>/dev/null || true)
      echo "app=$app provider=$provider cameraserver=$server"
      for p in $app $provider $server; do
        if [ -r "/proc/$p/status" ]; then
          echo "PID $p:"
          grep -E '^(Name|VmRSS|RssAnon|RssFile|RssShmem|VmSwap):' "/proc/$p/status"
        fi
      done
    fi
  } >> "$out" 2>&1
  i=$((i+1))
  sleep 1
done
echo "Final SELinux: $(getenforce)" >> "$out"
echo "DONE $out"

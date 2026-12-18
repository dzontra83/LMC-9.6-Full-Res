#!/system/bin/sh
# Vivo V2562 X300U - read-only DMA-buffer inventory of the camera provider.
# Samples the sizes of the provider's large dma-bufs (>= 8 MB) every 0.5 s while
# you shoot normally, and stops when a new crash tombstone appears or at the
# time limit. Reads /proc/<pid>/fdinfo only: no tracing, no probes, no writes
# outside Download, SELinux untouched.
# Usage: su -c 'sh /sdcard/Download/X96_DmaBuf_Watch.sh [max_seconds]'
set -u
umask 077
MAX=${1:-600}
[ "$(id -u)" = 0 ] || { echo "Need su"; exit 1; }
out=/sdcard/Download/x96dmabuf_$$
mkdir "$out" || exit 1

prov() {
 p=$(getprop init.svc_debug_pid.vendor.camera-provider)
 [ -n "$p" ] || p=$(pidof vendor.qti.camera.provider-service_64)
 echo "$p"
}
tomb() { ls -1t /data/tombstones/tombstone_[0-9][0-9] 2>/dev/null | head -1; }

{
 date '+%Y-%m-%d %H:%M:%S %z'
 echo "epoch_s $(date +%s) uptime $(cut -d' ' -f1 /proc/uptime)"
 getenforce
 getprop ro.build.fingerprint
 echo "provider $(prov)"
 [ -d /sys/kernel/dmabuf/buffers ] && echo "sysfs dmabuf present"
} > "$out/info.txt"

# One line per sample: uptime, provider pid, then [size exporter xcount] for
# each distinct large buffer size (each buffer counted once, by inode).
snap() {
 p=$(prov)
 t=$(cut -d' ' -f1 /proc/uptime)
 if [ -z "$p" ]; then echo "S $t pid=none"; return; fi
 grep -H -E '^(size|exp_name|ino):' /proc/"$p"/fdinfo/* 2>/dev/null | awk -v t="$t" -v p="$p" '
  { n=index($0,":"); f=substr($0,1,n-1); r=substr($0,n+1)
    m=index(r,":"); k=substr(r,1,m-1); v=substr(r,m+1); gsub(/^[ \t]+/,"",v)
    d[f SUBSEP k]=v; files[f]=1 }
  END { for (f in files) { s=d[f SUBSEP "size"]+0; if (s<8388608) continue
          i=d[f SUBSEP "ino"]; if (i in seen) continue; seen[i]=1
          e=d[f SUBSEP "exp_name"]; if (e=="") e="-"; c[s " " e]++ }
        line="S " t " pid=" p; for (k in c) line=line " [" k " x" c[k] "]"; print line }'
}

base=$(tomb)
echo "READY - shoot normally (main ID3, GR1 Sabre, 50 MP), several shots."
echo "Watching up to ${MAX}s; stops early on a crash. Output $out.tar.gz"
reason=timeout
i=0
while [ "$i" -lt $((MAX*2)) ]; do
 snap >> "$out/dmabuf.txt"
 if [ "$(tomb)" != "$base" ]; then
  reason=crash
  k=0; while [ "$k" -lt 6 ]; do snap >> "$out/dmabuf.txt"; sleep 0.5; k=$((k+1)); done
  break
 fi
 sleep 0.5; i=$((i+1))
done

{ echo "stop $reason"; date '+%Y-%m-%d %H:%M:%S %z'
  echo "epoch_s $(date +%s) uptime $(cut -d' ' -f1 /proc/uptime)"
  getenforce; echo "provider $(prov)"; } >> "$out/info.txt"
if [ "$reason" = crash ]; then
 nt=$(tomb); echo "new tombstone $nt" >> "$out/info.txt"
 head -n 40 "$nt" > "$out/new_tombstone_head.txt" 2>/dev/null
fi
cp /sdcard/Download/x96.txt "$out/x96.txt" 2>/dev/null
dmesg | grep -iE 'CAM_(ERR|WARN)|smmu|iommu|page fault|cam_mem|cam-isp|csid' > "$out/kernel.txt" 2>/dev/null

# Summary: every distinct large buffer size seen, with the highest count in any sample.
awk '{ for (j=4;j<=NF;j++) { if ($j ~ /^\[/) { s=$j; e=$(j+1); x=$(j+2); gsub(/[\[x\]]/,"",x)
       key=s" "e; gsub(/\[/,"",key); if (x+0>mx[key]) mx[key]=x+0 } } }
     END { for (k in mx) print k, "max x" mx[k] }' "$out/dmabuf.txt" | sort -n > "$out/summary.txt"
echo "--- distinct large buffers (bytes exporter max-count) ---"
cat "$out/summary.txt"
echo "samples: $(grep -c '^S ' "$out/dmabuf.txt")"
tar -czf "$out.tar.gz" -C "$out" .
echo "DONE ($reason) $out.tar.gz"

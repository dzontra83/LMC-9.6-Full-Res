import android.hardware.camera2.CaptureRequest;
import com.google.googlex.gcam.*;
import java.util.*;

/** GCam's library is another one, may not be changed or is not found: every photo as in 482, tried once */
public class Refused485 {
    public static void main(String[] a) {
        X96Cfa187.answer = -3; acquire.log.clear(); Dark485.view(.004, 1023); int bad = 0;
        for (int k = 0; k < 3; k++) {
            ShotParams p = new ShotParams(); X96Dark483.shot(p); int own = ShotParams.memory.get(p.a); GcamModuleJNI.ShotParams_base_frame_override_index_set(p.a, p, -1); X96Dark483.base(); CaptureRequest.Builder b = new CaptureRequest.Builder(); b.et = 66666667L; b.iso = 905; X96Dark483.plan(b, b.et, b.iso);
            List<CaptureRequest> l = new ArrayList<>(Collections.nCopies(17, b.build())); X96Dark483.mix(l); Queue<png> q = new LinkedList<>(); png f = new png(k + 1); X96Dark483.offer(q, f, null); X96Dark483.frame(f); if (own != -1 || l.get(0).iso != 905 || q.size() != 1 || X96Hold.got.size() != k + 1) bad++;
        }
        if (X96Cfa187.asked != 1 || acquire.log.stream().filter(s -> s.contains("stays as it is (-3)")).count() != 1) bad++;
        System.out.println(bad == 0 ? "library refused: photos as in 482" : "WRONG " + acquire.log); System.exit(bad == 0 ? 0 : 1);
    }
}

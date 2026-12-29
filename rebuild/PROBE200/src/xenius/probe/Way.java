package xenius.probe;

import java.util.LinkedHashMap;
import java.util.Map;

/** One way to ask the camera for a 200 MP frame as the sensor gives it. The first ones follow what RawR (Ed) found on the X200 Ultra and in his tests on the X300 Ultra; no code of his is in here */
final class Way {
    static final String MODE = "vivo.control.forceSensorMode", PLATFORM = "vivo.control.IsNeededPlatformRemosaic", ENGINEER = "vivo.control.EngineerRemosaicMode";
    static final int RAW16 = 32, RAW10 = 37;

    final String name, what; int template = 2, format = RAW16, key40 = 1, key33 = -1; boolean yuv, onSession = true, mode = true, ids, decide, pixel; final Map<String, Object> keys = new LinkedHashMap<>();
    private Way(String name, String what) { this.name = name; this.what = what; }
    private Way stream() { template = 1; return this; }
    private Way bypass() { key33 = 2; return this; }
    private Way yuv() { yuv = true; return this; }
    private Way raw10() { format = RAW10; return this; }
    private Way key(String k, Object v) { keys.put(k, v); return this; }
    /** what vivo's camera sends for 200 MP */
    private Way vivo200() {
        yuv = true; return key("vivo.control.ultra_highresolution", 1).key("vivo.control.is_ProRaw_on", 2).key("vivo.control.echo.mode", 2).key("vivo.control.scenery.subfunction", 5).key("vivo.control.session.uiSwitch_state", 2).key("vivo.control.is_pro_mode", 1).key("vivo.control.camera_scenery_pro", 1).key("com.vivo.current_ui_module", 74);
    }

    int sensor;
    /** what worked on 29 Dec: a session for the photo, a small YUV stream beside it, the sensor mode on session and still */
    static Way cells(int sensor) { Way w = new Way("cells", "").yuv(); w.sensor = sensor; return w; }
    static Way sorted() { Way w = new Way("sorted", "").vivo200(); w.mode = false; w.ids = w.decide = true; return w; }

    static Way[] all() {
        Way still = new Way("photo_mode_on_still", "own photo session, mode 0 on the still only"); still.onSession = false;
        Way photo200 = new Way("vivo200_photo_33", "photo, vivo's 200 MP keys, mode 0, key 33 = 2").bypass().vivo200(); photo200.ids = true;
        Way p0 = new Way("vivo200_platform0", "vivo's 200 MP photo, platform remosaic 0").vivo200().key(PLATFORM, 0), p1 = new Way("vivo200_platform1", "vivo's 200 MP photo, platform remosaic 1").vivo200().key(PLATFORM, 1), en = new Way("vivo200_engineer5", "vivo's 200 MP photo, engineer remosaic 5").vivo200().key(ENGINEER, 5);
        for (Way w : new Way[] {p0, p1, en}) { w.mode = false; w.ids = w.decide = true; }
        Way px = new Way("photo_pixelmode", "own photo session, Android's own full-resolution switch, mode 0"); px.pixel = true; Way no = new Way("stream_no40", "stream, mode 0, without key 40").stream(); no.key40 = 0;
        return new Way[] {
            new Way("stream_33", "stream, mode 0, key 33 = 2").stream().bypass(),
            new Way("photo", "own photo session, mode 0 (RawR on the X200 Ultra)"),
            new Way("photo_33", "the same, key 33 = 2").bypass(),
            new Way("stream", "stream, mode 0").stream(),
            new Way("photo_yuv_33", "photo beside a small stream, mode 0, key 33 = 2").yuv().bypass(),
            still,
            new Way("vivo200_stream_33", "stream, vivo's 200 MP keys, mode 0, key 33 = 2").stream().bypass().vivo200(),
            photo200,
            new Way("vivo50_photo", "photo with the keys of the 50 MP mode, mode 0").yuv().key("vivo.control.ai_highresolution", 1).key("vivo.control.is_ProRaw_on", 2).key("vivo.control.scenery.subfunction", 5).key("com.vivo.current_ui_module", 74),
            new Way("raw10_stream_33", "10 bit stream, mode 0, key 33 = 2").stream().bypass().raw10(),
            new Way("raw10_photo", "10 bit photo, mode 0").raw10(),
            p0, p1, en, px, no};
    }
}

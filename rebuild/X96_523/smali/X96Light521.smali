.class public final LX96Light521;
.super Ljava/lang/Object;


# X96_521: "I really want to find root cause of those burnt sun and light sources, why are they appearing as they are. I need permanent fix in merge, not patches for every scene" (30 Dec 15:00). The cause: green reaches its
# limit first in the frame the photo is laid on, and GCam's finish cuts red, green and blue one by one at white after its tone mapping. native/light523.c leads six calls inside GCam's finish through itself and does it without
# the cuts; what exactly: native/light523.h. Here: the library is loaded and set at the press of the shutter (press), and the photo's report goes to the log when the finished picture comes (tell). The lift of the highlights
# of X96_496 is left out when more than 0.1 % of the photo was over white (held): there it did nothing before either, as such a photo was at the top already. Off: x96_light521_off.txt
# X96_522: GR3's lamps too, and "fix the color blotches on tv under the lamps on both GR3 and Gr1" (30 Dec 18:22): in the evening and indoors (the same limit as 497 and 501: more than 8.0e8 ns x ISO) dark places get no more
# colour than the RAW has for them, and lamps in GR3 a little more room under white. Off, only the dark places: x96_dark522_off.txt
# X96_523: "Look at ray and RawR sun, excellent" (30 Dec 19:48): by day a light far over white is drawn as there, and our cloud step (507) is told where it is (sun), so that its glow stays warm. After a photo with such a light, or
# with lamps, GCam's settings of the finish and the light from the brightest place outwards go to the log as numbers (data): with them the same photo can be worked out on a desk (test/lines523.py reads them)


# static fields
.field private static volatile held:Z

.field private static seen:I

.field private static sun:I

.field private static there:I


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# X96Soft496.y: true = the light of this photo was brought back under white, no lift on top
.method public static held()Z
    .locals 1

    sget-boolean v0, LX96Light521;->held:Z

    return v0
.end method

# X96Fine507.go: the sun in the photo just finished: its place in 255ths of width (bit 8) and height (bit 16), how much of one it is (bit 24, up to 127); 0: none
.method public static sun()I
    .locals 1

    sget v0, LX96Light521;->sun:I

    return v0
.end method

# where GCam's library lies; 0 off, 1 the light, + 4 it is evening or indoors, + 2 the dark places too. -> 1 set now, 2 was set, less than 0: not the library we know
.method private static native on(JI)I
.end method

# acquire.apply("acquire"): the shutter was pressed
.method public static declared-synchronized press()V
    .locals 7

    const-class v6, LX96Light521;

    monitor-enter v6

    :try_start_0
    sget v0, LX96Light521;->there:I

    if-ltz v0, :cond_2

    const-string v1, "x96_light521_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    xor-int/lit8 v1, v1, 0x1

    if-eqz v1, :cond_4

    invoke-static {}, LX96Glow497;->lit()J

    move-result-wide v2

    const-wide/32 v4, 0x2faf0800

    cmp-long v2, v2, v4

    if-lez v2, :cond_4

    const-string v2, "x96_dark522_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    const/4 v1, 0x7

    if-eqz v2, :cond_4

    const/4 v1, 0x5

    :cond_4
    if-nez v0, :cond_0

    if-eqz v1, :cond_2

    :cond_0
    invoke-static {}, Lacquire;->base469()J

    move-result-wide v2

    const-wide/16 v4, 0x0

    cmp-long v4, v2, v4

    if-eqz v4, :cond_2

    if-nez v0, :cond_1

    const/4 v4, -0x1

    sput v4, LX96Light521;->there:I

    const-string v4, "x96light521"

    invoke-static {v4}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    :cond_1
    invoke-static {v2, v3, v1}, LX96Light521;->on(JI)I

    move-result v1

    if-nez v0, :cond_2

    const-string v0, "X96_523 light: this is not the GCam library we know, photos as in 520: "

    if-lez v1, :cond_3

    const/4 v0, 0x1

    sput v0, LX96Light521;->there:I

    const-string v0, "X96_523 light: GCam\'s finish goes through us now: "

    :cond_3
    invoke-static {v1}, Ljava/lang/String;->valueOf(I)Ljava/lang/String;

    move-result-object v1

    invoke-virtual {v0, v1}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_2
    monitor-exit v6

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_523 light, photos as in 520: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    monitor-exit v6

    return-void

    :catchall_1
    move-exception v0

    :try_start_2
    monitor-exit v6
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw v0
.end method

# what the last photo was: 0 number of photos, 1 2 size of the small picture, 3 values the haze step cut, 4 cells over white, 5 places at the RAW limit, 6 peak x 1000, 7 gain of the shadow step x 1000, 8 microseconds,
# 9 how far the RAW goes x 1000 (GR3 more than 1000; 0: RAW colours not used), 10 light changed; in millionths of the photo: 11 over white, 14 light spread again (GR3), 15 dark places changed; since the press: 12 calls, 13 why left out;
# by day: 16 how much of a sun x 1000, 17 how far its surroundings were calmed x 1000, 18 19 its place, thousandths of width and height; 20 21 where the lines for the log start, place in the small picture; from 64 on 566 words: GCam's settings; from 1024 on 4 x 18 x 8 words: the light from the brightest place outwards
.method private static native said(I)I
.end method

.method private static num(I)Ljava/lang/Integer;
    .locals 1

    invoke-static {p0}, LX96Light521;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v0

    return-object v0
.end method

# millionths -> percent (by 10000), thousandths -> times (by 1000)
.method private static by(ID)Ljava/lang/Double;
    .locals 2

    invoke-static {p0}, LX96Light521;->said(I)I

    move-result v0

    int-to-double v0, v0

    div-double/2addr v0, p1

    invoke-static {v0, v1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    return-object v0
.end method

# X96Soft496.y, the first step on the finished picture
.method public static declared-synchronized tell()V
    .locals 14

    const-class v13, LX96Light521;

    monitor-enter v13

    const/4 v0, 0x0

    :try_start_0
    sput-boolean v0, LX96Light521;->held:Z

    sput v0, LX96Light521;->sun:I

    sget v1, LX96Light521;->there:I

    if-lez v1, :cond_2

    sget-object v9, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-wide v10, 0x40c3880000000000L    # 10000.0

    invoke-static {v0}, LX96Light521;->said(I)I

    move-result v1

    sget v2, LX96Light521;->seen:I

    if-eq v1, v2, :cond_3

    sput v1, LX96Light521;->seen:I

    const/16 v1, 0x8

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v1

    div-int/lit16 v1, v1, 0x3e8

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    const/16 v1, 0xf

    invoke-static {v1, v10, v11}, LX96Light521;->by(ID)Ljava/lang/Double;

    move-result-object v6

    const/16 v1, 0xa

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v1

    if-nez v1, :cond_0

    filled-new-array {v6, v7}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_523 light: nothing goes over white; dark places without colour noise: %.1f %% of the photo; %d ms (off: x96_light521_off.txt, dark places only: x96_dark522_off.txt)"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    goto :cond_2

    :cond_0
    const/16 v1, 0xb

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v2

    const/16 v3, 0x3e8

    if-lt v2, v3, :cond_1

    const/4 v0, 0x1

    sput-boolean v0, LX96Light521;->held:Z

    :cond_1
    const/16 v2, 0x10

    invoke-static {v2}, LX96Light521;->said(I)I

    move-result v2

    if-lez v2, :cond_5

    mul-int/lit8 v2, v2, 0x7f

    div-int/lit16 v2, v2, 0x3e8

    const/16 v3, 0x13

    invoke-static {v3}, LX96Light521;->said(I)I

    move-result v3

    mul-int/lit16 v3, v3, 0xff

    div-int/lit16 v3, v3, 0x3e8

    const/16 v4, 0x12

    invoke-static {v4}, LX96Light521;->said(I)I

    move-result v4

    mul-int/lit16 v4, v4, 0xff

    div-int/lit16 v4, v4, 0x3e8

    shl-int/lit8 v2, v2, 0x18

    shl-int/lit8 v3, v3, 0x10

    shl-int/lit8 v4, v4, 0x8

    or-int/2addr v2, v3

    or-int/2addr v2, v4

    sput v2, LX96Light521;->sun:I

    :cond_5
    invoke-static {v1, v10, v11}, LX96Light521;->by(ID)Ljava/lang/Double;

    move-result-object v3

    const/4 v1, 0x6

    const-wide v4, 0x408f400000000000L    # 1000.0

    invoke-static {v1, v4, v5}, LX96Light521;->by(ID)Ljava/lang/Double;

    move-result-object v4

    const/4 v1, 0x5

    invoke-static {v1}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v5

    filled-new-array {v3, v4, v5, v6, v7}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_523 light: %.2f %% of the photo was over white, up to %.2f times, brought back without a cut; %d places at the limit of the RAW carried on; dark places without colour noise: %.1f %% of the photo; %d ms (off: x96_light521_off.txt, dark places only: x96_dark522_off.txt)"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    const/4 v0, 0x3

    invoke-static {v0}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v1

    const/4 v0, 0x7

    invoke-static {v0}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v2

    const/16 v0, 0x9

    invoke-static {v0}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v3

    const/16 v0, 0xe

    invoke-static {v0, v10, v11}, LX96Light521;->by(ID)Ljava/lang/Double;

    move-result-object v4

    const/16 v0, 0x10

    invoke-static {v0}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v5

    const/16 v0, 0x11

    invoke-static {v0}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v6

    const/4 v0, 0x1

    invoke-static {v0}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v7

    const/4 v0, 0x2

    invoke-static {v0}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v8

    filled-new-array/range {v1 .. v8}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_523 light, numbers: cut by the highlight scale %d values, shadow step x%d/1000, RAW used up to %d/1000, pressed light of GR3 spread in %.2f %% of the photo, sun %d/1000, sky beside it x%d/1000, small picture %d x %d"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    invoke-static {}, LX96Light521;->data()V

    goto :cond_2

    :cond_3
    const/16 v0, 0xc

    invoke-static {v0}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v3

    const/16 v1, 0xd

    invoke-static {v1}, LX96Light521;->num(I)Ljava/lang/Integer;

    move-result-object v4

    invoke-static {v0}, LX96Light521;->said(I)I

    move-result v0

    if-eqz v0, :cond_4

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v1

    if-eqz v1, :cond_2

    :cond_4
    filled-new-array {v3, v4}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_523 light: this photo did not come through here, it is as in 520 (calls %d, left out at %d)"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_2
    monitor-exit v13

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_523 light: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    monitor-exit v13

    return-void

    :catchall_1
    move-exception v0

    :try_start_2
    monitor-exit v13
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw v0
.end method

# the numbers for the desk: GCam's settings of the finish (offset:word, those that are not 0), then the light to the right, down, left and up of the brightest place
.method private static data()V
    .locals 6

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_523 light, settings:"

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    const/4 v1, 0x0

    :goto_0
    const/16 v2, 0x236

    if-ge v1, v2, :cond_1

    add-int/lit8 v2, v1, 0x40

    invoke-static {v2}, LX96Light521;->said(I)I

    move-result v2

    if-eqz v2, :cond_0

    const-string v3, " "

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    shl-int/lit8 v4, v1, 0x2

    invoke-static {v4}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v4

    invoke-virtual {v0, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, ":"

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-static {v2}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v4

    invoke-virtual {v0, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :cond_0
    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_1
    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    const/4 v1, 0x0

    :goto_1
    const/4 v2, 0x4

    if-ge v1, v2, :cond_3

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v2, "X96_523 light, line "

    invoke-direct {v0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, " from "

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const/16 v2, 0x14

    invoke-static {v2}, LX96Light521;->said(I)I

    move-result v2

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, " "

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const/16 v2, 0x15

    invoke-static {v2}, LX96Light521;->said(I)I

    move-result v2

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, ":"

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const/4 v5, 0x0

    :goto_2
    const/16 v2, 0x90

    if-ge v5, v2, :cond_2

    const-string v3, " "

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    mul-int/lit16 v2, v1, 0x90

    add-int/2addr v2, v5

    add-int/lit16 v2, v2, 0x400

    invoke-static {v2}, LX96Light521;->said(I)I

    move-result v2

    invoke-static {v2}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v4

    invoke-virtual {v0, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    add-int/lit8 v5, v5, 0x1

    goto :goto_2

    :cond_2
    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    add-int/lit8 v1, v1, 0x1

    goto :goto_1

    :cond_3
    return-void
.end method

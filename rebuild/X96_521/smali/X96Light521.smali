.class public final LX96Light521;
.super Ljava/lang/Object;


# X96_521: "I really want to find root cause of those burnt sun and light sources, why are they appearing as they are. I need permanent fix in merge, not patches for every scene" (30 Dec 15:00). The cause: green reaches its
# limit first in the frame the photo is laid on, and GCam's finish cuts red, green and blue one by one at white after its tone mapping. native/light521.c leads six calls inside GCam's finish through itself and does it without
# the cuts; what exactly: native/light521.h. Here: the library is loaded and set at the press of the shutter (press), and the photo's report goes to the log when the finished picture comes (tell). The lift of the highlights
# of X96_496 is left out when more than 0.1 % of the photo was over white (held): there it did nothing before either, as such a photo was at the top already. Off: x96_light521_off.txt


# static fields
.field private static volatile held:Z

.field private static seen:I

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

# where GCam's library lies, 1 on or 0 off. -> 1 set now, 2 was set, less than 0: not the library we know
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

    const-string v0, "X96_521 light: this is not the GCam library we know, photos as in 520: "

    if-lez v1, :cond_3

    const/4 v0, 0x1

    sput v0, LX96Light521;->there:I

    const-string v0, "X96_521 light: GCam\'s finish goes through us now: "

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

    const-string v1, "X96_521 light, photos as in 520: "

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

# what the last photo was: 0 number of photos, 1 2 size of the small picture, 3 values the haze step cut, 4 cells over white, 5 places at the RAW limit, 6 peak x 1000, 7 gain of the shadow step x 1000, 8 microseconds, 9 RAW used, 10 changed, 11 places over white in millionths
.method private static native said(I)I
.end method

# X96Soft496.y, the first step on the finished picture
.method public static declared-synchronized tell()V
    .locals 12

    const-class v11, LX96Light521;

    monitor-enter v11

    const/4 v0, 0x0

    :try_start_0
    sput-boolean v0, LX96Light521;->held:Z

    sget v1, LX96Light521;->there:I

    if-lez v1, :cond_2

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

    move-result-object v8

    sget-object v9, Ljava/util/Locale;->US:Ljava/util/Locale;

    const/16 v1, 0xa

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v1

    if-nez v1, :cond_0

    filled-new-array {v8}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_521 light: nothing goes over white, the photo is as in 520; %d ms"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    goto :cond_2

    :cond_0
    const/16 v1, 0xb

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v10

    const/16 v1, 0x3e8

    if-lt v10, v1, :cond_1

    const/4 v0, 0x1

    sput-boolean v0, LX96Light521;->held:Z

    :cond_1
    int-to-double v1, v10

    const-wide v3, 0x40c3880000000000L    # 10000.0

    div-double/2addr v1, v3

    invoke-static {v1, v2}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v5

    const/4 v1, 0x6

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v1

    int-to-double v1, v1

    const-wide v3, 0x408f400000000000L    # 1000.0

    div-double/2addr v1, v3

    invoke-static {v1, v2}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v6

    const/4 v1, 0x5

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v1

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    const-string v10, "x96_light521_off.txt"

    filled-new-array {v5, v6, v7, v8, v10}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_521 light: %.2f %% of the photo was over white, up to %.2f times, brought back without a cut; green carried on in %d places at the limit of the RAW; %d ms (off: %s)"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    const/4 v0, 0x3

    invoke-static {v0}, LX96Light521;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    const/4 v0, 0x7

    invoke-static {v0}, LX96Light521;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    const/16 v0, 0x9

    invoke-static {v0}, LX96Light521;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    const/4 v0, 0x1

    invoke-static {v0}, LX96Light521;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v6

    const/4 v0, 0x2

    invoke-static {v0}, LX96Light521;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    filled-new-array {v3, v4, v5, v6, v7}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "X96_521 light, numbers: cut by the highlight scale %d values, shadow step x%d/1000, RAW colours %d, small picture %d x %d"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    goto :cond_2

    :cond_3
    const/16 v0, 0xc

    invoke-static {v0}, LX96Light521;->said(I)I

    move-result v0

    const/16 v1, 0xd

    invoke-static {v1}, LX96Light521;->said(I)I

    move-result v1

    if-eqz v0, :cond_4

    if-eqz v1, :cond_2

    :cond_4
    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v0

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    filled-new-array {v0, v1}, [Ljava/lang/Object;

    move-result-object v0

    sget-object v9, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v1, "X96_521 light: this photo did not come through here, it is as in 520 (calls %d, left out at %d)"

    invoke-static {v9, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_2
    monitor-exit v11

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_521 light: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    monitor-exit v11

    return-void

    :catchall_1
    move-exception v0

    :try_start_2
    monitor-exit v11
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw v0
.end method

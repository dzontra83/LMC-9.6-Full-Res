.class public final LX96Res525;
.super Ljava/lang/Object;


# X96_525: "crank down merge 1 steps into Google code, maybe it can be upgraded" (31 Dec 06:31). In merge 1 (GR1) every place of the photo has its own number of frames; where something moved only one to three of the 17 fit.
# There GCam's last merge step makes two of three colours again with a demosaic for ordinary Bayer sensors, on our quad frames that is wrong: soft, with coloured edges. native/res525.c leaves it out for quad and makes only the colour of
# such places new, out of their neighbourhood. What stands still is not touched. SR, GR3 and 12 MP: as they were. native/res525.h says how and why.
# Off: x96_res525_off.txt


# static fields
.field private static there:I


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# where GCam's library lies; 1: on, 0: GCam's own way -> 1 set now, 2 was set, less than 0: not the library we know
.method private static native on(JI)I
.end method

# one of the merges since the last question, null: no more
.method private static native say()Ljava/lang/String;
.end method

# acquire.apply("acquire"): the shutter was pressed
.method public static declared-synchronized press()V
    .locals 7

    const-class v6, LX96Res525;

    monitor-enter v6

    :try_start_0
    sget v0, LX96Res525;->there:I

    if-ltz v0, :cond_2

    const-string v1, "x96_res525_off.txt"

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

    sput v4, LX96Res525;->there:I

    const-string v4, "x96res525"

    invoke-static {v4}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    :cond_1
    invoke-static {v2, v3, v1}, LX96Res525;->on(JI)I

    move-result v1

    if-nez v0, :cond_2

    const-string v0, "X96_525 merge 1: this is not the GCam library we know, last step as in 524: "

    if-lez v1, :cond_3

    const/4 v0, 0x1

    sput v0, LX96Res525;->there:I

    const-string v0, "X96_525 merge 1: last step made for quad frames, moving things keep their detail and colour (GR1 only, off: x96_res525_off.txt): "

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

    const-string v1, "X96_525 merge 1, last step as in 524: "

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

# X96Soft496.y, the first step on the finished picture: what the merge did goes to the log
.method public static declared-synchronized tell()V
    .locals 5

    const-class v4, LX96Res525;

    monitor-enter v4

    :try_start_0
    sget v0, LX96Res525;->there:I

    if-lez v0, :cond_1

    const/4 v0, 0x0

    :goto_0
    const/16 v1, 0x8

    if-ge v0, v1, :cond_1

    invoke-static {}, LX96Res525;->say()Ljava/lang/String;

    move-result-object v1

    if-eqz v1, :cond_1

    const-string v2, "X96_525 merge 1: "

    invoke-virtual {v2, v1}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    add-int/lit8 v0, v0, 0x1

    goto :goto_0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_1
    monitor-exit v4

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_525 merge 1: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    monitor-exit v4

    return-void

    :catchall_1
    move-exception v0

    :try_start_2
    monitor-exit v4
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw v0
.end method

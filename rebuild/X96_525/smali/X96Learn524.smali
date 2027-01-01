.class public final LX96Learn524;
.super Ljava/lang/Object;


# X96_524: "is it possible to build same as Ray, to train the gcam from the samples we got, how to perfectly catch the scene" (30 Dec 22:15). GCam finds the exposure by example: its library holds 28847 scenes with the brightness people
# chose for them. native/learn524.c hands it a longer list for the room's brightness: GCam's own, taught what the owner's good photos have in common (scenes with lights in little light darker, 115 becomes 106), and his photos as examples.
# After every photo the log gets what GCam saw as numbers, so that the next photos can be learned from exactly (test/scene524.py reads them). native/learn524.h says how it is done.
# Off (then start the app again): x96_learn524_off.txt
# X96_525: press() keeps its lock in v6. In 524 it was in v5, the second half of the long in v4, and Android refuses such a class (VerifyError at the first press of the shutter)


# static fields
.field private static there:I


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# where GCam's library lies; 1: the taught list, 0: GCam's -> 1 set now, 2 was set, less than 0: not the library we know
.method private static native on(JI)I
.end method

# one of GCam's measurements since the press, null: no more
.method private static native say(I)Ljava/lang/String;
.end method

# acquire.apply("acquire"): the shutter was pressed
.method public static declared-synchronized press()V
    .locals 7

    const-class v6, LX96Learn524;

    monitor-enter v6

    :try_start_0
    sget v0, LX96Learn524;->there:I

    if-ltz v0, :cond_2

    const-string v1, "x96_learn524_off.txt"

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

    sput v4, LX96Learn524;->there:I

    const-string v4, "x96learn524"

    invoke-static {v4}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    :cond_1
    invoke-static {v2, v3, v1}, LX96Learn524;->on(JI)I

    move-result v1

    if-nez v0, :cond_2

    const-string v0, "X96_524 learned: this is not the GCam library we know, exposure as in 523: "

    if-lez v1, :cond_3

    const/4 v0, 0x1

    sput v0, LX96Learn524;->there:I

    const-string v0, "X96_524 learned: GCam looks into the taught list of scenes now, your 20 photos are in it (off: x96_learn524_off.txt, then start the app again): "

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

    const-string v1, "X96_524 learned, exposure as in 523: "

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

# X96Soft496.y, the first step on the finished picture: what GCam saw goes to the log
.method public static declared-synchronized tell()V
    .locals 5

    const-class v4, LX96Learn524;

    monitor-enter v4

    :try_start_0
    sget v0, LX96Learn524;->there:I

    if-lez v0, :cond_1

    const/4 v0, 0x0

    :goto_0
    const/16 v1, 0x10

    if-ge v0, v1, :cond_1

    invoke-static {v0}, LX96Learn524;->say(I)Ljava/lang/String;

    move-result-object v1

    if-eqz v1, :cond_1

    const-string v2, "X96_524 scene, "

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

    const-string v1, "X96_524 scene: "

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

.class public final LX96Tone520;
.super Ljava/lang/Object;

# interfaces
.implements Ljava/lang/Runnable;


# X96_520: "85mm still goes overboard" (30 Dec 13:14, two photos of the 85 and two of the 35 mm; "These two were good, but probably darker scene": two more of the 85 mm). By day the 85 mm got its shadows made lighter twice, by 503
# (all lenses) and by our old curve 154 (knows the picture size of 85, 200 and 14 mm only). Now, on the 85 mm outdoors by day, a bright scene gets the contrast of the 35 mm instead of 154; a dark scene keeps 154, and so does one
# with haze, that is looked after by X96Haze519. How bright the scene is, is measured in the picture itself, native/tone520.c, two halves at the same time. Stands where 154 was called and hands everything else on to it.
# Off: x96_tone520_off.txt


# static fields
.field private static volatile share:I

.field private static there:I

.field private static volatile when:J


# instance fields
.field private final k:I


# direct methods
.method private constructor <init>(I)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Tone520;->k:I

    return-void
.end method

# acquire.rg, in place of X96Lift154.apply: first pixel; width, height; steps to the next pixel, row, colour; colours. -> 2: the new curve, else what 154 says
.method public static apply(JIIIIII)I
    .locals 1

    invoke-static/range {p0 .. p7}, LX96Tone520;->tone(JIIIIII)I

    move-result v0

    if-gtz v0, :cond_0

    invoke-static/range {p0 .. p7}, LX96Lift154;->apply(JIIIIII)I

    move-result v0

    return v0

    :cond_0
    const/4 v0, 0x2

    return v0
.end method

# half 1 in a second thread, half 0 here; comes back when both are through, whatever happens
.method private static both(I)V
    .locals 4

    new-instance v0, LX96Tone520;

    invoke-direct {v0, p0}, LX96Tone520;-><init>(I)V

    const/4 v1, 0x0

    :try_start_0
    new-instance v2, Ljava/lang/Thread;

    const-string v3, "x96tone520"

    invoke-direct {v2, v0, v3}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    invoke-virtual {v2}, Ljava/lang/Thread;->start()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-object v2, v1

    :goto_0
    if-nez v2, :cond_0

    invoke-virtual {v0}, LX96Tone520;->run()V

    :cond_0
    const/4 v3, 0x0

    invoke-static {p0, v3}, LX96Tone520;->step(II)I

    :goto_1
    if-eqz v2, :cond_1

    :try_start_1
    invoke-virtual {v2}, Ljava/lang/Thread;->join()V
    :try_end_1
    .catch Ljava/lang/InterruptedException; {:try_start_1 .. :try_end_1} :catch_0

    move-object v2, v1

    goto :goto_1

    :catch_0
    const/4 v3, 0x1

    goto :goto_1

    :cond_1
    if-eqz v3, :cond_2

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object v1

    invoke-virtual {v1}, Ljava/lang/Thread;->interrupt()V

    :cond_2
    return-void
.end method

.method private static native decide(II)I
.end method

# the library; called with the lock of tone()
.method private static lib()Z
    .locals 3

    sget v0, LX96Tone520;->there:I

    if-nez v0, :cond_0

    const/4 v0, -0x1

    :try_start_0
    sput v0, LX96Tone520;->there:I

    const-string v0, "x96tone520"

    invoke-static {v0}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V

    const/4 v0, 0x1

    sput v0, LX96Tone520;->there:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :cond_0

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_520 no library, pictures as in 519: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    sget v0, LX96Tone520;->there:I

    const/4 v1, 0x0

    if-lez v0, :cond_1

    const/4 v1, 0x1

    :cond_1
    return v1
.end method

# acquire.apply("acquire"), right after X96Haze519.press(): the shutter was pressed. With another lens the last press of the 85 mm still counts, its photo may be in work
.method public static press()V
    .locals 5

    const/4 v0, 0x0

    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96CAM"

    invoke-virtual {v1, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    const-string v4, "5"

    invoke-virtual {v4, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_1

    invoke-static {}, LX96Glow497;->lit()J

    move-result-wide v2

    invoke-static {v2, v3}, LX96Sky505;->outside(J)Z

    move-result v1

    if-eqz v1, :cond_0

    # without 503 there is only one curve that makes shadows lighter
    const-string v1, "x96_shade503_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-nez v1, :cond_0

    # 0 to 20 of 255, as 503 plans it for this light
    invoke-static {v4, v2, v3}, LX96Corner502;->bright(Ljava/lang/String;J)F

    move-result v1

    const/high16 v0, 0x40a00000    # 5.0f

    mul-float/2addr v1, v0

    float-to-int v0, v1

    :cond_0
    sput v0, LX96Tone520;->share:I

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v1

    sput-wide v1, LX96Tone520;->when:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_1
    return-void

    :catchall_0
    const/4 v0, 0x0

    sput v0, LX96Tone520;->share:I

    return-void
.end method

.method private static native said(I)I
.end method

.method private static native start(JIIIII)I
.end method

.method private static native step(II)I
.end method

# -> how much of the new curve is in the picture now, in 1000ths; 0: nothing done, 154 as before
.method private static declared-synchronized tone(JIIIIII)I
    .locals 14

    const/4 v12, 0x0

    const-class v13, LX96Tone520;

    monitor-enter v13

    :try_start_0
    move/from16 v0, p7

    const/4 v1, 0x3

    if-ne v0, v1, :cond_1

    # the size of the 85 and the 200 mm
    move/from16 v0, p2

    const/16 v1, 0x1fe0

    if-ne v0, v1, :cond_1

    move/from16 v0, p3

    const/16 v1, 0x1800

    if-ne v0, v1, :cond_1

    sget v8, LX96Tone520;->share:I

    if-lez v8, :cond_1

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v10

    sget-wide v0, LX96Tone520;->when:J

    sub-long v0, v10, v0

    const-wide/32 v2, 0x1d4c0

    cmp-long v0, v0, v2

    if-gez v0, :cond_1

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "9"

    const-string v2, "X96ID"

    invoke-virtual {v0, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    invoke-virtual {v1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-nez v2, :cond_1

    const-string v2, "X96CAM"

    invoke-virtual {v0, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    invoke-virtual {v1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-nez v2, :cond_1

    const-string v0, "x96_tone520_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_1

    invoke-static {}, LX96Tone520;->lib()Z

    move-result v0

    if-eqz v0, :cond_1

    invoke-static/range {p0 .. p6}, LX96Tone520;->start(JIIIII)I

    move-result v0

    if-nez v0, :cond_1

    const/4 v9, 0x0

    invoke-static {v9}, LX96Tone520;->both(I)V

    const-string v0, "x96_haze519_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    xor-int/lit8 v0, v0, 0x1

    invoke-static {v8, v0}, LX96Tone520;->decide(II)I

    move-result v12

    if-lez v12, :cond_0

    const/4 v0, 0x2

    invoke-static {v0}, LX96Tone520;->both(I)V

    :cond_0
    div-int/lit8 v0, v12, 0xa

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    invoke-static {v9}, LX96Tone520;->said(I)I

    move-result v0

    div-int/lit8 v0, v0, 0xa

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    const/4 v0, 0x1

    invoke-static {v0}, LX96Tone520;->said(I)I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    sub-long/2addr v0, v10

    invoke-static {v0, v1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    filled-new-array {v2, v3, v4, v5}, [Ljava/lang/Object;

    move-result-object v0

    sget-object v1, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v2, "X96_520 85 mm by day: contrast of the 35 mm instead of our shadow curve: %d %% (%d %% of the picture in the dark, the darkest places at %d of 255); %d ms (off: x96_tone520_off.txt)"

    invoke-static {v1, v2, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    const/16 v0, 0x9

    invoke-static {v0, v9}, LX96Tone520;->step(II)I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_1
    monitor-exit v13

    return v12

    :catchall_0
    move-exception v0

    :try_start_1
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    const-string v1, "X96_520 85 mm by day: "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    monitor-exit v13

    return v12

    :catchall_1
    move-exception v0

    :try_start_2
    monitor-exit v13
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw v0
.end method


# virtual methods
.method public run()V
    .locals 2

    iget v0, p0, LX96Tone520;->k:I

    const/4 v1, 0x1

    invoke-static {v0, v1}, LX96Tone520;->step(II)I

    return-void
.end method

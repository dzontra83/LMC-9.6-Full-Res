.class public final LX96Sharp490;
.super Ljava/lang/Object;
.source "X96Sharp490.java"


# static fields
.field private static volatile hook:I

.field private static volatile left:I

.field private static volatile told:I


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static luma(II)I
    .locals 1

    invoke-static {}, LX96Sharp490;->tell()V

    if-nez p0, :cond_1

    if-lez p1, :cond_1

    const/16 p0, 0x1c

    if-gt p1, p0, :cond_1

    const-string p0, "x96_clean490_off.txt"

    invoke-static {p0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p0

    if-eqz p0, :cond_0

    goto :goto_0

    :cond_0
    new-instance p0, Ljava/lang/StringBuilder;

    const-string v0, "X96_490 clean photo: no noise reduction ("

    invoke-direct {p0, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " of 128 would change next to nothing)"

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    const/4 p0, 0x0

    return p0

    :cond_1
    :goto_0
    return p1
.end method

.method static ours()Z
    .locals 4

    const/4 v0, 0x0

    :try_start_0
    sget v1, LX96Sharp490;->hook:I

    if-lez v1, :cond_0

    const/4 v1, 0x1

    invoke-static {v1}, LX96Sharp490;->state(I)I

    move-result v2

    sget v3, LX96Sharp490;->left:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-eq v2, v3, :cond_0

    return v1

    :catchall_0
    :cond_0
    return v0
.end method

.method private static part(I)F
    .locals 0

    invoke-static {p0}, LX96Sharp490;->state(I)I

    move-result p0

    invoke-static {p0}, Ljava/lang/Float;->intBitsToFloat(I)F

    move-result p0

    return p0
.end method

.method static shot(Ljava/lang/Object;)V
    .locals 10

    const-string v0, "X96_490 GCam\'s library stays as it is ("

    const/4 v1, -0x1

    :try_start_0
    sget v2, Lmod/what_now;->GetMode:I

    instance-of p0, p0, Lcom/google/googlex/gcam/ShotParams;

    const/4 v3, 0x0

    const/4 v4, 0x1

    if-eqz p0, :cond_1

    if-eqz v2, :cond_0

    if-eq v2, v4, :cond_0

    const/4 p0, 0x7

    if-ne v2, p0, :cond_1

    :cond_0
    const-string p0, "x96_blur490_off.txt"

    invoke-static {p0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p0

    if-nez p0, :cond_1

    move p0, v4

    goto :goto_0

    :cond_1
    move p0, v3

    :goto_0
    const-wide/16 v5, 0x0

    if-eqz p0, :cond_6

    sget v2, LX96Sharp490;->hook:I

    if-nez v2, :cond_6

    const-class v2, LX96Sharp490;

    monitor-enter v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    :try_start_1
    sget v7, LX96Sharp490;->hook:I

    if-nez v7, :cond_5

    invoke-static {}, Lacquire;->base469()J

    move-result-wide v7

    cmp-long v9, v7, v5

    if-nez v9, :cond_2

    const-string p0, "X96_490 GCam\'s library not found yet, the next photo asks again"

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    monitor-exit v2

    return-void

    :cond_2
    const/16 v9, 0x490

    invoke-static {v9, v7, v8, v3}, LX96Cfa187;->d(IJI)I

    move-result v3

    if-lez v3, :cond_3

    const-string v0, "X96_490 GCam leaves blurred frames out"

    goto :goto_1

    :cond_3
    new-instance v7, Ljava/lang/StringBuilder;

    invoke-direct {v7, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v7, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "): all frames are merged, as before"

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    :goto_1
    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    if-lez v3, :cond_4

    move v0, v4

    goto :goto_2

    :cond_4
    move v0, v1

    :goto_2
    sput v0, LX96Sharp490;->hook:I

    :cond_5
    monitor-exit v2

    goto :goto_3

    :catchall_0
    move-exception p0

    monitor-exit v2
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    throw p0

    :cond_6
    :goto_3
    sget v0, LX96Sharp490;->hook:I

    if-gtz v0, :cond_7

    goto :goto_4

    :cond_7
    invoke-static {}, LX96Sharp490;->tell()V

    invoke-static {v4}, LX96Sharp490;->state(I)I

    move-result v0

    sput v0, LX96Sharp490;->left:I

    const/16 v0, 0x492

    invoke-static {v0, v5, v6, p0}, LX96Cfa187;->d(IJI)I
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    return-void

    :catchall_1
    move-exception p0

    sput v1, LX96Sharp490;->hook:I

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_490 all frames are merged, as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :goto_4
    return-void
.end method

.method private static state(I)I
    .locals 3

    int-to-long v0, p0

    const/4 p0, 0x0

    const/16 v2, 0x491

    invoke-static {v2, v0, v1, p0}, LX96Cfa187;->d(IJI)I

    move-result p0

    return p0
.end method

.method static tell()V
    .locals 9

    const-string v0, "X96_490 "

    :try_start_0
    sget v1, LX96Sharp490;->hook:I

    if-gtz v1, :cond_0

    goto/16 :goto_3

    :cond_0
    const/4 v1, 0x2

    invoke-static {v1}, LX96Sharp490;->state(I)I

    move-result v1

    sget v2, LX96Sharp490;->told:I

    if-ne v1, v2, :cond_1

    goto/16 :goto_3

    :cond_1
    sput v1, LX96Sharp490;->told:I

    const/4 v1, 0x3

    invoke-static {v1}, LX96Sharp490;->state(I)I

    move-result v1

    const/4 v2, 0x4

    invoke-static {v2}, LX96Sharp490;->state(I)I

    move-result v2

    const/4 v3, 0x5

    invoke-static {v3}, LX96Sharp490;->state(I)I

    move-result v3

    const/4 v4, 0x6

    invoke-static {v4}, LX96Sharp490;->part(I)F

    move-result v4

    const/4 v5, 0x7

    invoke-static {v5}, LX96Sharp490;->part(I)F

    move-result v5

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    const v7, 0x3ecccccd    # 0.4f

    mul-float/2addr v7, v5

    cmpl-float v7, v4, v7

    if-gtz v7, :cond_2

    const-string v2, "too little detail in the scene to compare "

    invoke-virtual {v6, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " frames"

    :goto_0
    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    goto :goto_2

    :cond_2
    if-nez v2, :cond_3

    const-string v2, "all "

    invoke-virtual {v6, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " frames are sharp enough"

    goto :goto_0

    :cond_3
    sub-int v3, v1, v3

    invoke-virtual {v6, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v7, " of "

    invoke-virtual {v6, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " frames were blurred and stay out"

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    if-le v2, v3, :cond_4

    const-string v1, " ("

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " were, half of all have to stay)"

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :cond_4
    const-string v1, ", detail against the reference frame:"

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const/4 v1, 0x0

    :goto_1
    const/16 v2, 0x8

    invoke-static {v2, v3}, Ljava/lang/Math;->min(II)I

    move-result v2

    if-ge v1, v2, :cond_5

    sget-object v2, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v7, " %.2f"

    add-int/lit8 v8, v1, 0x8

    invoke-static {v8}, LX96Sharp490;->part(I)F

    move-result v8

    invoke-static {v8}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v8

    filled-new-array {v8}, [Ljava/lang/Object;

    move-result-object v8

    invoke-static {v2, v7, v8}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    invoke-virtual {v6, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    add-int/lit8 v1, v1, 0x1

    goto :goto_1

    :cond_5
    :goto_2
    sget-object v1, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v2, "; its detail is %.1f x the noise"

    const v3, 0x3089705f    # 1.0E-9f

    invoke-static {v5, v3}, Ljava/lang/Math;->max(FF)F

    move-result v3

    div-float/2addr v4, v3

    invoke-static {v4}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v3

    filled-new-array {v3}, [Ljava/lang/Object;

    move-result-object v3

    invoke-static {v1, v2, v3}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v1

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :goto_3
    return-void
.end method

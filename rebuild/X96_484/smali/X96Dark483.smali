.class public final LX96Dark483;
.super Ljava/lang/Object;
.source "X96Dark483.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field private static final BLACK:I = 0x40

.field private static final LIGHT:J = 0x12a05f200L

.field private static final LOOK:I

.field private static final PART:[I

.field private static final WHITE:I = 0x3bf

.field private static asked:J

.field private static volatile at:J

.field private static volatile blown:I

.field private static volatile cur:LX96Dark483;

.field private static volatile hook:I

.field private static taken:I


# instance fields
.field private dark:[Landroid/hardware/camera2/CaptureRequest;

.field private et:J

.field private forced:Z

.field private gen:Ljava/lang/Object;

.field private final held:Ljava/util/ArrayList;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/ArrayList<",
            "Lpng;",
            ">;"
        }
    .end annotation
.end field

.field private final info:Ljava/util/ArrayList;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/ArrayList<",
            "[D>;"
        }
    .end annotation
.end field

.field private iso:I

.field private line:Ljava/util/Queue;

.field private open:Z

.field private out:Ljava/util/ArrayList;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/ArrayList<",
            "Lpng;",
            ">;"
        }
    .end annotation
.end field

.field private params:Ljava/lang/Object;

.field private range:D

.field private room:F

.field private spent:J

.field private final thread:Ljava/lang/Thread;

.field private unit:D

.field private until:J


# direct methods
.method static constructor <clinit>()V
    .locals 1

    const/4 v0, 0x6

    new-array v0, v0, [I

    fill-array-data v0, :array_0

    sput-object v0, LX96Dark483;->PART:[I

    array-length v0, v0

    add-int/lit8 v0, v0, 0x2

    sput v0, LX96Dark483;->LOOK:I

    return-void

    :array_0
    .array-data 4
        0x8
        0x8
        0x4
        0x4
        0x2
        0x2
    .end array-data
.end method

.method private constructor <init>(Ljava/lang/Object;)V
    .locals 1

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object v0

    iput-object v0, p0, LX96Dark483;->thread:Ljava/lang/Thread;

    const/4 v0, 0x1

    iput-boolean v0, p0, LX96Dark483;->open:Z

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    iput-object v0, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    iput-object v0, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    iput-object p1, p0, LX96Dark483;->params:Ljava/lang/Object;

    return-void
.end method

.method private static declared-synchronized ask(DF)V
    .locals 6

    const-class v0, LX96Dark483;

    monitor-enter v0

    const-wide/16 v1, 0x0

    const/4 v3, 0x1

    :try_start_0
    invoke-static {v3, v1, v2}, LX96Dark483;->put(ID)V

    const/16 v1, 0x485

    const-wide/16 v4, 0x4

    const/4 v2, 0x0

    invoke-static {v1, v4, v5, v2}, LX96Cfa187;->d(IJI)I

    move-result v1

    sput v1, LX96Dark483;->taken:I

    const/4 v1, 0x2

    float-to-double v4, p2

    invoke-static {v1, v4, v5}, LX96Dark483;->put(ID)V

    const-wide/high16 v4, 0x3fe8000000000000L    # 0.75

    mul-double/2addr v4, p0

    invoke-static {v2, v4, v5}, LX96Dark483;->put(ID)V

    const-wide v1, 0x3ff051eb851eb852L    # 1.02

    mul-double/2addr p0, v1

    invoke-static {v3, p0, p1}, LX96Dark483;->put(ID)V

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide p0

    sput-wide p0, LX96Dark483;->asked:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit v0

    return-void

    :catchall_0
    move-exception p0

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method

.method static base()V
    .locals 10

    const-string v0, "X96_484 photo as before, GCam\'s own reference frame: "

    sget-object v1, LX96Dark483;->cur:LX96Dark483;

    if-eqz v1, :cond_3

    iget-object v2, v1, LX96Dark483;->params:Ljava/lang/Object;

    if-eqz v2, :cond_3

    iget-object v2, v1, LX96Dark483;->thread:Ljava/lang/Thread;

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object v3

    if-eq v2, v3, :cond_0

    goto :goto_1

    :cond_0
    iget-object v2, v1, LX96Dark483;->params:Ljava/lang/Object;

    check-cast v2, Lcom/google/googlex/gcam/ShotParams;

    const/4 v3, 0x0

    iput-object v3, v1, LX96Dark483;->params:Ljava/lang/Object;

    :try_start_0
    iget-wide v4, v2, Lcom/google/googlex/gcam/ShotParams;->a:J

    const-wide/16 v6, 0x0

    cmp-long v4, v4, v6

    const/4 v5, 0x0

    if-nez v4, :cond_1

    const/16 v2, -0x9

    goto :goto_0

    :cond_1
    iget-wide v6, v2, Lcom/google/googlex/gcam/ShotParams;->a:J

    const-wide/16 v8, 0x154

    add-long/2addr v6, v8

    const/16 v2, 0x487

    invoke-static {v2, v6, v7, v5}, LX96Cfa187;->d(IJI)I

    move-result v2

    :goto_0
    const/4 v4, 0x1

    if-ne v2, v4, :cond_2

    move v5, v4

    :cond_2
    iput-boolean v5, v1, LX96Dark483;->forced:Z

    if-nez v5, :cond_3

    sput-object v3, LX96Dark483;->cur:LX96Dark483;

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    sput-object v3, LX96Dark483;->cur:LX96Dark483;

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_483 photo as before: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_3
    :goto_1
    return-void
.end method

.method private choose(Ljava/lang/StringBuilder;)I
    .locals 26

    move-object/from16 v0, p0

    move-object/from16 v1, p1

    const/4 v2, 0x3

    new-array v3, v2, [D

    iget-object v4, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object v4

    const-wide/16 v7, 0x0

    :cond_0
    :goto_0
    invoke-interface {v4}, Ljava/util/Iterator;->hasNext()Z

    move-result v9

    const/4 v10, 0x2

    const-wide/high16 v11, 0x3ff0000000000000L    # 1.0

    const/4 v13, 0x0

    if-eqz v9, :cond_1

    invoke-interface {v4}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v9

    check-cast v9, [D

    if-eqz v9, :cond_0

    aget-wide v13, v9, v13

    cmpl-double v11, v13, v11

    if-nez v11, :cond_0

    aget-wide v9, v9, v10

    invoke-static {v7, v8, v9, v10}, Ljava/lang/Math;->max(DD)D

    move-result-wide v7

    goto :goto_0

    :cond_1
    move v4, v13

    move v9, v4

    :goto_1
    iget-object v14, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v14}, Ljava/util/ArrayList;->size()I

    move-result v14

    const-wide/high16 v15, 0x4020000000000000L    # 8.0

    if-ge v4, v14, :cond_7

    iget-object v14, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v14, v4}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v14

    check-cast v14, [D

    if-nez v14, :cond_2

    const-string v14, " ?"

    invoke-virtual {v1, v14}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v21, v10

    move-wide/from16 v22, v11

    const-wide/16 v19, 0x0

    goto :goto_4

    :cond_2
    const-wide/high16 v17, 0x4008000000000000L    # 3.0

    cmpl-double v17, v7, v17

    if-lez v17, :cond_3

    aget-wide v17, v14, v10

    const/16 v19, 0x7

    aget-wide v19, v14, v19

    mul-double v17, v17, v19

    div-double v17, v17, v7

    goto :goto_2

    :cond_3
    move-wide/from16 v17, v11

    :goto_2
    const-wide v19, 0x3fe3333333333333L    # 0.6

    cmpg-double v19, v17, v19

    if-ltz v19, :cond_4

    const-wide v19, 0x3ffb333333333333L    # 1.7

    cmpl-double v19, v17, v19

    if-lez v19, :cond_5

    :cond_4
    const-wide/high16 v19, -0x4010000000000000L    # -1.0

    aput-wide v19, v14, v2

    :cond_5
    const-wide/16 v19, 0x0

    sget-object v5, Ljava/util/Locale;->US:Ljava/util/Locale;

    aget-wide v21, v14, v13

    invoke-static/range {v21 .. v22}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v6

    move/from16 v21, v10

    invoke-static/range {v17 .. v18}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v10

    aget-wide v17, v14, v2

    move-wide/from16 v22, v11

    invoke-static/range {v17 .. v18}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v11

    filled-new-array {v6, v10, v11}, [Ljava/lang/Object;

    move-result-object v6

    const-string v10, " 1/%.0f %.2f %.1f"

    invoke-static {v5, v10, v6}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v5

    invoke-virtual {v1, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    aget-wide v5, v14, v13

    cmpl-double v5, v5, v15

    if-nez v5, :cond_6

    aget-wide v5, v14, v2

    cmpl-double v5, v5, v19

    if-ltz v5, :cond_6

    add-int/lit8 v9, v9, 0x1

    move v5, v13

    :goto_3
    if-ge v5, v2, :cond_6

    aget-wide v10, v3, v5

    add-int/lit8 v6, v5, 0x4

    aget-wide v15, v14, v6

    add-double/2addr v10, v15

    aput-wide v10, v3, v5

    add-int/lit8 v5, v5, 0x1

    goto :goto_3

    :cond_6
    :goto_4
    add-int/lit8 v4, v4, 0x1

    move/from16 v10, v21

    move-wide/from16 v11, v22

    goto/16 :goto_1

    :cond_7
    move/from16 v21, v10

    move-wide/from16 v22, v11

    const-wide/16 v19, 0x0

    const-wide/high16 v4, 0x4000000000000000L    # 2.0

    if-lez v9, :cond_d

    move v6, v13

    :goto_5
    if-ge v6, v2, :cond_8

    aget-wide v7, v3, v6

    int-to-double v10, v9

    div-double/2addr v7, v10

    aput-wide v7, v3, v6

    add-int/lit8 v6, v6, 0x1

    goto :goto_5

    :cond_8
    aget-wide v6, v3, v13

    const-wide v8, 0x3f2a36e2eb1c432dL    # 2.0E-4

    cmpg-double v6, v6, v8

    const-wide/high16 v10, 0x4010000000000000L    # 4.0

    const/4 v7, 0x1

    if-gtz v6, :cond_9

    move-wide/from16 v8, v22

    goto :goto_6

    :cond_9
    aget-wide v17, v3, v7

    cmpg-double v6, v17, v8

    if-gtz v6, :cond_a

    move-wide v8, v4

    goto :goto_6

    :cond_a
    aget-wide v8, v3, v21

    const-wide v17, 0x3f3a36e2eb1c432dL    # 4.0E-4

    cmpg-double v6, v8, v17

    if-gtz v6, :cond_b

    move-wide v8, v10

    goto :goto_6

    :cond_b
    move-wide v8, v15

    :goto_6
    sget-object v6, Ljava/util/Locale;->US:Ljava/util/Locale;

    aget-wide v17, v3, v13

    const-wide/high16 v24, 0x4059000000000000L    # 100.0

    mul-double v17, v17, v24

    invoke-static/range {v17 .. v18}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v12

    aget-wide v17, v3, v7

    mul-double v17, v17, v24

    invoke-static/range {v17 .. v18}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v7

    aget-wide v17, v3, v21

    mul-double v17, v17, v24

    invoke-static/range {v17 .. v18}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v3

    filled-new-array {v12, v7, v3}, [Ljava/lang/Object;

    move-result-object v3

    const-string v7, "; brighter than the regular white %.3f %%, than 2 x %.3f %%, than 4 x %.3f %%"

    invoke-static {v6, v7, v3}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    invoke-virtual {v1, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    iget v3, v0, LX96Dark483;->room:F

    const/4 v6, 0x0

    cmpl-float v3, v3, v6

    if-lez v3, :cond_c

    const-wide v6, 0x403a800000000000L    # 26.5

    iget-wide v10, v0, LX96Dark483;->range:D

    div-double v10, v6, v10

    :cond_c
    const-wide v6, 0x3ff2666666666666L    # 1.15

    mul-double/2addr v6, v10

    cmpl-double v3, v8, v6

    if-lez v3, :cond_e

    sget-object v3, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v8, v9}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v12

    invoke-static {v10, v11}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v10

    filled-new-array {v12, v10}, [Ljava/lang/Object;

    move-result-object v10

    const-string v11, "; it would be 1/%.0f, but GCam brightens 1/%.1f at most"

    invoke-static {v3, v11, v10}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    invoke-virtual {v1, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :goto_7
    cmpl-double v1, v8, v6

    if-lez v1, :cond_e

    cmpl-double v1, v8, v22

    if-lez v1, :cond_e

    div-double/2addr v8, v4

    goto :goto_7

    :cond_d
    move-wide/from16 v8, v22

    :cond_e
    :goto_8
    const/4 v1, -0x1

    move v3, v13

    :goto_9
    iget-object v6, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v6}, Ljava/util/ArrayList;->size()I

    move-result v6

    if-ge v3, v6, :cond_12

    iget-object v6, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v6, v3}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v6

    check-cast v6, [D

    if-eqz v6, :cond_11

    aget-wide v10, v6, v2

    cmpl-double v7, v10, v19

    if-ltz v7, :cond_11

    aget-wide v6, v6, v13

    cmpl-double v12, v8, v19

    if-nez v12, :cond_f

    move-wide/from16 v17, v22

    goto :goto_a

    :cond_f
    move-wide/from16 v17, v8

    :goto_a
    cmpl-double v6, v6, v17

    if-nez v6, :cond_11

    if-ltz v1, :cond_10

    iget-object v6, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v6, v1}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v6

    check-cast v6, [D

    aget-wide v6, v6, v2

    cmpl-double v6, v10, v6

    if-lez v6, :cond_11

    :cond_10
    move v1, v3

    :cond_11
    add-int/lit8 v3, v3, 0x1

    goto :goto_9

    :cond_12
    if-gez v1, :cond_15

    cmpl-double v3, v8, v19

    if-nez v3, :cond_13

    goto :goto_b

    :cond_13
    cmpl-double v1, v8, v15

    if-nez v1, :cond_14

    move-wide/from16 v8, v19

    goto :goto_8

    :cond_14
    mul-double/2addr v8, v4

    goto :goto_8

    :cond_15
    :goto_b
    return v1
.end method

.method static clear()V
    .locals 3

    sget-object v0, LX96Dark483;->cur:LX96Dark483;

    if-eqz v0, :cond_2

    iget-object v1, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v1}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v1

    if-eqz v1, :cond_0

    goto :goto_1

    :cond_0
    iget-boolean v1, v0, LX96Dark483;->open:Z

    if-eqz v1, :cond_1

    iget-object v1, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v1}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object v1

    :goto_0
    invoke-interface {v1}, Ljava/util/Iterator;->hasNext()Z

    move-result v2

    if-eqz v2, :cond_1

    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Lpng;

    invoke-virtual {v2}, Lpng;->close()V

    goto :goto_0

    :cond_1
    iget-object v1, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v1}, Ljava/util/ArrayList;->clear()V

    iget-object v1, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v1}, Ljava/util/ArrayList;->clear()V

    const/4 v1, 0x0

    iput-object v1, v0, LX96Dark483;->out:Ljava/util/ArrayList;

    const/4 v1, 0x0

    iput-boolean v1, v0, LX96Dark483;->open:Z

    :cond_2
    :goto_1
    return-void
.end method

.method private clock()V
    .locals 7

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96H"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    instance-of v1, v0, Landroid/os/Handler;

    if-eqz v1, :cond_0

    check-cast v0, Landroid/os/Handler;

    sget v1, LX96Dark483;->LOOK:I

    int-to-long v1, v1

    iget-wide v3, p0, LX96Dark483;->et:J

    const-wide/32 v5, 0xf4240

    div-long/2addr v3, v5

    mul-long/2addr v1, v3

    const-wide/16 v3, 0x4b0

    add-long/2addr v1, v3

    invoke-virtual {v0, p0, v1, v2}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    :cond_0
    return-void
.end method

.method static frame(Lpng;)V
    .locals 2

    sget-object v0, LX96Dark483;->cur:LX96Dark483;

    if-eqz v0, :cond_0

    iget-object v1, v0, LX96Dark483;->out:Ljava/util/ArrayList;

    if-eqz v1, :cond_0

    invoke-direct {v0}, LX96Dark483;->tell()V

    return-void

    :cond_0
    if-eqz v0, :cond_1

    iget-boolean v1, v0, LX96Dark483;->open:Z

    if-eqz v1, :cond_1

    iget-object v0, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v0, p0}, Ljava/util/ArrayList;->contains(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_1

    return-void

    :cond_1
    invoke-static {p0}, LX96Hold;->frame(Lpng;)V

    return-void
.end method

.method private static hook()Z
    .locals 10

    const-string v0, "X96_484 GCam\'s library stays as it is ("

    const-string v1, "X96_484 "

    sget v2, LX96Dark483;->hook:I

    const/4 v3, 0x1

    const/4 v4, 0x0

    if-nez v2, :cond_4

    const-class v2, LX96Dark483;

    monitor-enter v2

    :try_start_0
    sget v5, LX96Dark483;->hook:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    if-nez v5, :cond_3

    const/16 v5, -0x63

    :try_start_1
    invoke-static {}, Lacquire;->base469()J

    move-result-wide v6

    const-wide/16 v8, 0x0

    cmp-long v8, v6, v8

    if-eqz v8, :cond_0

    const/16 v8, 0x484

    invoke-static {v8, v6, v7, v4}, LX96Cfa187;->d(IJI)I

    move-result v5
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v6

    :try_start_2
    invoke-static {v6}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v6

    new-instance v7, Ljava/lang/StringBuilder;

    invoke-direct {v7, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_0
    :goto_0
    if-lez v5, :cond_1

    const-string v0, "X96_484 GCam takes our reference frame and the planned brightness"

    goto :goto_1

    :cond_1
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "): photos as in 482"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    :goto_1
    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    if-lez v5, :cond_2

    move v0, v3

    goto :goto_2

    :cond_2
    const/4 v0, -0x1

    :goto_2
    sput v0, LX96Dark483;->hook:I

    :cond_3
    monitor-exit v2

    goto :goto_3

    :catchall_1
    move-exception v0

    monitor-exit v2
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw v0

    :cond_4
    :goto_3
    sget v0, LX96Dark483;->hook:I

    if-lez v0, :cond_5

    goto :goto_4

    :cond_5
    move v3, v4

    :goto_4
    return v3
.end method

.method static look(Ljava/lang/Object;)V
    .locals 18

    move-object/from16 v0, p0

    :try_start_0
    instance-of v1, v0, Lprw;

    if-eqz v1, :cond_8

    invoke-static {}, Lacquire;->on()Z

    move-result v1

    if-eqz v1, :cond_8

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v1

    const-wide v3, 0x12a05f200L

    cmp-long v1, v1, v3

    if-lez v1, :cond_8

    const-string v1, "quick_save"

    invoke-static {v1}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v1

    const/4 v2, 0x3

    if-eq v1, v2, :cond_0

    goto/16 :goto_3

    :cond_0
    check-cast v0, Lprw;

    invoke-interface {v0}, Lprw;->c()I

    move-result v1

    invoke-interface {v0}, Lprw;->b()I

    move-result v2

    invoke-interface {v0}, Lprw;->a()I

    move-result v3

    const/16 v4, 0x20

    if-ne v3, v4, :cond_8

    const/16 v3, 0x3e8

    if-lt v1, v3, :cond_8

    const/16 v4, 0x1068

    if-gt v1, v4, :cond_8

    const-string v5, "x96_dark483_off.txt"

    invoke-static {v5}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v5

    if-nez v5, :cond_8

    invoke-static {}, LX96Dark483;->hook()Z

    move-result v5

    if-nez v5, :cond_1

    goto/16 :goto_3

    :cond_1
    invoke-interface {v0}, Lprw;->g()Ljava/util/List;

    move-result-object v0

    const/4 v5, 0x0

    invoke-interface {v0, v5}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lprv;

    invoke-interface {v0}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v6

    invoke-virtual {v6}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v6

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v7

    invoke-virtual {v6, v7}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v6

    invoke-virtual {v6}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v6

    invoke-interface {v0}, Lprv;->getRowStride()I

    move-result v0

    div-int/lit8 v0, v0, 0x2

    new-array v7, v1, [S

    const/16 v8, 0x10

    move v9, v5

    move v10, v9

    move v11, v10

    move v12, v11

    move v13, v12

    :goto_0
    if-ge v8, v2, :cond_5

    mul-int v14, v8, v0

    add-int v15, v14, v1

    invoke-virtual {v6}, Ljava/nio/ShortBuffer;->capacity()I

    move-result v5

    if-gt v15, v5, :cond_5

    invoke-virtual {v6, v14}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v6, v7}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    const/4 v5, 0x0

    :goto_1
    add-int/lit8 v14, v5, 0x3

    if-ge v14, v1, :cond_4

    aget-short v15, v7, v5

    const v16, 0xffff

    and-int v15, v15, v16

    add-int/lit8 v17, v5, 0x2

    aget-short v17, v7, v17

    and-int v4, v17, v16

    invoke-static {v15, v4}, Ljava/lang/Math;->min(II)I

    move-result v4

    add-int/lit8 v15, v5, 0x1

    aget-short v15, v7, v15

    and-int v15, v15, v16

    aget-short v14, v7, v14

    and-int v14, v14, v16

    invoke-static {v15, v14}, Ljava/lang/Math;->min(II)I

    move-result v14

    invoke-static {v4, v14}, Ljava/lang/Math;->max(II)I

    move-result v4

    if-lt v4, v3, :cond_3

    add-int/lit8 v12, v12, 0x1

    if-le v4, v11, :cond_2

    move v11, v4

    :cond_2
    const/16 v14, 0xfa0

    if-lt v4, v14, :cond_3

    add-int/lit8 v13, v13, 0x1

    const/16 v14, 0x3e80

    if-lt v4, v14, :cond_3

    add-int/lit8 v10, v10, 0x1

    :cond_3
    add-int/lit8 v5, v5, 0x4

    add-int/lit8 v9, v9, 0x1

    const/16 v4, 0x1068

    goto :goto_1

    :cond_4
    add-int/lit8 v8, v8, 0x10

    const/16 v4, 0x1068

    const/4 v5, 0x0

    goto :goto_0

    :cond_5
    if-lez v9, :cond_8

    const/16 v0, 0x1068

    if-le v11, v0, :cond_6

    goto :goto_2

    :cond_6
    const/16 v0, 0x44c

    if-le v11, v0, :cond_7

    move v10, v13

    goto :goto_2

    :cond_7
    move v10, v12

    :goto_2
    int-to-long v0, v10

    const-wide/32 v2, 0xf4240

    mul-long/2addr v0, v2

    int-to-long v2, v9

    div-long/2addr v0, v2

    long-to-int v0, v0

    sput v0, LX96Dark483;->blown:I

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v0

    sput-wide v0, LX96Dark483;->at:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_483 viewfinder not read: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_8
    :goto_3
    return-void
.end method

.method private measure(Landroid/media/Image;J)[D
    .locals 36

    move-object/from16 v0, p0

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96CB148"

    invoke-virtual {v1, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    instance-of v2, v1, LX96C;

    const/4 v3, 0x0

    if-nez v2, :cond_0

    return-object v3

    :cond_0
    check-cast v1, LX96C;

    iget-object v1, v1, LX96C;->meta:Ljava/util/concurrent/ConcurrentHashMap;

    invoke-static/range {p2 .. p3}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v2

    invoke-virtual {v1, v2}, Ljava/util/concurrent/ConcurrentHashMap;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    instance-of v2, v1, Landroid/util/Pair;

    if-nez v2, :cond_1

    return-object v3

    :cond_1
    check-cast v1, Landroid/util/Pair;

    iget-object v2, v1, Landroid/util/Pair;->first:Ljava/lang/Object;

    check-cast v2, Ljava/lang/Long;

    invoke-virtual {v2}, Ljava/lang/Long;->doubleValue()D

    move-result-wide v4

    iget-object v1, v1, Landroid/util/Pair;->second:Ljava/lang/Object;

    check-cast v1, Ljava/lang/Integer;

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v1

    int-to-double v1, v1

    mul-double/2addr v4, v1

    iget-wide v1, v0, LX96Dark483;->et:J

    long-to-double v1, v1

    iget v0, v0, LX96Dark483;->iso:I

    int-to-double v6, v0

    mul-double/2addr v1, v6

    div-double/2addr v1, v4

    const-wide v6, 0x4016cccccccccccdL    # 5.7

    cmpl-double v0, v1, v6

    const/4 v8, 0x2

    if-lez v0, :cond_2

    const/16 v0, 0x8

    goto :goto_0

    :cond_2
    const-wide v10, 0x4006666666666666L    # 2.8

    cmpl-double v0, v1, v10

    if-lez v0, :cond_3

    const/4 v0, 0x4

    goto :goto_0

    :cond_3
    const-wide v10, 0x3ff6666666666666L    # 1.4

    cmpl-double v0, v1, v10

    if-lez v0, :cond_4

    move v0, v8

    goto :goto_0

    :cond_4
    const/4 v0, 0x1

    :goto_0
    invoke-virtual/range {p1 .. p1}, Landroid/media/Image;->getPlanes()[Landroid/media/Image$Plane;

    move-result-object v10

    const/4 v11, 0x0

    aget-object v10, v10, v11

    invoke-virtual {v10}, Landroid/media/Image$Plane;->getRowStride()I

    move-result v12

    div-int/2addr v12, v8

    const/16 v13, 0x1fe0

    invoke-virtual/range {p1 .. p1}, Landroid/media/Image;->getWidth()I

    move-result v14

    invoke-static {v13, v14}, Ljava/lang/Math;->min(II)I

    move-result v13

    const/16 v14, 0x17f0

    invoke-virtual/range {p1 .. p1}, Landroid/media/Image;->getHeight()I

    move-result v15

    invoke-static {v14, v15}, Ljava/lang/Math;->min(II)I

    move-result v14

    invoke-virtual {v10}, Landroid/media/Image$Plane;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v10

    invoke-virtual {v10}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v10

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v15

    invoke-virtual {v10, v15}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v10

    invoke-virtual {v10}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v10

    new-array v15, v13, [S

    move-object/from16 v16, v3

    new-array v3, v13, [S

    const-wide v17, 0x408df80000000000L    # 959.0

    div-double v17, v17, v1

    const-wide/high16 v19, 0x4050000000000000L    # 64.0

    move/from16 p0, v8

    const/16 p2, 0x1

    add-double v8, v17, v19

    double-to-int v8, v8

    const-wide v17, 0x409df80000000000L    # 1918.0

    div-double v17, v17, v1

    move/from16 p3, v11

    move v9, v12

    add-double v11, v17, v19

    double-to-int v11, v11

    const-wide v17, 0x40adf80000000000L    # 3836.0

    div-double v17, v17, v1

    const/4 v12, 0x4

    add-double v6, v17, v19

    double-to-int v6, v6

    const-wide/high16 v17, 0x407e000000000000L    # 480.0

    div-double v17, v17, v1

    move/from16 p1, v12

    move v7, v13

    add-double v12, v17, v19

    double-to-int v12, v12

    mul-int/lit8 v12, v12, 0x2

    const-wide/16 v17, 0x0

    const/16 v13, 0x10

    move/from16 v26, p3

    move-wide/from16 v21, v4

    move/from16 v23, v7

    move/from16 v24, v9

    move/from16 v25, v13

    move-wide/from16 v4, v17

    move/from16 v7, v26

    move v9, v7

    move v13, v9

    move-wide/from16 v17, v1

    move-wide v1, v4

    :goto_1
    move/from16 v27, v13

    add-int/lit8 v13, v25, 0x8

    if-ge v13, v14, :cond_7

    add-int/lit8 v13, v25, 0x2

    mul-int v13, v13, v24

    move/from16 v28, v14

    add-int v14, v13, v23

    move/from16 v29, v9

    invoke-virtual {v10}, Ljava/nio/ShortBuffer;->capacity()I

    move-result v9

    if-gt v14, v9, :cond_8

    mul-int v9, v25, v24

    invoke-virtual {v10, v9}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v10, v15}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    invoke-virtual {v10, v13}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v10, v3}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    move/from16 v14, p3

    move/from16 v13, v27

    move/from16 v9, v29

    :goto_2
    move-wide/from16 v29, v1

    add-int/lit8 v1, v14, 0x8

    move/from16 v2, v23

    if-gt v1, v2, :cond_6

    move/from16 v23, v1

    aget-short v1, v15, v14

    add-int/lit8 v27, v14, 0x1

    move/from16 v31, v2

    aget-short v2, v15, v27

    invoke-static {v1, v2}, Ljava/lang/Math;->min(II)I

    move-result v1

    add-int/lit8 v2, v14, 0x2

    move/from16 v27, v2

    aget-short v2, v15, v27

    add-int/lit8 v32, v14, 0x3

    move-object/from16 v33, v3

    aget-short v3, v15, v32

    invoke-static {v2, v3}, Ljava/lang/Math;->min(II)I

    move-result v2

    aget-short v3, v33, v27

    move-wide/from16 v34, v4

    aget-short v4, v33, v32

    invoke-static {v3, v4}, Ljava/lang/Math;->min(II)I

    move-result v3

    invoke-static {v2, v3}, Ljava/lang/Math;->max(II)I

    move-result v2

    invoke-static {v1, v2}, Ljava/lang/Math;->max(II)I

    move-result v1

    aget-short v2, v15, v27

    aget-short v3, v15, v32

    add-int/2addr v2, v3

    add-int/lit8 v3, v14, 0x6

    aget-short v3, v15, v3

    sub-int v3, v2, v3

    add-int/lit8 v14, v14, 0x7

    aget-short v4, v15, v14

    sub-int/2addr v3, v4

    if-lt v1, v8, :cond_5

    add-int/lit8 v9, v9, 0x1

    if-lt v1, v11, :cond_5

    add-int/lit8 v13, v13, 0x1

    if-lt v1, v6, :cond_5

    add-int/lit8 v26, v26, 0x1

    :cond_5
    invoke-static {v2, v12}, Ljava/lang/Math;->min(II)I

    move-result v1

    int-to-long v1, v1

    add-long v1, v29, v1

    mul-int/2addr v3, v3

    int-to-long v3, v3

    add-long v4, v34, v3

    add-int/lit8 v7, v7, 0x1

    move/from16 v14, v23

    move/from16 v23, v31

    move-object/from16 v3, v33

    goto :goto_2

    :cond_6
    move/from16 v31, v2

    move-object/from16 v33, v3

    move-wide/from16 v34, v4

    add-int/lit8 v25, v25, 0x20

    move/from16 v14, v28

    move-wide/from16 v1, v29

    move/from16 v23, v31

    goto/16 :goto_1

    :cond_7
    move/from16 v29, v9

    :cond_8
    if-nez v7, :cond_9

    return-object v16

    :cond_9
    const/16 v3, 0x8

    new-array v3, v3, [D

    int-to-double v8, v0

    aput-wide v8, v3, p3

    aput-wide v21, v3, p2

    const-wide/high16 v8, 0x3fe0000000000000L    # 0.5

    long-to-double v0, v1

    mul-double/2addr v0, v8

    int-to-double v6, v7

    div-double/2addr v0, v6

    sub-double v0, v0, v19

    aput-wide v0, v3, p0

    long-to-double v0, v4

    div-double/2addr v0, v6

    const/4 v2, 0x3

    aput-wide v0, v3, v2

    move/from16 v9, v29

    int-to-double v0, v9

    div-double/2addr v0, v6

    aput-wide v0, v3, p1

    move/from16 v13, v27

    int-to-double v0, v13

    div-double/2addr v0, v6

    const/4 v2, 0x5

    aput-wide v0, v3, v2

    move/from16 v0, v26

    int-to-double v0, v0

    div-double/2addr v0, v6

    const/4 v2, 0x6

    aput-wide v0, v3, v2

    const/4 v0, 0x7

    aput-wide v17, v3, v0

    return-object v3
.end method

.method private mine(Lpng;)Z
    .locals 1

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object p1

    const-string v0, "X96GEN150"

    invoke-virtual {p1, v0}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p1

    if-eqz p1, :cond_0

    iget-object p0, p0, LX96Dark483;->gen:Ljava/lang/Object;

    if-ne p0, p1, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
.end method

.method static mix(Ljava/util/List;)V
    .locals 4

    const/4 v0, 0x1

    invoke-static {v0}, LX96Dark483;->told(Z)V

    sget-object v1, LX96Dark483;->cur:LX96Dark483;

    if-nez v1, :cond_0

    goto :goto_1

    :cond_0
    iget-object v2, v1, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    const/4 v3, 0x0

    if-nez v2, :cond_1

    iget-boolean p0, v1, LX96Dark483;->forced:Z

    if-eqz p0, :cond_2

    iput-boolean v3, v1, LX96Dark483;->forced:Z

    const/16 p0, 0x486

    const-wide/16 v1, 0x18

    invoke-static {p0, v1, v2, v0}, LX96Cfa187;->d(IJI)I

    return-void

    :cond_1
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v2, "X96GEN150"

    invoke-virtual {v0, v2}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    iput-object v0, v1, LX96Dark483;->gen:Ljava/lang/Object;

    :goto_0
    sget-object v0, LX96Dark483;->PART:[I

    array-length v0, v0

    if-ge v3, v0, :cond_2

    invoke-interface {p0}, Ljava/util/List;->size()I

    move-result v0

    if-ge v3, v0, :cond_2

    iget-object v0, v1, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    div-int/lit8 v2, v3, 0x2

    aget-object v0, v0, v2

    invoke-interface {p0, v3, v0}, Ljava/util/List;->set(ILjava/lang/Object;)Ljava/lang/Object;

    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_2
    :goto_1
    return-void
.end method

.method static noise(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 8

    sget-object v0, LX96Dark483;->cur:LX96Dark483;

    sget v1, Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I

    if-eqz v0, :cond_3

    iget-object v2, v0, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    if-eqz v2, :cond_3

    instance-of v2, p0, [Landroid/util/Pair;

    if-eqz v2, :cond_3

    if-lez v1, :cond_3

    mul-int/lit8 v2, v1, 0x4

    iget v3, v0, LX96Dark483;->iso:I

    mul-int/lit8 v3, v3, 0x3

    if-gt v2, v3, :cond_3

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v2

    iget-wide v4, v0, LX96Dark483;->until:J

    cmp-long v2, v2, v4

    if-lez v2, :cond_0

    goto :goto_2

    :cond_0
    check-cast p0, [Landroid/util/Pair;

    array-length v2, p0

    new-array v2, v2, [Landroid/util/Pair;

    int-to-double v3, v1

    iget v0, v0, LX96Dark483;->iso:I

    int-to-double v0, v0

    div-double/2addr v3, v0

    invoke-static {v3, v4}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v0

    const/4 v3, 0x0

    :goto_0
    array-length v4, p0

    if-ge v3, v4, :cond_2

    aget-object v4, p0, v3

    if-nez v4, :cond_1

    const/4 v4, 0x0

    goto :goto_1

    :cond_1
    new-instance v4, Landroid/util/Pair;

    aget-object v5, p0, v3

    iget-object v5, v5, Landroid/util/Pair;->first:Ljava/lang/Object;

    aget-object v6, p0, v3

    iget-object v6, v6, Landroid/util/Pair;->second:Ljava/lang/Object;

    check-cast v6, Ljava/lang/Double;

    invoke-virtual {v6}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v6

    mul-double/2addr v6, v0

    invoke-static {v6, v7}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v6

    invoke-direct {v4, v5, v6}, Landroid/util/Pair;-><init>(Ljava/lang/Object;Ljava/lang/Object;)V

    :goto_1
    aput-object v4, v2, v3

    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_2
    return-object v2

    :cond_3
    :goto_2
    return-object p0
.end method

.method private static now()J
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    return-wide v0
.end method

.method static offer(Ljava/util/Queue;Lpng;Landroid/media/Image;)V
    .locals 7

    sget-object v0, LX96Dark483;->cur:LX96Dark483;

    if-eqz v0, :cond_3

    iget-boolean v1, v0, LX96Dark483;->forced:Z

    if-eqz v1, :cond_3

    iget-boolean v1, v0, LX96Dark483;->open:Z

    if-eqz v1, :cond_3

    invoke-direct {v0, p1}, LX96Dark483;->mine(Lpng;)Z

    move-result v1

    if-nez v1, :cond_0

    goto :goto_1

    :cond_0
    iget-object v1, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v1, p1}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    iput-object p0, v0, LX96Dark483;->line:Ljava/util/Queue;

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v1

    const/4 p0, 0x0

    :try_start_0
    invoke-virtual {p1}, Lpng;->d()J

    move-result-wide v3

    invoke-direct {v0, p2, v3, v4}, LX96Dark483;->measure(Landroid/media/Image;J)[D

    move-result-object p1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception p1

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance p2, Ljava/lang/StringBuilder;

    const-string v3, "X96_483 frame not read: "

    invoke-direct {p2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, Lacquire;->lg(Ljava/lang/String;)V

    move-object p1, p0

    :goto_0
    iget-wide v3, v0, LX96Dark483;->spent:J

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v5

    sub-long/2addr v5, v1

    add-long/2addr v3, v5

    iput-wide v3, v0, LX96Dark483;->spent:J

    iget-object p2, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {p2, p1}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    iget-object p1, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {p1}, Ljava/util/ArrayList;->size()I

    move-result p1

    const/4 p2, 0x1

    if-ne p1, p2, :cond_1

    invoke-direct {v0}, LX96Dark483;->clock()V

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object p1

    const-string p2, "X96RT272"

    invoke-virtual {p1, p2, p2}, Ljava/util/Properties;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_1
    iget-object p1, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {p1}, Ljava/util/ArrayList;->size()I

    move-result p1

    sget p2, LX96Dark483;->LOOK:I

    if-lt p1, p2, :cond_2

    invoke-direct {v0, p0}, LX96Dark483;->release(Ljava/lang/String;)V

    :cond_2
    return-void

    :cond_3
    :goto_1
    invoke-interface {p0, p1}, Ljava/util/Queue;->offer(Ljava/lang/Object;)Z

    return-void
.end method

.method static plan(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/Object;Ljava/lang/Object;)V
    .locals 20

    move-object/from16 v0, p0

    const-string v1, "X96_483 no dark frames: "

    sget-object v2, LX96Dark483;->cur:LX96Dark483;

    if-eqz v2, :cond_a

    iget-boolean v3, v2, LX96Dark483;->forced:Z

    if-eqz v3, :cond_a

    iget-object v3, v2, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    if-eqz v3, :cond_0

    goto/16 :goto_5

    :cond_0
    :try_start_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v3

    const-string v4, "X96PSZ"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    invoke-static {}, Lacquire;->he()Z

    move-result v5

    if-eqz v5, :cond_2

    instance-of v5, v4, Ljava/lang/Long;

    if-eqz v5, :cond_1

    check-cast v4, Ljava/lang/Long;

    invoke-virtual {v4}, Ljava/lang/Long;->intValue()I

    move-result v4

    goto :goto_0

    :cond_1
    const/4 v4, 0x0

    goto :goto_0

    :cond_2
    invoke-static {}, Lmod/add;->setZSLFrames()I

    move-result v4

    add-int/lit8 v4, v4, 0x2

    :goto_0
    move-object/from16 v5, p1

    check-cast v5, Ljava/lang/Long;

    invoke-virtual {v5}, Ljava/lang/Long;->longValue()J

    move-result-wide v7

    move-object/from16 v5, p2

    check-cast v5, Ljava/lang/Integer;

    invoke-virtual {v5}, Ljava/lang/Integer;->intValue()I

    move-result v5

    const-string v9, "X96P2"

    invoke-interface {v3, v9}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v9

    if-nez v9, :cond_9

    const-string v9, "X96P2BAD"

    invoke-interface {v3, v9}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-eqz v3, :cond_3

    goto/16 :goto_4

    :cond_3
    const/16 v3, 0xc

    if-lt v4, v3, :cond_8

    const-wide/32 v9, 0xbebc200

    cmp-long v3, v7, v9

    if-gtz v3, :cond_8

    const-wide/32 v9, 0xf4240

    cmp-long v3, v7, v9

    if-ltz v3, :cond_8

    const/16 v3, 0x32

    if-ge v5, v3, :cond_4

    goto/16 :goto_3

    :cond_4
    const/4 v4, 0x3

    new-array v9, v4, [Landroid/hardware/camera2/CaptureRequest;

    new-instance v10, Ljava/lang/StringBuilder;

    invoke-direct {v10}, Ljava/lang/StringBuilder;-><init>()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const/4 v11, 0x0

    :goto_1
    const-string v12, " ns ISO "

    if-ge v11, v4, :cond_5

    int-to-long v13, v5

    mul-long/2addr v13, v7

    :try_start_1
    sget-object v15, LX96Dark483;->PART:[I

    mul-int/lit8 v16, v11, 0x2

    move/from16 v17, v4

    aget v4, v15, v16

    move-wide/from16 v18, v7

    int-to-long v6, v4

    div-long/2addr v13, v6

    div-int v4, v5, v4

    invoke-static {v3, v4}, Ljava/lang/Math;->max(II)I

    move-result v4

    int-to-long v6, v4

    div-long/2addr v13, v6

    move-wide/from16 v6, v18

    invoke-static {v6, v7, v13, v14}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v13

    sget-object v8, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-static {v13, v14}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v3

    invoke-virtual {v0, v8, v3}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v8

    invoke-virtual {v0, v3, v8}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    invoke-virtual {v0}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v3

    aput-object v3, v9, v11

    const-string v3, "  1/"

    invoke-virtual {v10, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    aget v3, v15, v16

    invoke-virtual {v10, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, ": "

    invoke-virtual {v10, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v13, v14}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    add-int/lit8 v11, v11, 0x1

    move-wide v7, v6

    move/from16 v4, v17

    const/16 v3, 0x32

    goto :goto_1

    :cond_5
    move/from16 v17, v4

    move-wide v6, v7

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    move-object/from16 v4, p1

    check-cast v4, Ljava/lang/Long;

    invoke-virtual {v0, v3, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    move-object/from16 v4, p2

    check-cast v4, Ljava/lang/Integer;

    invoke-virtual {v0, v3, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    const/16 v0, 0x485

    const-wide/16 v3, 0x5

    const/4 v8, 0x0

    invoke-static {v0, v3, v4, v8}, LX96Cfa187;->d(IJI)I

    move-result v0

    add-int/lit8 v0, v0, -0x1

    and-int/lit8 v0, v0, 0x3

    mul-int/lit8 v0, v0, 0x4

    add-int/lit8 v3, v0, 0x9

    invoke-static {v3}, LX96Dark483;->state(I)F

    move-result v3

    add-int/lit8 v4, v0, 0xa

    invoke-static {v4}, LX96Dark483;->state(I)F

    move-result v4

    add-int/lit8 v0, v0, 0xb

    invoke-static {v0}, LX96Dark483;->state(I)F

    move-result v0

    long-to-double v13, v6

    move-object v8, v10

    int-to-double v10, v5

    mul-double/2addr v13, v10

    const-wide v10, 0x412e848000000000L    # 1000000.0

    div-double/2addr v13, v10

    move-wide/from16 p0, v10

    float-to-double v10, v3

    div-double/2addr v13, v10

    const-wide v10, 0x4046800000000000L    # 45.0

    cmpl-double v10, v13, v10

    const/4 v11, 0x0

    if-lez v10, :cond_6

    const-wide v15, 0x405b800000000000L    # 110.0

    cmpg-double v10, v13, v15

    if-gez v10, :cond_6

    cmpl-float v10, v4, v11

    if-lez v10, :cond_6

    cmpl-float v10, v0, v3

    if-ltz v10, :cond_6

    mul-double v13, v13, p0

    iput-wide v13, v2, LX96Dark483;->unit:D

    iput v4, v2, LX96Dark483;->room:F

    div-float v4, v0, v3

    float-to-double v13, v4

    iput-wide v13, v2, LX96Dark483;->range:D

    :cond_6
    iput-wide v6, v2, LX96Dark483;->et:J

    iput v5, v2, LX96Dark483;->iso:I

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v13

    const-wide/16 v15, 0x4e20

    add-long/2addr v13, v15

    iput-wide v13, v2, LX96Dark483;->until:J

    iput-object v9, v2, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    sget v4, LX96Dark483;->blown:I

    invoke-static {v8}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v8

    sget-object v9, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v10, "; GCam\'s plan: white %.1f ms, room %.1f ms%s"

    invoke-static {v3}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v3

    invoke-static {v0}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v0

    iget v2, v2, LX96Dark483;->room:F

    cmpl-float v2, v2, v11

    if-lez v2, :cond_7

    const-string v2, ""

    goto :goto_2

    :cond_7
    const-string v2, ", does not fit"

    :goto_2
    filled-new-array {v3, v0, v2}, [Ljava/lang/Object;

    move-result-object v0

    invoke-static {v9, v10, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    const-string v3, "X96_483 blown in the viewfinder: "

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, " of a million places; two dark frames each,"

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, ", regular "

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v6, v7}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :cond_8
    :goto_3
    move-wide v6, v7

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " frames, "

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v6, v7}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v2, " ns, ISO "

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :cond_9
    :goto_4
    const-string v0, "X96_483 no dark frames: GCam plans one itself"

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_a
    :goto_5
    return-void
.end method

.method private static put(ID)V
    .locals 2

    int-to-long v0, p0

    double-to-float p0, p1

    invoke-static {p0}, Ljava/lang/Float;->floatToRawIntBits(F)I

    move-result p0

    const/16 p1, 0x486

    invoke-static {p1, v0, v1, p0}, LX96Cfa187;->d(IJI)I

    return-void
.end method

.method private release(Ljava/lang/String;)V
    .locals 11

    const/4 v0, 0x0

    iput-boolean v0, p0, LX96Dark483;->open:Z

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_483 "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    if-nez p1, :cond_0

    const-string p1, ""

    goto :goto_0

    :cond_0
    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ", "

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    :goto_0
    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    iget-object p1, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {p1}, Ljava/util/ArrayList;->size()I

    move-result p1

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " frames (light, own light / expected, contrast):"

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :try_start_0
    invoke-direct {p0, v1}, LX96Dark483;->choose(Ljava/lang/StringBuilder;)I

    move-result p1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_1

    :catchall_0
    move-exception p1

    const/16 v2, 0x20

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    const/4 p1, -0x1

    :goto_1
    const-wide/high16 v2, 0x3ff0000000000000L    # 1.0

    if-ltz p1, :cond_2

    iget-object v4, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4, p1}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v4

    if-nez v4, :cond_1

    goto :goto_2

    :cond_1
    iget-object v4, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4, p1}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, [D

    aget-wide v4, v4, v0

    goto :goto_3

    :cond_2
    :goto_2
    move-wide v4, v2

    :goto_3
    const/4 v6, 0x1

    if-gez p1, :cond_3

    iget-object p1, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {p1}, Ljava/util/ArrayList;->size()I

    move-result p1

    sub-int/2addr p1, v6

    invoke-static {v6, p1}, Ljava/lang/Math;->min(II)I

    move-result p1

    :cond_3
    new-instance v7, Ljava/util/ArrayList;

    iget-object v8, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-direct {v7, v8}, Ljava/util/ArrayList;-><init>(Ljava/util/Collection;)V

    iput-object v7, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    invoke-virtual {v7, p1}, Ljava/util/ArrayList;->remove(I)Ljava/lang/Object;

    move-result-object v7

    check-cast v7, Lpng;

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v8

    iget-object v9, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    invoke-virtual {v9}, Ljava/util/ArrayList;->size()I

    move-result v10

    invoke-static {v6, v10}, Ljava/lang/Math;->min(II)I

    move-result v10

    invoke-virtual {v9, v10, v7}, Ljava/util/ArrayList;->add(ILjava/lang/Object;)V

    const/16 v7, 0x486

    const-wide/16 v9, 0x18

    invoke-static {v7, v9, v10, v0}, LX96Cfa187;->d(IJI)I

    cmpl-double v0, v4, v2

    if-lez v0, :cond_4

    const-string v0, "X96HL469"

    invoke-interface {v8, v0, v0}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    invoke-static {v6}, Lacquire;->pres469(I)V

    iget v0, p0, LX96Dark483;->room:F

    const/4 v2, 0x0

    cmpl-float v0, v0, v2

    if-lez v0, :cond_4

    iget-object v0, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v0, p1}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, [D

    aget-wide v2, v0, v6

    iget-wide v9, p0, LX96Dark483;->unit:D

    div-double/2addr v2, v9

    iget v0, p0, LX96Dark483;->room:F

    invoke-static {v2, v3, v0}, LX96Dark483;->ask(DF)V

    const-string v0, "X96H"

    invoke-interface {v8, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    instance-of v2, v0, Landroid/os/Handler;

    if-eqz v2, :cond_4

    check-cast v0, Landroid/os/Handler;

    const-wide/16 v2, 0x1b58

    invoke-virtual {v0, p0, v2, v3}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    :cond_4
    iget-object v0, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object v0

    :goto_4
    invoke-interface {v0}, Ljava/util/Iterator;->hasNext()Z

    move-result v2

    if-eqz v2, :cond_5

    invoke-interface {v0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Lpng;

    iget-object v3, p0, LX96Dark483;->line:Ljava/util/Queue;

    invoke-interface {v3, v2}, Ljava/util/Queue;->offer(Ljava/lang/Object;)Z

    goto :goto_4

    :cond_5
    iget-object v0, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->clear()V

    const-string v0, "; reference: number "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    add-int/2addr p1, v6

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " of the burst, 1/"

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    double-to-int p1, v4

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " of the light; looked at in "

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    iget-wide p0, p0, LX96Dark483;->spent:J

    invoke-virtual {v1, p0, p1}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " ms"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method static shot(Ljava/lang/Object;)V
    .locals 8

    const-string v0, "X96_483 no dark frames: "

    :try_start_0
    const-class v1, Lacquire;

    monitor-enter v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    :try_start_1
    sget-object v2, LX96Dark483;->cur:LX96Dark483;

    const/4 v3, 0x0

    sput-object v3, LX96Dark483;->cur:LX96Dark483;

    if-eqz v2, :cond_0

    iget-boolean v3, v2, LX96Dark483;->open:Z

    if-eqz v3, :cond_0

    iget-object v3, v2, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v3}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v3

    if-nez v3, :cond_0

    const-string v3, "next photo"

    invoke-direct {v2, v3}, LX96Dark483;->release(Ljava/lang/String;)V

    :cond_0
    monitor-exit v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    instance-of v1, p0, Lcom/google/googlex/gcam/ShotParams;

    if-eqz v1, :cond_8

    invoke-static {}, Lacquire;->on()Z

    move-result v1

    if-eqz v1, :cond_8

    const-string v1, "quick_save"

    invoke-static {v1}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v1

    const/4 v2, 0x3

    if-ne v1, v2, :cond_8

    const-string v1, "x96_dark483_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_1

    goto/16 :goto_2

    :cond_1
    sget v1, Lmod/what_now;->GetMode:I

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v2

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v4

    const/4 v5, 0x1

    if-eqz v1, :cond_2

    if-eq v1, v5, :cond_2

    const/4 v6, 0x7

    if-ne v1, v6, :cond_8

    :cond_2
    const-wide v6, 0x12a05f200L

    cmp-long v1, v2, v6

    if-lez v1, :cond_8

    const-string v1, "X96MANUALNS"

    invoke-interface {v4, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    if-nez v1, :cond_8

    const-string v1, "x"

    const-string v2, "X96PH469"

    invoke-interface {v4, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    invoke-virtual {v1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_3

    goto :goto_2

    :cond_3
    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v1

    sget-wide v3, LX96Dark483;->at:J

    sub-long/2addr v1, v3

    const-wide/16 v3, 0xbb8

    cmp-long v1, v1, v3

    if-gtz v1, :cond_6

    sget v2, LX96Dark483;->blown:I

    const/16 v3, 0x1f4

    if-ge v2, v3, :cond_4

    goto :goto_0

    :cond_4
    invoke-static {}, LX96Dark483;->hook()Z

    move-result v0

    if-nez v0, :cond_5

    goto :goto_2

    :cond_5
    check-cast p0, Lcom/google/googlex/gcam/ShotParams;

    iget-wide v0, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    invoke-static {v0, v1, p0, v5}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_base_frame_override_index_set(JLcom/google/googlex/gcam/ShotParams;I)V

    new-instance v0, LX96Dark483;

    invoke-direct {v0, p0}, LX96Dark483;-><init>(Ljava/lang/Object;)V

    sput-object v0, LX96Dark483;->cur:LX96Dark483;

    return-void

    :cond_6
    :goto_0
    if-lez v1, :cond_7

    const-string p0, "viewfinder not looked at"

    goto :goto_1

    :cond_7
    sget p0, LX96Dark483;->blown:I

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " of a million places blown in the viewfinder"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    :goto_1
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    return-void

    :catchall_0
    move-exception p0

    :try_start_3
    monitor-exit v1
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    :try_start_4
    throw p0
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    :catchall_1
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_483 photo as before: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_8
    :goto_2
    return-void
.end method

.method private static state(I)F
    .locals 3

    int-to-long v0, p0

    const/4 p0, 0x0

    const/16 v2, 0x485

    invoke-static {v2, v0, v1, p0}, LX96Cfa187;->d(IJI)I

    move-result p0

    invoke-static {p0}, Ljava/lang/Float;->intBitsToFloat(I)F

    move-result p0

    return p0
.end method

.method private tell()V
    .locals 2

    iget-object v0, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    const/4 v1, 0x0

    iput-object v1, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    if-eqz v0, :cond_0

    invoke-virtual {v0}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object p0

    :goto_0
    invoke-interface {p0}, Ljava/util/Iterator;->hasNext()Z

    move-result v0

    if-eqz v0, :cond_0

    invoke-interface {p0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lpng;

    invoke-static {v0}, LX96Hold;->frame(Lpng;)V

    goto :goto_0

    :cond_0
    return-void
.end method

.method private static declared-synchronized told(Z)V
    .locals 11

    const-class v0, LX96Dark483;

    monitor-enter v0

    :try_start_0
    sget-wide v1, LX96Dark483;->asked:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const-wide/16 v3, 0x0

    cmp-long v1, v1, v3

    if-nez v1, :cond_0

    monitor-exit v0

    return-void

    :cond_0
    const/16 v1, 0x485

    const-wide/16 v5, 0x4

    const/4 v2, 0x0

    :try_start_1
    invoke-static {v1, v5, v6, v2}, LX96Cfa187;->d(IJI)I

    move-result v1

    sget v5, LX96Dark483;->taken:I

    const/4 v6, 0x1

    if-eq v1, v5, :cond_1

    move v2, v6

    :cond_1
    if-nez v2, :cond_2

    if-nez p0, :cond_2

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v7

    sget-wide v9, LX96Dark483;->asked:J
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    sub-long/2addr v7, v9

    const-wide/16 v9, 0x1388

    cmp-long p0, v7, v9

    if-gez p0, :cond_2

    monitor-exit v0

    return-void

    :cond_2
    const-wide/16 v7, 0x0

    :try_start_2
    invoke-static {v6, v7, v8}, LX96Dark483;->put(ID)V

    sput-wide v3, LX96Dark483;->asked:J

    if-eqz v2, :cond_3

    sget-object p0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v1, "X96_484 room as bright as planned: %.1f (GCam measured %.1f on the dark frame)"

    const/4 v2, 0x2

    invoke-static {v2}, LX96Dark483;->state(I)F

    move-result v2

    invoke-static {v2}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v2

    const/4 v3, 0x3

    invoke-static {v3}, LX96Dark483;->state(I)F

    move-result v3

    invoke-static {v3}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v3

    filled-new-array {v2, v3}, [Ljava/lang/Object;

    move-result-object v2

    invoke-static {p0, v1, v2}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    goto :goto_0

    :cond_3
    const-string p0, "X96_484 GCam did not ask for the planned brightness"

    :goto_0
    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    monitor-exit v0

    return-void

    :catchall_0
    move-exception p0

    :try_start_3
    monitor-exit v0
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    throw p0
.end method


# virtual methods
.method public run()V
    .locals 2

    const-class v0, Lacquire;

    monitor-enter v0

    :try_start_0
    sget-object v1, LX96Dark483;->cur:LX96Dark483;

    if-ne v1, p0, :cond_0

    iget-boolean v1, p0, LX96Dark483;->open:Z

    if-eqz v1, :cond_0

    iget-object v1, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v1}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v1

    if-nez v1, :cond_0

    const-string v1, "a frame is missing"

    invoke-direct {p0, v1}, LX96Dark483;->release(Ljava/lang/String;)V

    invoke-direct {p0}, LX96Dark483;->tell()V

    :cond_0
    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    iget-boolean p0, p0, LX96Dark483;->open:Z

    if-nez p0, :cond_1

    const/4 p0, 0x0

    invoke-static {p0}, LX96Dark483;->told(Z)V

    :cond_1
    return-void

    :catchall_0
    move-exception p0

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method

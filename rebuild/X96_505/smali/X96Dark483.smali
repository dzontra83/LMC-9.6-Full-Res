.class public final LX96Dark483;
.super Ljava/lang/Object;
.source "X96Dark483.java"

# interfaces
.implements Ljava/lang/Runnable;


# static fields
.field private static final BLACK:I = 0x40

.field private static final DARK:J = 0x12a05f200L

.field private static final GLARE:D = 3.0

.field private static final LIT:J = 0x59682f00L

.field private static final MOST:D = 12.0

.field private static final SUN:D = 1.75

.field private static final WHITE:I = 0x3bf

.field private static asked:J = 0x0L

.field private static volatile at:J = 0x0L

.field private static volatile blown:I = 0x0

.field private static volatile cur:LX96Dark483; = null

.field private static volatile few:I = -0x1

.field private static volatile hook:I

.field private static taken:I


# instance fields
.field private dark:[Landroid/hardware/camera2/CaptureRequest;

.field private day:Z

.field private each:I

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

.field private kind:[[J

.field private lead:I

.field private line:Ljava/util/Queue;

.field private noisy:D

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

.field private own:Z

.field private params:Ljava/lang/Object;

.field private part:[D

.field private final pics:Ljava/util/ArrayList;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/ArrayList<",
            "Landroid/media/Image;",
            ">;"
        }
    .end annotation
.end field

.field private room:F

.field private spent:J

.field private final thread:Ljava/lang/Thread;

.field private unit:D

.field private until:J

.field private why:Ljava/lang/String;


# direct methods
.method static constructor <clinit>()V
    .locals 0

    return-void
.end method

.method private constructor <init>(Ljava/lang/Object;Z)V
    .locals 3

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;

    move-result-object v0

    iput-object v0, p0, LX96Dark483;->thread:Ljava/lang/Thread;

    const/4 v0, 0x1

    iput-boolean v0, p0, LX96Dark483;->open:Z

    const/4 v1, 0x2

    iput v1, p0, LX96Dark483;->each:I

    const-wide/high16 v1, 0x3ff0000000000000L    # 1.0

    iput-wide v1, p0, LX96Dark483;->noisy:D

    new-instance v1, Ljava/util/ArrayList;

    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    iput-object v1, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    new-instance v1, Ljava/util/ArrayList;

    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    iput-object v1, p0, LX96Dark483;->pics:Ljava/util/ArrayList;

    new-instance v1, Ljava/util/ArrayList;

    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    iput-object v1, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    iput-object p1, p0, LX96Dark483;->params:Ljava/lang/Object;

    iput-boolean p2, p0, LX96Dark483;->day:Z

    if-eqz p2, :cond_0

    iput v0, p0, LX96Dark483;->each:I

    :cond_0
    return-void
.end method

.method private static as484()Z
    .locals 1

    const-string v0, "x96_dark485_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    return v0
.end method

.method private static as485()Z
    .locals 1

    const-string v0, "x96_dark486_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    return v0
.end method

.method private static declared-synchronized ask(DFZ)V
    .locals 10

    const-class v0, LX96Dark483;

    monitor-enter v0

    const-wide/16 v1, 0x0

    const/4 v3, 0x1

    :try_start_0
    invoke-static {v3, v1, v2}, LX96Dark483;->put(ID)V

    const/16 v4, 0x485

    const-wide/16 v5, 0x4

    const/4 v7, 0x0

    invoke-static {v4, v5, v6, v7}, LX96Cfa187;->d(IJI)I

    move-result v4

    sput v4, LX96Dark483;->taken:I

    if-eqz p3, :cond_0

    float-to-double v4, p2

    const-wide/high16 v8, 0x3fe0000000000000L    # 0.5

    mul-double/2addr v4, v8

    goto :goto_0

    :cond_0
    float-to-double v4, p2

    const-wide v8, 0x3feccccccccccccdL    # 0.9

    mul-double/2addr v4, v8

    sget p2, LX96Tap500;->floor:F

    float-to-double v8, p2

    invoke-static {v4, v5, v8, v9}, Ljava/lang/Math;->max(DD)D

    move-result-wide v4

    :goto_0
    const/4 p2, 0x2

    invoke-static {p2, v4, v5}, LX96Dark483;->put(ID)V

    if-eqz p3, :cond_1

    const-wide/high16 v1, 0x4028000000000000L    # 12.0

    :cond_1
    const/16 p2, 0x1c

    invoke-static {p2, v1, v2}, LX96Dark483;->put(ID)V

    const-wide/high16 p2, 0x3fe8000000000000L    # 0.75

    mul-double/2addr p2, p0

    invoke-static {v7, p2, p3}, LX96Dark483;->put(ID)V

    const-wide p2, 0x3ff051eb851eb852L    # 1.02

    mul-double/2addr p0, p2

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

    iget-object v2, v0, LX96Dark483;->part:[D

    array-length v2, v2

    new-array v3, v2, [D

    iget-object v4, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object v4

    const-wide/16 v5, 0x0

    move-wide v7, v5

    :cond_0
    :goto_0
    invoke-interface {v4}, Ljava/util/Iterator;->hasNext()Z

    move-result v9

    const/4 v10, 0x2

    const/4 v11, 0x0

    if-eqz v9, :cond_1

    invoke-interface {v4}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v9

    check-cast v9, [D

    if-eqz v9, :cond_0

    aget-wide v11, v9, v11

    cmpl-double v11, v11, v5

    if-nez v11, :cond_0

    aget-wide v9, v9, v10

    invoke-static {v7, v8, v9, v10}, Ljava/lang/Math;->max(DD)D

    move-result-wide v7

    goto :goto_0

    :cond_1
    iget-object v4, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object v4

    move v9, v11

    :goto_1
    invoke-interface {v4}, Ljava/util/Iterator;->hasNext()Z

    move-result v12

    const-wide/high16 v15, 0x4008000000000000L    # 3.0

    const/16 v17, 0x3

    if-eqz v12, :cond_8

    invoke-interface {v4}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v12

    check-cast v12, [D

    if-nez v12, :cond_2

    const-string v12, " ?"

    invoke-virtual {v1, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    goto :goto_1

    :cond_2
    cmpl-double v15, v7, v15

    const/16 v16, 0x4

    if-lez v15, :cond_3

    aget-wide v18, v12, v10

    aget-wide v20, v12, v16

    mul-double v18, v18, v20

    div-double v18, v18, v7

    goto :goto_2

    :cond_3
    const-wide/high16 v18, 0x3ff0000000000000L    # 1.0

    :goto_2
    sget-object v15, Ljava/util/Locale;->US:Ljava/util/Locale;

    aget-wide v20, v12, v16

    invoke-static/range {v20 .. v21}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v10

    move/from16 v20, v11

    invoke-static/range {v18 .. v19}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v11

    aget-wide v22, v12, v17

    const-wide v24, 0x3fe3333333333333L    # 0.6

    invoke-static/range {v22 .. v23}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v13

    filled-new-array {v10, v11, v13}, [Ljava/lang/Object;

    move-result-object v10

    const-string v11, " 1/%.1f %.2f %.0f"

    invoke-static {v15, v11, v10}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v10

    invoke-virtual {v1, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    iget-boolean v10, v0, LX96Dark483;->day:Z

    if-eqz v10, :cond_4

    const-wide/high16 v13, 0x3fe8000000000000L    # 0.75

    goto :goto_3

    :cond_4
    move-wide/from16 v13, v24

    :goto_3
    cmpg-double v11, v18, v13

    if-ltz v11, :cond_7

    if-eqz v10, :cond_5

    const-wide v10, 0x3ff547ae147ae148L    # 1.33

    goto :goto_4

    :cond_5
    const-wide v10, 0x3ffb333333333333L    # 1.7

    :goto_4
    cmpl-double v10, v18, v10

    if-lez v10, :cond_6

    goto :goto_5

    :cond_6
    aget-wide v10, v12, v20

    double-to-int v10, v10

    invoke-static {v9, v10}, Ljava/lang/Math;->max(II)I

    move-result v9

    aget-wide v10, v12, v17

    invoke-static {v5, v6, v10, v11}, Ljava/lang/Math;->max(DD)D

    move-result-wide v5

    goto :goto_6

    :cond_7
    :goto_5
    const-wide/high16 v10, -0x4010000000000000L    # -1.0

    aput-wide v10, v12, v20

    :goto_6
    move/from16 v11, v20

    const/4 v10, 0x2

    goto/16 :goto_1

    :cond_8
    move/from16 v20, v11

    const-wide v24, 0x3fe3333333333333L    # 0.6

    iget-object v4, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object v4

    move/from16 v7, v20

    :cond_9
    invoke-interface {v4}, Ljava/util/Iterator;->hasNext()Z

    move-result v8

    if-eqz v8, :cond_a

    invoke-interface {v4}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v8

    check-cast v8, [D

    if-eqz v8, :cond_9

    aget-wide v10, v8, v20

    int-to-double v12, v9

    cmpl-double v10, v10, v12

    if-nez v10, :cond_9

    add-int/lit8 v7, v7, 0x1

    move/from16 v10, v20

    :goto_7
    if-ge v10, v2, :cond_9

    aget-wide v11, v3, v10

    add-int/lit8 v13, v10, 0x6

    aget-wide v13, v8, v13

    add-double/2addr v11, v13

    aput-wide v11, v3, v10

    add-int/lit8 v10, v10, 0x1

    goto :goto_7

    :cond_a
    const-string v4, "; brighter than the white of"

    invoke-virtual {v1, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v4, v20

    :goto_8
    if-gt v4, v9, :cond_b

    sget-object v8, Ljava/util/Locale;->US:Ljava/util/Locale;

    iget-object v10, v0, LX96Dark483;->part:[D

    aget-wide v10, v10, v4

    invoke-static {v10, v11}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v10

    const-wide/high16 v11, 0x4059000000000000L    # 100.0

    aget-wide v13, v3, v4

    mul-double/2addr v13, v11

    const/4 v11, 0x1

    invoke-static {v7, v11}, Ljava/lang/Math;->max(II)I

    move-result v11

    int-to-double v11, v11

    div-double/2addr v13, v11

    invoke-static {v13, v14}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v11

    filled-new-array {v10, v11}, [Ljava/lang/Object;

    move-result-object v10

    const-string v11, " 1/%.1f %.3f %%"

    invoke-static {v8, v11, v10}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v8

    invoke-virtual {v1, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    add-int/lit8 v4, v4, 0x1

    goto :goto_8

    :cond_b
    move/from16 v4, v20

    :goto_9
    if-ge v4, v9, :cond_f

    aget-wide v10, v3, v4

    iget-boolean v8, v0, LX96Dark483;->day:Z

    if-eqz v8, :cond_d

    if-nez v4, :cond_c

    const-wide v12, 0x3f889374bc6a7efaL    # 0.012

    goto :goto_a

    :cond_c
    const-wide v12, 0x3f9eb851eb851eb8L    # 0.03

    goto :goto_a

    :cond_d
    iget-object v8, v0, LX96Dark483;->part:[D

    aget-wide v12, v8, v4

    cmpg-double v8, v12, v15

    if-gez v8, :cond_e

    const-wide v12, 0x3f2a36e2eb1c432dL    # 2.0E-4

    goto :goto_a

    :cond_e
    const-wide v12, 0x3f3a36e2eb1c432dL    # 4.0E-4

    :goto_a
    move-object v8, v3

    move v14, v4

    int-to-double v3, v7

    mul-double/2addr v12, v3

    cmpl-double v3, v10, v12

    if-lez v3, :cond_10

    add-int/lit8 v4, v14, 0x1

    move-object v3, v8

    goto :goto_9

    :cond_f
    move v14, v4

    :cond_10
    move/from16 v4, v20

    const/4 v7, -0x1

    :goto_b
    if-ge v4, v2, :cond_1a

    add-int v8, v14, v4

    if-ge v8, v2, :cond_11

    goto :goto_c

    :cond_11
    add-int/lit8 v8, v2, -0x1

    sub-int/2addr v8, v4

    :goto_c
    move/from16 v9, v20

    const/4 v10, -0x1

    :goto_d
    iget-object v11, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v11}, Ljava/util/ArrayList;->size()I

    move-result v11

    if-ge v9, v11, :cond_15

    iget-object v11, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v11, v9}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v11

    check-cast v11, [D

    if-eqz v11, :cond_13

    aget-wide v12, v11, v20

    move/from16 v19, v4

    int-to-double v3, v8

    cmpl-double v3, v12, v3

    if-nez v3, :cond_14

    if-ltz v10, :cond_12

    aget-wide v3, v11, v17

    iget-object v11, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v11, v10}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v11

    check-cast v11, [D

    aget-wide v11, v11, v17

    cmpl-double v3, v3, v11

    if-lez v3, :cond_14

    :cond_12
    move v10, v9

    goto :goto_e

    :cond_13
    move/from16 v19, v4

    :cond_14
    :goto_e
    add-int/lit8 v9, v9, 0x1

    move/from16 v4, v19

    goto :goto_d

    :cond_15
    move/from16 v19, v4

    if-gez v10, :cond_16

    goto :goto_f

    :cond_16
    if-gez v7, :cond_17

    move v7, v10

    :cond_17
    iget-object v3, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v3, v10}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, [D

    const/4 v4, 0x5

    aget-wide v3, v3, v4

    mul-double/2addr v3, v15

    cmpg-double v3, v5, v3

    if-lez v3, :cond_19

    iget-object v3, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v3, v10}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, [D

    aget-wide v3, v3, v17

    mul-double v11, v5, v24

    cmpl-double v3, v3, v11

    if-ltz v3, :cond_18

    goto :goto_10

    :cond_18
    sget-object v3, Ljava/util/Locale;->US:Ljava/util/Locale;

    iget-object v4, v0, LX96Dark483;->part:[D

    aget-wide v8, v4, v8

    invoke-static {v8, v9}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v4

    filled-new-array {v4}, [Ljava/lang/Object;

    move-result-object v4

    const-string v8, "; 1/%.1f only blurred"

    invoke-static {v3, v8, v4}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    invoke-virtual {v1, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :goto_f
    add-int/lit8 v4, v19, 0x1

    goto/16 :goto_b

    :cond_19
    :goto_10
    return v10

    :cond_1a
    return v7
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

    iget-object v1, v0, LX96Dark483;->pics:Ljava/util/ArrayList;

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

    invoke-direct {p0}, LX96Dark483;->look()I

    move-result v1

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

.method private static dim(J)Z
    .locals 2

    const-wide/32 v0, 0x59682f00

    cmp-long v0, p0, v0

    if-lez v0, :cond_1

    const-wide v0, 0x12a05f200L

    cmp-long p0, p0, v0

    if-gtz p0, :cond_0

    invoke-static {}, LX96Dark483;->as484()Z

    move-result p0

    if-nez p0, :cond_1

    :cond_0
    const/4 p0, 0x1

    return p0

    :cond_1
    const/4 p0, 0x0

    return p0
.end method

.method static few(JI)Z
    .locals 7

    sget v0, LX96Dark483;->few:I

    if-ltz v0, :cond_2

    long-to-double v1, p0

    int-to-double v3, p2

    mul-double/2addr v1, v3

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v3

    long-to-double v3, v3

    const-wide/high16 v5, 0x3ff8000000000000L    # 1.5

    mul-double/2addr v3, v5

    cmpl-double v1, v1, v3

    if-gtz v1, :cond_2

    const-string v1, "x96_few496_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v1

    if-eqz v1, :cond_0

    goto :goto_0

    :cond_0
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v1

    const-string v2, "X96HL469"

    invoke-virtual {v1, v2, v2}, Ljava/util/Properties;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    if-nez v1, :cond_1

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "X96_496 only "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " of a million places blown in the viewfinder: the regular frames keep their light, "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p0, p1}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " ns ISO "

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    const/4 p0, 0x1

    return p0

    :cond_2
    :goto_0
    const/4 p0, 0x0

    return p0
.end method

.method private fits(JI)Z
    .locals 30

    move-object/from16 v0, p0

    move-wide/from16 v1, p1

    move/from16 v3, p3

    iget-object v4, v0, LX96Dark483;->kind:[[J

    const/4 v5, 0x1

    const/4 v6, 0x0

    if-eqz v4, :cond_1

    array-length v4, v4

    if-lez v4, :cond_0

    iget-wide v7, v0, LX96Dark483;->et:J

    cmp-long v1, v7, v1

    if-nez v1, :cond_0

    iget v0, v0, LX96Dark483;->iso:I

    if-ne v0, v3, :cond_0

    return v5

    :cond_0
    return v6

    :cond_1
    new-array v4, v6, [[J

    iput-object v4, v0, LX96Dark483;->kind:[[J

    iput-wide v1, v0, LX96Dark483;->et:J

    iput v3, v0, LX96Dark483;->iso:I

    iget-boolean v4, v0, LX96Dark483;->day:Z

    if-eqz v4, :cond_2

    invoke-direct/range {p0 .. p3}, LX96Dark483;->sun(JI)Z

    move-result v0

    return v0

    :cond_2
    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v4

    const-string v7, "X96PSZ"

    invoke-interface {v4, v7}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v7

    const-string v8, "X96VET"

    invoke-interface {v4, v8}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v8

    invoke-static {}, Lacquire;->he()Z

    move-result v9

    const/4 v10, 0x2

    if-eqz v9, :cond_4

    instance-of v9, v7, Ljava/lang/Long;

    if-eqz v9, :cond_3

    check-cast v7, Ljava/lang/Long;

    invoke-virtual {v7}, Ljava/lang/Long;->intValue()I

    move-result v7

    goto :goto_0

    :cond_3
    move v7, v6

    goto :goto_0

    :cond_4
    invoke-static {}, LX96Mem489;->frames()I

    move-result v7

    add-int/2addr v7, v10

    :goto_0
    const-string v9, "X96P2"

    invoke-interface {v4, v9}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v9

    if-eqz v9, :cond_5

    move v9, v5

    goto :goto_1

    :cond_5
    move v9, v6

    :goto_1
    iput-boolean v9, v0, LX96Dark483;->own:Z

    if-nez v9, :cond_7

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v11

    const-wide v13, 0x12a05f200L

    cmp-long v9, v11, v13

    if-gtz v9, :cond_6

    goto :goto_2

    :cond_6
    move v9, v6

    goto :goto_3

    :cond_7
    :goto_2
    move v9, v5

    :goto_3
    iget-boolean v11, v0, LX96Dark483;->own:Z

    if-eqz v11, :cond_8

    invoke-static {}, LX96Dark483;->as484()Z

    move-result v11

    if-nez v11, :cond_9

    :cond_8
    const-string v11, "X96P2BAD"

    invoke-interface {v4, v11}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    if-eqz v4, :cond_a

    :cond_9
    const-string v1, "GCam plans one itself"

    iput-object v1, v0, LX96Dark483;->why:Ljava/lang/String;

    return v6

    :cond_a
    const/16 v4, 0xc

    if-ge v7, v4, :cond_b

    move v11, v5

    goto :goto_4

    :cond_b
    move v11, v6

    :goto_4
    invoke-static {}, LX96Dark483;->as485()Z

    move-result v12

    if-eqz v12, :cond_c

    goto :goto_5

    :cond_c
    const/16 v4, 0x8

    :goto_5
    if-lt v7, v4, :cond_21

    const-wide/32 v13, 0xbebc200

    cmp-long v4, v1, v13

    if-gtz v4, :cond_21

    const-wide/32 v13, 0xf4240

    cmp-long v4, v1, v13

    if-ltz v4, :cond_21

    const/16 v4, 0x32

    if-ge v3, v4, :cond_d

    goto/16 :goto_13

    :cond_d
    const/16 v7, 0x485

    const-wide/16 v13, 0x5

    invoke-static {v7, v13, v14, v6}, LX96Cfa187;->d(IJI)I

    move-result v7

    sub-int/2addr v7, v5

    and-int/lit8 v7, v7, 0x3

    mul-int/lit8 v7, v7, 0x4

    add-int/lit8 v13, v7, 0x9

    invoke-static {v13}, LX96Dark483;->state(I)F

    move-result v13

    add-int/lit8 v14, v7, 0xa

    invoke-static {v14}, LX96Dark483;->state(I)F

    move-result v14

    add-int/lit8 v7, v7, 0xb

    invoke-static {v7}, LX96Dark483;->state(I)F

    move-result v7

    sget v15, LX96Tap500;->floor:F

    const/16 v16, 0x0

    cmpl-float v17, v14, v16

    if-lez v17, :cond_e

    cmpl-float v17, v15, v14

    if-lez v17, :cond_e

    div-float v14, v15, v14

    mul-float/2addr v7, v14

    move v14, v15

    :cond_e
    long-to-double v1, v1

    move v15, v5

    int-to-double v4, v3

    mul-double v18, v1, v4

    const-wide v20, 0x412e848000000000L    # 1000000.0

    div-double v22, v18, v20

    move/from16 v24, v11

    float-to-double v10, v13

    div-double v22, v22, v10

    const-wide v25, 0x4046800000000000L    # 45.0

    cmpl-double v3, v22, v25

    const-wide/high16 v25, 0x4010000000000000L    # 4.0

    if-lez v3, :cond_10

    const-wide v27, 0x405b800000000000L    # 110.0

    cmpg-double v3, v22, v27

    if-gez v3, :cond_10

    cmpl-float v3, v14, v16

    if-lez v3, :cond_10

    cmpl-float v3, v7, v13

    if-ltz v3, :cond_10

    move/from16 v27, v6

    move/from16 v28, v7

    mul-double v6, v22, v20

    iput-wide v6, v0, LX96Dark483;->unit:D

    iput v14, v0, LX96Dark483;->room:F

    if-eqz v9, :cond_f

    const-wide/high16 v6, 0x402d000000000000L    # 14.5

    goto :goto_6

    :cond_f
    const-wide/high16 v6, 0x4032000000000000L    # 18.0

    :goto_6
    mul-double/2addr v6, v10

    move/from16 v3, v28

    float-to-double v10, v3

    div-double/2addr v6, v10

    goto :goto_7

    :cond_10
    move/from16 v27, v6

    move v3, v7

    move-wide/from16 v6, v25

    :goto_7
    sget-object v10, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v13}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v11

    invoke-static {v3}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v3

    iget v13, v0, LX96Dark483;->room:F

    cmpl-float v13, v13, v16

    if-lez v13, :cond_11

    const-string v13, ""

    goto :goto_8

    :cond_11
    const-string v13, ", does not fit"

    :goto_8
    filled-new-array {v11, v3, v13}, [Ljava/lang/Object;

    move-result-object v3

    const-string v11, "GCam\'s plan: white %.1f ms, room %.1f ms%s"

    invoke-static {v10, v11, v3}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    iput-object v3, v0, LX96Dark483;->why:Ljava/lang/String;

    instance-of v3, v8, Ljava/lang/Long;

    const-wide v10, 0x416312d000000000L    # 1.0E7

    if-eqz v3, :cond_12

    check-cast v8, Ljava/lang/Long;

    invoke-virtual {v8}, Ljava/lang/Long;->longValue()J

    move-result-wide v13

    long-to-double v13, v13

    div-double/2addr v13, v10

    goto :goto_9

    :cond_12
    const-wide/16 v13, 0x0

    :goto_9
    invoke-static {v13, v14}, Ljava/lang/Math;->rint(D)D

    move-result-wide v20

    sub-double v20, v13, v20

    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->abs(D)D

    move-result-wide v20

    const-wide v28, 0x3f847ae147ae147bL    # 0.01

    cmpl-double v3, v20, v28

    if-lez v3, :cond_13

    const-wide v20, 0x3ff3333333333333L    # 1.2

    mul-double v13, v13, v20

    invoke-static {v13, v14}, Ljava/lang/Math;->rint(D)D

    move-result-wide v20

    sub-double v13, v13, v20

    invoke-static {v13, v14}, Ljava/lang/Math;->abs(D)D

    move-result-wide v13

    cmpg-double v3, v13, v28

    if-gez v3, :cond_13

    const-wide v10, 0x415fca0555555555L    # 8333333.333333333

    :cond_13
    const-wide v13, 0x4051400000000000L    # 69.0

    cmpl-double v3, v22, v13

    if-lez v3, :cond_14

    const-wide v13, 0x4052c00000000000L    # 75.0

    cmpg-double v3, v22, v13

    if-gez v3, :cond_14

    const/16 v3, 0x48

    goto :goto_a

    :cond_14
    const/16 v3, 0x32

    :goto_a
    new-instance v8, Ljava/util/ArrayList;

    invoke-direct {v8}, Ljava/util/ArrayList;-><init>()V

    new-instance v13, Ljava/util/ArrayList;

    invoke-direct {v13}, Ljava/util/ArrayList;-><init>()V

    if-nez v9, :cond_16

    if-eqz v24, :cond_15

    goto :goto_b

    :cond_15
    const-wide/high16 v25, 0x4020000000000000L    # 8.0

    :cond_16
    :goto_b
    move-wide/from16 v16, v4

    move-wide/from16 v4, v25

    invoke-static {v4, v5, v6, v7}, Ljava/lang/Math;->min(DD)D

    move-result-wide v4

    const-wide v6, 0x4058c00000000000L    # 99.0

    :goto_c
    const-wide/high16 v20, 0x3ff8000000000000L    # 1.5

    cmpl-double v9, v4, v20

    if-ltz v9, :cond_1b

    div-double v20, v18, v4

    div-double v22, v16, v4

    const-wide v25, 0x3eb0c6f7a0b5ed8dL    # 1.0E-6

    move-wide/from16 p1, v4

    add-double v4, v22, v25

    double-to-int v4, v4

    invoke-static {v3, v4}, Ljava/lang/Math;->max(II)I

    move-result v4

    move-wide/from16 v22, v6

    int-to-double v5, v4

    div-double v5, v20, v5

    invoke-static {v1, v2, v5, v6}, Ljava/lang/Math;->min(DD)D

    move-result-wide v5

    div-double v25, v5, v10

    const-wide v28, 0x3f947ae147ae147bL    # 0.02

    add-double v25, v25, v28

    invoke-static/range {v25 .. v26}, Ljava/lang/Math;->floor(D)D

    move-result-wide v25

    move/from16 p3, v4

    move-wide/from16 v28, v5

    mul-double v4, v25, v10

    const-wide v6, 0x3fef5c28f5c28f5cL    # 0.98

    mul-double/2addr v6, v10

    cmpg-double v6, v28, v6

    if-gez v6, :cond_17

    invoke-static {v1, v2, v10, v11}, Ljava/lang/Math;->min(DD)D

    move-result-wide v5

    move-wide/from16 v25, v1

    move v4, v3

    goto :goto_d

    :cond_17
    const-wide v6, 0x4007333333333333L    # 2.9

    mul-double/2addr v6, v10

    cmpg-double v6, v28, v6

    if-gez v6, :cond_18

    const-wide v6, 0x3fe199999999999aL    # 0.55

    mul-double v6, v6, v28

    cmpl-double v6, v4, v6

    if-ltz v6, :cond_18

    invoke-static {v1, v2, v4, v5}, Ljava/lang/Math;->min(DD)D

    move-result-wide v5

    div-double v20, v20, v5

    move-wide/from16 v25, v1

    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->rint(D)D

    move-result-wide v1

    double-to-int v1, v1

    invoke-static {v3, v1}, Ljava/lang/Math;->max(II)I

    move-result v4

    goto :goto_d

    :cond_18
    move-wide/from16 v25, v1

    move/from16 v4, p3

    move-wide/from16 v5, v28

    :goto_d
    int-to-double v1, v4

    mul-double/2addr v1, v5

    div-double v1, v18, v1

    const-wide v20, 0x3ff7ae147ae147aeL    # 1.48

    cmpg-double v7, v1, v20

    if-ltz v7, :cond_1a

    const-wide v20, 0x3ff599999999999aL    # 1.35

    mul-double v20, v20, v1

    cmpl-double v7, v20, v22

    if-lez v7, :cond_19

    goto :goto_e

    :cond_19
    double-to-long v5, v5

    move-wide/from16 v20, v1

    int-to-long v1, v4

    const/4 v4, 0x2

    new-array v7, v4, [J

    aput-wide v5, v7, v27

    aput-wide v1, v7, v15

    invoke-virtual {v8, v7}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    invoke-static/range {v20 .. v21}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v1

    move/from16 v2, v27

    invoke-virtual {v13, v2, v1}, Ljava/util/ArrayList;->add(ILjava/lang/Object;)V

    move-wide/from16 v6, v20

    goto :goto_f

    :cond_1a
    :goto_e
    move/from16 v2, v27

    const/4 v4, 0x2

    move-wide/from16 v6, v22

    :goto_f
    const-wide/high16 v20, 0x4000000000000000L    # 2.0

    div-double v20, p1, v20

    move/from16 v27, v2

    move-wide/from16 v4, v20

    move-wide/from16 v1, v25

    goto/16 :goto_c

    :cond_1b
    move/from16 v2, v27

    if-eqz v24, :cond_1c

    invoke-virtual {v8}, Ljava/util/ArrayList;->size()I

    move-result v1

    if-le v1, v15, :cond_1c

    invoke-virtual {v8, v2}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, [J

    invoke-virtual {v13}, Ljava/util/ArrayList;->size()I

    move-result v2

    sub-int/2addr v2, v15

    invoke-virtual {v13, v2}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Ljava/lang/Double;

    invoke-virtual {v2}, Ljava/lang/Double;->doubleValue()D

    invoke-virtual {v8}, Ljava/util/ArrayList;->clear()V

    invoke-virtual {v13}, Ljava/util/ArrayList;->clear()V

    invoke-virtual {v8, v1}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    invoke-virtual {v13, v2}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    :cond_1c
    const-wide/high16 v1, 0x3ff0000000000000L    # 1.0

    if-eqz v12, :cond_1d

    move-wide v3, v1

    goto :goto_10

    :cond_1d
    invoke-static {}, Lacquire;->he()Z

    move-result v3

    if-eqz v3, :cond_1e

    const-wide/high16 v20, 0x4004000000000000L    # 2.5

    :cond_1e
    move-wide/from16 v3, v20

    :goto_10
    iput-wide v3, v0, LX96Dark483;->noisy:D

    invoke-virtual {v8}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v3

    if-eqz v3, :cond_1f

    iget-object v1, v0, LX96Dark483;->why:Ljava/lang/String;

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "none fits, "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    iput-object v1, v0, LX96Dark483;->why:Ljava/lang/String;

    :goto_11
    const/16 v27, 0x0

    return v27

    :cond_1f
    const/16 v27, 0x0

    invoke-virtual {v13}, Ljava/util/ArrayList;->size()I

    move-result v3

    const/4 v15, 0x1

    add-int/2addr v3, v15

    new-array v3, v3, [D

    iput-object v3, v0, LX96Dark483;->part:[D

    aput-wide v1, v3, v27

    const/4 v1, 0x1

    :goto_12
    iget-object v2, v0, LX96Dark483;->part:[D

    array-length v3, v2

    if-ge v1, v3, :cond_20

    add-int/lit8 v3, v1, -0x1

    invoke-virtual {v13, v3}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, Ljava/lang/Double;

    invoke-virtual {v3}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v3

    aput-wide v3, v2, v1

    add-int/lit8 v1, v1, 0x1

    goto :goto_12

    :cond_20
    iget-object v1, v0, LX96Dark483;->kind:[[J

    invoke-virtual {v8, v1}, Ljava/util/ArrayList;->toArray([Ljava/lang/Object;)[Ljava/lang/Object;

    move-result-object v1

    check-cast v1, [[J

    iput-object v1, v0, LX96Dark483;->kind:[[J

    const/4 v15, 0x1

    return v15

    :cond_21
    :goto_13
    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v4, v7}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v5, " frames, "

    invoke-virtual {v4, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ns, ISO "

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    iput-object v1, v0, LX96Dark483;->why:Ljava/lang/String;

    goto :goto_11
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

.method private static gcams(Lpng;)Z
    .locals 3

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96USET189"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    instance-of v1, v0, Ljava/util/Map;

    if-eqz v1, :cond_0

    check-cast v0, Ljava/util/Map;

    invoke-virtual {p0}, Lpng;->d()J

    move-result-wide v1

    invoke-static {v1, v2}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object p0

    invoke-interface {v0, p0}, Ljava/util/Map;->containsKey(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
.end method

.method static hook()Z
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

.method private look()I
    .locals 1

    iget v0, p0, LX96Dark483;->each:I

    iget-object p0, p0, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    array-length p0, p0

    mul-int/2addr v0, p0

    add-int/lit8 v0, v0, 0x2

    return v0
.end method

.method static look(Ljava/lang/Object;)V
    .locals 18

    move-object/from16 v0, p0

    :try_start_0
    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v1

    instance-of v3, v0, Lprw;

    if-eqz v3, :cond_9

    invoke-static {}, Lacquire;->on()Z

    move-result v3

    if-eqz v3, :cond_9

    invoke-static {v1, v2}, LX96Dark483;->dim(J)Z

    move-result v3

    if-nez v3, :cond_0

    invoke-static {v1, v2}, LX96Dark483;->sky(J)Z

    move-result v1

    if-eqz v1, :cond_9

    :cond_0
    const-string v1, "quick_save"

    invoke-static {v1}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v1

    const/4 v2, 0x3

    if-eq v1, v2, :cond_1

    goto/16 :goto_3

    :cond_1
    check-cast v0, Lprw;

    invoke-interface {v0}, Lprw;->c()I

    move-result v1

    invoke-interface {v0}, Lprw;->b()I

    move-result v2

    invoke-interface {v0}, Lprw;->a()I

    move-result v3

    const/16 v4, 0x20

    if-ne v3, v4, :cond_9

    const/16 v3, 0x3e8

    if-lt v1, v3, :cond_9

    const/16 v4, 0x1068

    if-gt v1, v4, :cond_9

    const-string v5, "x96_dark483_off.txt"

    invoke-static {v5}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v5

    if-nez v5, :cond_9

    invoke-static {}, LX96Dark483;->hook()Z

    move-result v5

    if-nez v5, :cond_2

    goto/16 :goto_3

    :cond_2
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
    if-ge v8, v2, :cond_6

    mul-int v14, v8, v0

    add-int v15, v14, v1

    invoke-virtual {v6}, Ljava/nio/ShortBuffer;->capacity()I

    move-result v5

    if-gt v15, v5, :cond_6

    invoke-virtual {v6, v14}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v6, v7}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    const/4 v5, 0x0

    :goto_1
    add-int/lit8 v14, v5, 0x3

    if-ge v14, v1, :cond_5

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

    if-lt v4, v3, :cond_4

    add-int/lit8 v12, v12, 0x1

    if-le v4, v11, :cond_3

    move v11, v4

    :cond_3
    const/16 v14, 0xfa0

    if-lt v4, v14, :cond_4

    add-int/lit8 v13, v13, 0x1

    const/16 v14, 0x3e80

    if-lt v4, v14, :cond_4

    add-int/lit8 v10, v10, 0x1

    :cond_4
    add-int/lit8 v5, v5, 0x4

    add-int/lit8 v9, v9, 0x1

    const/16 v4, 0x1068

    goto :goto_1

    :cond_5
    add-int/lit8 v8, v8, 0x10

    const/16 v4, 0x1068

    const/4 v5, 0x0

    goto :goto_0

    :cond_6
    if-lez v9, :cond_9

    const/16 v0, 0x1068

    if-le v11, v0, :cond_7

    goto :goto_2

    :cond_7
    const/16 v0, 0x44c

    if-le v11, v0, :cond_8

    move v10, v13

    goto :goto_2

    :cond_8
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

    :cond_9
    :goto_3
    return-void
.end method

.method private measure(Landroid/media/Image;J)[D
    .locals 33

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

    iget-object v2, v1, Landroid/util/Pair;->second:Ljava/lang/Object;

    check-cast v2, Ljava/lang/Integer;

    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I

    move-result v2

    iget-object v4, v0, LX96Dark483;->part:[D

    array-length v4, v4

    iget-object v1, v1, Landroid/util/Pair;->first:Ljava/lang/Object;

    check-cast v1, Ljava/lang/Long;

    invoke-virtual {v1}, Ljava/lang/Long;->doubleValue()D

    move-result-wide v5

    int-to-double v1, v2

    mul-double/2addr v5, v1

    iget-wide v7, v0, LX96Dark483;->et:J

    long-to-double v7, v7

    iget v9, v0, LX96Dark483;->iso:I

    int-to-double v9, v9

    mul-double/2addr v7, v9

    div-double/2addr v7, v5

    new-array v9, v4, [I

    new-array v10, v4, [I

    const/4 v12, 0x0

    const/4 v13, 0x0

    :goto_0
    const-wide/high16 v14, 0x4050000000000000L    # 64.0

    if-ge v12, v4, :cond_3

    move-object/from16 v16, v3

    iget-object v3, v0, LX96Dark483;->part:[D

    aget-wide v17, v3, v12

    const-wide v19, 0x408df80000000000L    # 959.0

    mul-double v17, v17, v19

    div-double v17, v17, v7

    add-double v14, v17, v14

    move v3, v12

    const/16 p2, 0x0

    const-wide v11, 0x408fb80000000000L    # 1015.0

    invoke-static {v14, v15, v11, v12}, Ljava/lang/Math;->min(DD)D

    move-result-wide v11

    double-to-int v11, v11

    aput v11, v10, v3

    if-lez v3, :cond_2

    mul-double v11, v7, v7

    iget-object v14, v0, LX96Dark483;->part:[D

    aget-wide v17, v14, v3

    add-int/lit8 v15, v3, -0x1

    aget-wide v14, v14, v15

    mul-double v17, v17, v14

    cmpl-double v11, v11, v17

    if-lez v11, :cond_2

    move v13, v3

    :cond_2
    add-int/lit8 v12, v3, 0x1

    move-object/from16 v3, v16

    goto :goto_0

    :cond_3
    move-object/from16 v16, v3

    const/16 p2, 0x0

    invoke-virtual/range {p1 .. p1}, Landroid/media/Image;->getPlanes()[Landroid/media/Image$Plane;

    move-result-object v0

    aget-object v0, v0, p2

    invoke-virtual {v0}, Landroid/media/Image$Plane;->getRowStride()I

    move-result v3

    const/4 v11, 0x2

    div-int/2addr v3, v11

    const/16 v12, 0x1fe0

    move/from16 p0, v11

    invoke-virtual/range {p1 .. p1}, Landroid/media/Image;->getWidth()I

    move-result v11

    invoke-static {v12, v11}, Ljava/lang/Math;->min(II)I

    move-result v11

    const/16 v12, 0x17f0

    move-wide/from16 v17, v14

    invoke-virtual/range {p1 .. p1}, Landroid/media/Image;->getHeight()I

    move-result v14

    invoke-static {v12, v14}, Ljava/lang/Math;->min(II)I

    move-result v12

    const-wide/high16 v14, 0x407e000000000000L    # 480.0

    div-double/2addr v14, v7

    add-double v14, v14, v17

    double-to-int v14, v14

    mul-int/lit8 v14, v14, 0x2

    invoke-virtual {v0}, Landroid/media/Image$Plane;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v0

    invoke-virtual {v0}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v0

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v15

    invoke-virtual {v0, v15}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v0

    invoke-virtual {v0}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v0

    new-array v15, v11, [S

    move-wide/from16 v19, v1

    new-array v1, v11, [S

    const-wide/16 v21, 0x0

    const/16 v2, 0x10

    move/from16 p1, v2

    move/from16 p3, v3

    move-wide/from16 v23, v7

    move-wide/from16 v2, v21

    move/from16 v7, p2

    move-wide/from16 v21, v5

    move-wide v5, v2

    :goto_1
    add-int/lit8 v8, p1, 0x8

    const/16 v25, 0x1

    if-ge v8, v12, :cond_6

    add-int/lit8 v8, p1, 0x2

    mul-int v8, v8, p3

    move-object/from16 v26, v9

    add-int v9, v8, v11

    move-object/from16 v27, v10

    invoke-virtual {v0}, Ljava/nio/ShortBuffer;->capacity()I

    move-result v10

    if-gt v9, v10, :cond_7

    mul-int v9, p1, p3

    invoke-virtual {v0, v9}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v0, v15}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    invoke-virtual {v0, v8}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v0, v1}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    move/from16 v8, p2

    :goto_2
    add-int/lit8 v9, v8, 0x8

    if-gt v9, v11, :cond_5

    aget-short v10, v15, v8

    add-int/lit8 v28, v8, 0x1

    move-object/from16 v29, v0

    aget-short v0, v15, v28

    invoke-static {v10, v0}, Ljava/lang/Math;->min(II)I

    move-result v0

    add-int/lit8 v10, v8, 0x2

    move-object/from16 v28, v1

    aget-short v1, v15, v10

    add-int/lit8 v30, v8, 0x3

    move-wide/from16 v31, v2

    aget-short v2, v15, v30

    invoke-static {v1, v2}, Ljava/lang/Math;->min(II)I

    move-result v1

    aget-short v2, v28, v10

    aget-short v3, v28, v30

    invoke-static {v2, v3}, Ljava/lang/Math;->min(II)I

    move-result v2

    invoke-static {v1, v2}, Ljava/lang/Math;->max(II)I

    move-result v1

    invoke-static {v0, v1}, Ljava/lang/Math;->max(II)I

    move-result v0

    aget-short v1, v15, v10

    aget-short v2, v15, v30

    add-int/2addr v1, v2

    invoke-static {v1, v14}, Ljava/lang/Math;->min(II)I

    move-result v1

    add-int/lit8 v2, v8, 0x6

    aget-short v2, v15, v2

    add-int/lit8 v8, v8, 0x7

    aget-short v3, v15, v8

    add-int/2addr v2, v3

    invoke-static {v2, v14}, Ljava/lang/Math;->min(II)I

    move-result v2

    sub-int v2, v1, v2

    move/from16 v3, p2

    :goto_3
    if-ge v3, v4, :cond_4

    aget v8, v27, v3

    if-lt v0, v8, :cond_4

    aget v8, v26, v3

    add-int/lit8 v8, v8, 0x1

    aput v8, v26, v3

    add-int/lit8 v3, v3, 0x1

    goto :goto_3

    :cond_4
    int-to-long v0, v1

    add-long v0, v31, v0

    mul-int/2addr v2, v2

    int-to-long v2, v2

    add-long/2addr v5, v2

    add-int/lit8 v7, v7, 0x1

    move-wide v2, v0

    move v8, v9

    move-object/from16 v1, v28

    move-object/from16 v0, v29

    goto :goto_2

    :cond_5
    move-object/from16 v29, v0

    move-object/from16 v28, v1

    move-wide/from16 v31, v2

    add-int/lit8 v0, p1, 0x20

    move/from16 p1, v0

    move-object/from16 v9, v26

    move-object/from16 v10, v27

    move-object/from16 v0, v29

    goto/16 :goto_1

    :cond_6
    move-object/from16 v26, v9

    :cond_7
    if-nez v7, :cond_8

    return-object v16

    :cond_8
    const-wide/high16 v0, 0x3fe0000000000000L    # 0.5

    long-to-double v2, v2

    mul-double/2addr v2, v0

    int-to-double v0, v7

    div-double/2addr v2, v0

    sub-double v2, v2, v17

    const-wide/high16 v7, 0x4089000000000000L    # 800.0

    div-double v7, v19, v7

    const-wide/16 v9, 0x0

    invoke-static {v2, v3, v9, v10}, Ljava/lang/Math;->max(DD)D

    move-result-wide v9

    mul-double/2addr v7, v9

    const-wide v9, 0x3fd3333333333333L    # 0.3

    add-double/2addr v7, v9

    const-wide v9, 0x3eb4f8b588e368f1L    # 1.25E-6

    mul-double v9, v9, v19

    mul-double v9, v9, v19

    add-double/2addr v7, v9

    const-wide/high16 v9, 0x4010000000000000L    # 4.0

    mul-double/2addr v7, v9

    mul-double v7, v7, v23

    mul-double v7, v7, v23

    add-int/lit8 v9, v4, 0x6

    new-array v9, v9, [D

    int-to-double v10, v13

    aput-wide v10, v9, p2

    aput-wide v21, v9, v25

    aput-wide v2, v9, p0

    long-to-double v2, v5

    mul-double v2, v2, v23

    mul-double v2, v2, v23

    div-double/2addr v2, v0

    sub-double/2addr v2, v7

    const/4 v5, 0x3

    aput-wide v2, v9, v5

    const/4 v2, 0x4

    aput-wide v23, v9, v2

    const/4 v2, 0x5

    aput-wide v7, v9, v2

    move/from16 v11, p2

    :goto_4
    if-ge v11, v4, :cond_9

    add-int/lit8 v2, v11, 0x6

    aget v3, v26, v11

    int-to-double v5, v3

    div-double/2addr v5, v0

    aput-wide v5, v9, v2

    add-int/lit8 v11, v11, 0x1

    goto :goto_4

    :cond_9
    return-object v9
.end method

.method private mine(Lpng;)Z
    .locals 2

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v1, "X96GEN150"

    invoke-virtual {v0, v1}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :cond_0

    iget-object p0, p0, LX96Dark483;->gen:Ljava/lang/Object;

    if-ne p0, v0, :cond_0

    invoke-static {p1}, LX96Dark483;->gcams(Lpng;)Z

    move-result p0

    if-nez p0, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
.end method

.method static mix(Ljava/util/List;)V
    .locals 0

    invoke-static {p0}, LX96Dark483;->mixed(Ljava/util/List;)V

    invoke-static {p0}, LX96Tap500;->frames(Ljava/util/List;)V

    return-void
.end method

.method private static mixed(Ljava/util/List;)V
    .locals 7

    const/4 v0, 0x1

    invoke-static {v0}, LX96Dark483;->told(Z)V

    sget-object v1, LX96Dark483;->cur:LX96Dark483;

    if-nez v1, :cond_0

    goto :goto_4

    :cond_0
    iget-object v2, v1, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    const/4 v3, 0x0

    if-nez v2, :cond_1

    iget-boolean p0, v1, LX96Dark483;->forced:Z

    if-eqz p0, :cond_5

    iput-boolean v3, v1, LX96Dark483;->forced:Z

    const/16 p0, 0x486

    const-wide/16 v1, 0x18

    invoke-static {p0, v1, v2, v0}, LX96Cfa187;->d(IJI)I

    return-void

    :cond_1
    invoke-interface {p0}, Ljava/util/List;->size()I

    move-result v2

    move v4, v3

    :goto_0
    if-ge v4, v2, :cond_2

    invoke-interface {p0, v4}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v5

    add-int/lit8 v6, v2, -0x1

    invoke-interface {p0, v6}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v6

    if-eq v5, v6, :cond_2

    add-int/lit8 v4, v4, 0x1

    goto :goto_0

    :cond_2
    invoke-static {}, Lacquire;->he()Z

    move-result v5

    if-eqz v5, :cond_3

    move v5, v4

    goto :goto_1

    :cond_3
    move v5, v3

    :goto_1
    iput v5, v1, LX96Dark483;->lead:I

    iget-boolean v5, v1, LX96Dark483;->own:Z

    if-lez v4, :cond_4

    goto :goto_2

    :cond_4
    move v0, v3

    :goto_2
    or-int/2addr v0, v5

    iput-boolean v0, v1, LX96Dark483;->own:Z

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    const-string v5, "X96GEN150"

    invoke-virtual {v0, v5}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    iput-object v0, v1, LX96Dark483;->gen:Ljava/lang/Object;

    :goto_3
    iget v0, v1, LX96Dark483;->each:I

    iget-object v5, v1, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    array-length v6, v5

    mul-int/2addr v6, v0

    if-ge v3, v6, :cond_5

    add-int v6, v4, v3

    if-ge v6, v2, :cond_5

    div-int v0, v3, v0

    aget-object v0, v5, v0

    invoke-interface {p0, v6, v0}, Ljava/util/List;->set(ILjava/lang/Object;)Ljava/lang/Object;

    add-int/lit8 v3, v3, 0x1

    goto :goto_3

    :cond_5
    :goto_4
    return-void
.end method

.method static noise(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 11

    sget-object v0, LX96Dark483;->cur:LX96Dark483;

    sget v1, Lmod/deeznutz/NoiseMODELer;->ISO_RESULT:I

    if-eqz v0, :cond_4

    iget-object v2, v0, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    if-eqz v2, :cond_4

    instance-of v2, p0, [Landroid/util/Pair;

    if-eqz v2, :cond_4

    if-lez v1, :cond_4

    mul-int/lit8 v2, v1, 0x4

    iget v3, v0, LX96Dark483;->iso:I

    mul-int/lit8 v3, v3, 0x3

    if-gt v2, v3, :cond_4

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v2

    iget-wide v4, v0, LX96Dark483;->until:J

    cmp-long v2, v2, v4

    if-lez v2, :cond_0

    goto :goto_3

    :cond_0
    check-cast p0, [Landroid/util/Pair;

    array-length v2, p0

    new-array v2, v2, [Landroid/util/Pair;

    int-to-double v3, v1

    iget v1, v0, LX96Dark483;->iso:I

    int-to-double v5, v1

    div-double/2addr v3, v5

    invoke-static {v3, v4}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v3

    const/4 v1, 0x0

    :goto_0
    array-length v5, p0

    if-ge v1, v5, :cond_3

    aget-object v5, p0, v1

    if-nez v5, :cond_1

    const/4 v5, 0x0

    goto :goto_2

    :cond_1
    new-instance v5, Landroid/util/Pair;

    iget-wide v6, v0, LX96Dark483;->noisy:D

    const-wide/high16 v8, 0x3ff0000000000000L    # 1.0

    cmpl-double v6, v6, v8

    if-nez v6, :cond_2

    aget-object v6, p0, v1

    iget-object v6, v6, Landroid/util/Pair;->first:Ljava/lang/Object;

    goto :goto_1

    :cond_2
    aget-object v6, p0, v1

    iget-object v6, v6, Landroid/util/Pair;->first:Ljava/lang/Object;

    check-cast v6, Ljava/lang/Double;

    invoke-virtual {v6}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v6

    iget-wide v8, v0, LX96Dark483;->noisy:D

    mul-double/2addr v6, v8

    invoke-static {v6, v7}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v6

    :goto_1
    aget-object v7, p0, v1

    iget-object v7, v7, Landroid/util/Pair;->second:Ljava/lang/Object;

    check-cast v7, Ljava/lang/Double;

    invoke-virtual {v7}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v7

    mul-double/2addr v7, v3

    iget-wide v9, v0, LX96Dark483;->noisy:D

    mul-double/2addr v7, v9

    invoke-static {v7, v8}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v7

    invoke-direct {v5, v6, v7}, Landroid/util/Pair;-><init>(Ljava/lang/Object;Ljava/lang/Object;)V

    :goto_2
    aput-object v5, v2, v1

    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_3
    return-object v2

    :cond_4
    :goto_3
    return-object p0
.end method

.method private static now()J
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    return-wide v0
.end method

.method static offer(Ljava/util/Queue;Lpng;Landroid/media/Image;)V
    .locals 2

    sget-object v0, LX96Dark483;->cur:LX96Dark483;

    if-eqz v0, :cond_6

    iget-boolean v1, v0, LX96Dark483;->forced:Z

    if-eqz v1, :cond_6

    iget-boolean v1, v0, LX96Dark483;->open:Z

    if-eqz v1, :cond_6

    invoke-direct {v0, p1}, LX96Dark483;->mine(Lpng;)Z

    move-result v1

    if-nez v1, :cond_0

    goto :goto_1

    :cond_0
    iget v1, v0, LX96Dark483;->lead:I

    if-lez v1, :cond_1

    const/4 p2, -0x1

    iput p2, v0, LX96Dark483;->lead:I

    invoke-interface {p0, p1}, Ljava/util/Queue;->offer(Ljava/lang/Object;)Z

    return-void

    :cond_1
    iget-object v1, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v1, p1}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    iget-object v1, v0, LX96Dark483;->pics:Ljava/util/ArrayList;

    invoke-virtual {v1, p2}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    iput-object p0, v0, LX96Dark483;->line:Ljava/util/Queue;

    iget-object p0, v0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-direct {v0, p2, p1}, LX96Dark483;->read(Landroid/media/Image;Lpng;)[D

    move-result-object p1

    invoke-virtual {p0, p1}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    iget-object p0, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {p0}, Ljava/util/ArrayList;->size()I

    move-result p0

    const/4 p1, 0x1

    if-ne p0, p1, :cond_2

    invoke-direct {v0}, LX96Dark483;->clock()V

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object p0

    const-string p1, "X96RT272"

    invoke-virtual {p0, p1, p1}, Ljava/util/Properties;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_2
    iget-object p0, v0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {p0}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object p0

    const/4 p1, 0x0

    :cond_3
    :goto_0
    invoke-interface {p0}, Ljava/util/Iterator;->hasNext()Z

    move-result p2

    if-eqz p2, :cond_4

    invoke-interface {p0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object p2

    check-cast p2, Lpng;

    invoke-static {p2}, LX96Dark483;->gcams(Lpng;)Z

    move-result p2

    if-nez p2, :cond_3

    add-int/lit8 p1, p1, 0x1

    goto :goto_0

    :cond_4
    invoke-direct {v0}, LX96Dark483;->look()I

    move-result p0

    if-lt p1, p0, :cond_5

    const/4 p0, 0x0

    invoke-direct {v0, p0}, LX96Dark483;->release(Ljava/lang/String;)V

    :cond_5
    return-void

    :cond_6
    :goto_1
    invoke-interface {p0, p1}, Ljava/util/Queue;->offer(Ljava/lang/Object;)Z

    return-void
.end method

.method static ours(JI)Z
    .locals 3

    sget-object v0, LX96Dark483;->cur:LX96Dark483;

    const/4 v1, 0x0

    if-eqz v0, :cond_1

    iget-boolean v2, v0, LX96Dark483;->forced:Z

    if-nez v2, :cond_0

    goto :goto_0

    :cond_0
    :try_start_0
    invoke-direct {v0, p0, p1, p2}, LX96Dark483;->fits(JI)Z

    move-result p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return p0

    :catchall_0
    move-exception p0

    new-array p1, v1, [[J

    iput-object p1, v0, LX96Dark483;->kind:[[J

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    iput-object p0, v0, LX96Dark483;->why:Ljava/lang/String;

    :cond_1
    :goto_0
    return v1
.end method

.method static plan(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/Object;Ljava/lang/Object;)V
    .locals 16

    move-object/from16 v0, p0

    const-string v1, "X96_483 no dark frames: "

    sget-object v2, LX96Dark483;->cur:LX96Dark483;

    if-eqz v2, :cond_6

    iget-boolean v3, v2, LX96Dark483;->forced:Z

    if-eqz v3, :cond_6

    iget-object v3, v2, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    if-eqz v3, :cond_0

    goto/16 :goto_4

    :cond_0
    :try_start_0
    move-object/from16 v3, p1

    check-cast v3, Ljava/lang/Long;

    invoke-virtual {v3}, Ljava/lang/Long;->longValue()J

    move-result-wide v3

    move-object/from16 v5, p2

    check-cast v5, Ljava/lang/Integer;

    invoke-virtual {v5}, Ljava/lang/Integer;->intValue()I

    move-result v5

    invoke-direct {v2, v3, v4, v5}, LX96Dark483;->fits(JI)Z

    move-result v3

    if-nez v3, :cond_1

    iget-object v0, v2, LX96Dark483;->why:Ljava/lang/String;

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void

    :cond_1
    iget-object v3, v2, LX96Dark483;->kind:[[J

    array-length v3, v3

    new-array v4, v3, [Landroid/hardware/camera2/CaptureRequest;

    new-instance v5, Ljava/lang/StringBuilder;

    invoke-direct {v5}, Ljava/lang/StringBuilder;-><init>()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const/4 v6, 0x0

    move v7, v6

    :goto_0
    const-string v8, " ns ISO "

    if-ge v7, v3, :cond_2

    :try_start_1
    iget-object v9, v2, LX96Dark483;->kind:[[J

    aget-object v9, v9, v7

    sget-object v10, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    aget-wide v11, v9, v6

    invoke-static {v11, v12}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v11

    invoke-virtual {v0, v10, v11}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v10, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    const/4 v11, 0x1

    aget-wide v12, v9, v11

    long-to-int v12, v12

    invoke-static {v12}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v12

    invoke-virtual {v0, v10, v12}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    invoke-virtual {v0}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v10

    aput-object v10, v4, v7

    sget-object v10, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v12, "  1/%.1f: "

    iget-object v13, v2, LX96Dark483;->part:[D

    sub-int v14, v3, v7

    aget-wide v13, v13, v14

    invoke-static {v13, v14}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v13

    filled-new-array {v13}, [Ljava/lang/Object;

    move-result-object v13

    invoke-static {v10, v12, v13}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v10

    invoke-virtual {v5, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    aget-wide v12, v9, v6

    invoke-virtual {v5, v12, v13}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    aget-wide v8, v9, v11

    invoke-virtual {v5, v8, v9}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    add-int/lit8 v7, v7, 0x1

    goto :goto_0

    :cond_2
    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    move-object/from16 v6, p1

    check-cast v6, Ljava/lang/Long;

    invoke-virtual {v0, v3, v6}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    move-object/from16 v6, p2

    check-cast v6, Ljava/lang/Integer;

    invoke-virtual {v0, v3, v6}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v6

    const-wide/16 v9, 0x4e20

    add-long/2addr v6, v9

    iput-wide v6, v2, LX96Dark483;->until:J

    iput-object v4, v2, LX96Dark483;->dark:[Landroid/hardware/camera2/CaptureRequest;

    sget v0, LX96Dark483;->blown:I

    iget-boolean v3, v2, LX96Dark483;->day:Z

    if-eqz v3, :cond_3

    const-string v3, "one dark frame each,"

    goto :goto_1

    :cond_3
    const-string v3, "two dark frames each,"

    :goto_1
    invoke-static {v5}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v4

    iget-wide v5, v2, LX96Dark483;->et:J

    iget v7, v2, LX96Dark483;->iso:I

    iget-object v9, v2, LX96Dark483;->why:Ljava/lang/String;

    iget-boolean v10, v2, LX96Dark483;->own:Z
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    const-string v11, ""

    if-eqz v10, :cond_4

    :try_start_2
    const-string v10, "; it plans a dark frame itself"

    goto :goto_2

    :cond_4
    move-object v10, v11

    :goto_2
    iget-wide v12, v2, LX96Dark483;->noisy:D

    const-wide/high16 v14, 0x3ff0000000000000L    # 1.0

    cmpl-double v2, v12, v14

    if-nez v2, :cond_5

    goto :goto_3

    :cond_5
    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    const-string v11, "; X96_486 noise of the dark frames x "

    invoke-virtual {v2, v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v12, v13}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v11

    :goto_3
    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    const-string v12, "X96_483 blown in the viewfinder: "

    invoke-virtual {v2, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " of a million places; "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", regular "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v5, v6}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v7}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "; "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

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

    :cond_6
    :goto_4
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

.method private read(Landroid/media/Image;Lpng;)[D
    .locals 7

    const-string v0, "X96_483 frame not read: "

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v1

    :try_start_0
    invoke-virtual {p2}, Lpng;->d()J

    move-result-wide v3

    invoke-direct {p0, p1, v3, v4}, LX96Dark483;->measure(Landroid/media/Image;J)[D

    move-result-object p1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    iget-wide v3, p0, LX96Dark483;->spent:J

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v5

    sub-long/2addr v5, v1

    add-long/2addr v3, v5

    iput-wide v3, p0, LX96Dark483;->spent:J

    return-object p1

    :catchall_0
    move-exception p1

    :try_start_1
    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance p2, Ljava/lang/StringBuilder;

    invoke-direct {p2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    iget-wide p1, p0, LX96Dark483;->spent:J

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v3

    sub-long/2addr v3, v1

    add-long/2addr p1, v3

    iput-wide p1, p0, LX96Dark483;->spent:J

    const/4 p0, 0x0

    return-object p0

    :catchall_1
    move-exception p1

    iget-wide v3, p0, LX96Dark483;->spent:J

    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v5

    sub-long/2addr v5, v1

    add-long/2addr v3, v5

    iput-wide v3, p0, LX96Dark483;->spent:J

    throw p1
.end method

.method private release(Ljava/lang/String;)V
    .locals 11

    const/4 v0, 0x0

    iput-boolean v0, p0, LX96Dark483;->open:Z

    new-instance v1, Ljava/util/ArrayList;

    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    iget-object v2, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v2}, Ljava/util/ArrayList;->size()I

    move-result v2

    const/4 v3, 0x1

    sub-int/2addr v2, v3

    :goto_0
    if-ltz v2, :cond_2

    iget-object v4, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v4, v2}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Lpng;

    invoke-static {v4}, LX96Dark483;->gcams(Lpng;)Z

    move-result v4

    if-eqz v4, :cond_0

    iget-object v4, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v4, v2}, Ljava/util/ArrayList;->remove(I)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Lpng;

    invoke-virtual {v1, v0, v4}, Ljava/util/ArrayList;->add(ILjava/lang/Object;)V

    iget-object v4, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4, v2}, Ljava/util/ArrayList;->remove(I)Ljava/lang/Object;

    iget-object v4, p0, LX96Dark483;->pics:Ljava/util/ArrayList;

    invoke-virtual {v4, v2}, Ljava/util/ArrayList;->remove(I)Ljava/lang/Object;

    goto :goto_1

    :cond_0
    iget-object v4, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4, v2}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v4

    if-nez v4, :cond_1

    iget-object v4, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    iget-object v5, p0, LX96Dark483;->pics:Ljava/util/ArrayList;

    invoke-virtual {v5, v2}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v5

    check-cast v5, Landroid/media/Image;

    iget-object v6, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v6, v2}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v6

    check-cast v6, Lpng;

    invoke-direct {p0, v5, v6}, LX96Dark483;->read(Landroid/media/Image;Lpng;)[D

    move-result-object v5

    invoke-virtual {v4, v2, v5}, Ljava/util/ArrayList;->set(ILjava/lang/Object;)Ljava/lang/Object;

    :cond_1
    :goto_1
    add-int/lit8 v2, v2, -0x1

    goto :goto_0

    :cond_2
    iget-object v2, p0, LX96Dark483;->pics:Ljava/util/ArrayList;

    invoke-virtual {v2}, Ljava/util/ArrayList;->clear()V

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v4, "X96_483 "

    invoke-direct {v2, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    if-nez p1, :cond_3

    const-string p1, ""

    goto :goto_2

    :cond_3
    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ", "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    :goto_2
    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    iget-object p1, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {p1}, Ljava/util/ArrayList;->size()I

    move-result p1

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " frames (light, own light / expected, contrast):"

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :try_start_0
    invoke-direct {p0, v2}, LX96Dark483;->choose(Ljava/lang/StringBuilder;)I

    move-result p1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_3

    :catchall_0
    move-exception p1

    const/16 v4, 0x20

    invoke-virtual {v2, v4}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    const/4 p1, -0x1

    :goto_3
    if-gez p1, :cond_4

    const/4 v4, 0x0

    goto :goto_4

    :cond_4
    iget-object v4, p0, LX96Dark483;->info:Ljava/util/ArrayList;

    invoke-virtual {v4, p1}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, [D

    :goto_4
    if-eqz v4, :cond_5

    aget-wide v5, v4, v0

    const-wide/16 v7, 0x0

    cmpl-double v5, v5, v7

    if-lez v5, :cond_5

    move v5, v3

    goto :goto_5

    :cond_5
    move v5, v0

    :goto_5
    if-gez p1, :cond_6

    iget-object p1, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {p1}, Ljava/util/ArrayList;->size()I

    move-result p1

    sub-int/2addr p1, v3

    :cond_6
    new-instance v6, Ljava/util/ArrayList;

    iget-object v7, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-direct {v6, v7}, Ljava/util/ArrayList;-><init>(Ljava/util/Collection;)V

    iput-object v6, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v6

    if-ltz p1, :cond_8

    iget-object v7, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    invoke-virtual {v7, p1}, Ljava/util/ArrayList;->remove(I)Ljava/lang/Object;

    move-result-object v7

    check-cast v7, Lpng;

    iget-object v8, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    iget v9, p0, LX96Dark483;->lead:I

    if-gez v9, :cond_7

    move v9, v0

    goto :goto_6

    :cond_7
    invoke-virtual {v8}, Ljava/util/ArrayList;->size()I

    move-result v9

    invoke-static {v3, v9}, Ljava/lang/Math;->min(II)I

    move-result v9

    :goto_6
    invoke-virtual {v8, v9, v7}, Ljava/util/ArrayList;->add(ILjava/lang/Object;)V

    :cond_8
    iget-object v7, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    invoke-virtual {v7, v0, v1}, Ljava/util/ArrayList;->addAll(ILjava/util/Collection;)Z

    const/16 v1, 0x486

    const-wide/16 v7, 0x18

    invoke-static {v1, v7, v8, v0}, LX96Cfa187;->d(IJI)I

    iget-boolean v0, p0, LX96Dark483;->day:Z

    if-nez v0, :cond_a

    if-nez v5, :cond_9

    iget-boolean v0, p0, LX96Dark483;->own:Z

    if-eqz v0, :cond_a

    :cond_9
    const-string v0, "X96HL469"

    invoke-interface {v6, v0, v0}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    invoke-static {v3}, Lacquire;->pres469(I)V

    :cond_a
    if-eqz v5, :cond_b

    iget v0, p0, LX96Dark483;->room:F

    const/4 v1, 0x0

    cmpl-float v1, v0, v1

    if-lez v1, :cond_b

    aget-wide v7, v4, v3

    iget-wide v9, p0, LX96Dark483;->unit:D

    div-double/2addr v7, v9

    iget-boolean v1, p0, LX96Dark483;->day:Z

    invoke-static {v7, v8, v0, v1}, LX96Dark483;->ask(DFZ)V

    const-string v0, "X96H"

    invoke-interface {v6, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    instance-of v1, v0, Landroid/os/Handler;

    if-eqz v1, :cond_b

    check-cast v0, Landroid/os/Handler;

    const-wide/16 v5, 0x1b58

    invoke-virtual {v0, p0, v5, v6}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    :cond_b
    iget-object v0, p0, LX96Dark483;->out:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->iterator()Ljava/util/Iterator;

    move-result-object v0

    :goto_7
    invoke-interface {v0}, Ljava/util/Iterator;->hasNext()Z

    move-result v1

    if-eqz v1, :cond_c

    invoke-interface {v0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v1

    check-cast v1, Lpng;

    iget-object v5, p0, LX96Dark483;->line:Ljava/util/Queue;

    invoke-interface {v5, v1}, Ljava/util/Queue;->offer(Ljava/lang/Object;)Z

    goto :goto_7

    :cond_c
    iget-object v0, p0, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->clear()V

    const-string v0, "; reference: number "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    add-int/2addr p1, v3

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " of the burst, "

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    if-nez v4, :cond_d

    const-string p1, "not read"

    goto :goto_8

    :cond_d
    sget-object p1, Ljava/util/Locale;->US:Ljava/util/Locale;

    const/4 v0, 0x4

    aget-wide v0, v4, v0

    invoke-static {v0, v1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    filled-new-array {v0}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "1/%.1f of the light"

    invoke-static {p1, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    :goto_8
    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, "; looked at in "

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    iget-wide p0, p0, LX96Dark483;->spent:J

    invoke-virtual {v2, p0, p1}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " ms"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    return-void
.end method

.method static shot(Ljava/lang/Object;)V
    .locals 14

    const-string v0, "X96_483 no dark frames: "

    const-string v1, "X96_505 outdoors by day ("

    const/4 v2, -0x1

    sput v2, LX96Dark483;->few:I

    :try_start_0
    const-class v2, Lacquire;

    monitor-enter v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    :try_start_1
    sget-object v3, LX96Dark483;->cur:LX96Dark483;

    const/4 v4, 0x0

    sput-object v4, LX96Dark483;->cur:LX96Dark483;

    if-eqz v3, :cond_0

    iget-boolean v4, v3, LX96Dark483;->open:Z

    if-eqz v4, :cond_0

    iget-object v4, v3, LX96Dark483;->held:Ljava/util/ArrayList;

    invoke-virtual {v4}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v4

    if-nez v4, :cond_0

    const-string v4, "next photo"

    invoke-direct {v3, v4}, LX96Dark483;->release(Ljava/lang/String;)V

    :cond_0
    monitor-exit v2
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    instance-of v2, p0, Lcom/google/googlex/gcam/ShotParams;

    if-eqz v2, :cond_e

    invoke-static {}, Lacquire;->on()Z

    move-result v2

    if-eqz v2, :cond_e

    const-string v2, "quick_save"

    invoke-static {v2}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result v2

    const/4 v3, 0x3

    if-ne v2, v3, :cond_e

    const-string v2, "x96_dark483_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_1

    goto/16 :goto_4

    :cond_1
    sget v2, Lmod/what_now;->GetMode:I

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v3

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v4

    invoke-static {v4, v5}, LX96Dark483;->sky(J)Z

    move-result v6

    const/4 v7, 0x1

    if-eqz v2, :cond_2

    if-eq v2, v7, :cond_2

    const/4 v8, 0x7

    if-ne v2, v8, :cond_e

    :cond_2
    invoke-static {v4, v5}, LX96Dark483;->dim(J)Z

    move-result v2

    if-nez v2, :cond_3

    if-eqz v6, :cond_e

    :cond_3
    const-string v2, "X96MANUALNS"

    invoke-interface {v3, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-nez v2, :cond_e

    const-string v2, "x"

    const-string v8, "X96PH469"

    invoke-interface {v3, v8}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    invoke-virtual {v2, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_4

    goto/16 :goto_4

    :cond_4
    invoke-static {}, LX96Dark483;->now()J

    move-result-wide v2

    sget-wide v8, LX96Dark483;->at:J

    sub-long/2addr v2, v8

    sget v8, LX96Dark483;->blown:I

    const/16 v9, 0xbb8

    const-wide/16 v10, 0xbb8

    if-eqz v6, :cond_7

    invoke-static {v4, v5}, LX96Sky505;->tell(J)Ljava/lang/String;

    move-result-object v4

    cmp-long v5, v2, v10

    if-lez v5, :cond_5

    const-string v5, "sky not looked at"

    goto :goto_1

    :cond_5
    if-ge v8, v9, :cond_6

    const-string v5, ": photo as before"

    goto :goto_0

    :cond_6
    const-string v5, ""

    :goto_0
    new-instance v12, Ljava/lang/StringBuilder;

    invoke-direct {v12}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v12, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v13, " of a million places burnt in the viewfinder"

    invoke-virtual {v12, v13}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    :goto_1
    new-instance v12, Ljava/lang/StringBuilder;

    invoke-direct {v12, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v12, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, "), "

    invoke-virtual {v12, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, " (off: x96_sky505_off.txt)"

    invoke-virtual {v12, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_7
    if-eqz v6, :cond_8

    cmp-long v1, v2, v10

    if-gtz v1, :cond_e

    if-ge v8, v9, :cond_8

    goto :goto_4

    :cond_8
    cmp-long v1, v2, v10

    if-gtz v1, :cond_b

    const/16 v2, 0x1f4

    if-ge v8, v2, :cond_9

    goto :goto_2

    :cond_9
    invoke-static {}, LX96Dark483;->hook()Z

    move-result v0

    if-nez v0, :cond_a

    goto :goto_4

    :cond_a
    check-cast p0, Lcom/google/googlex/gcam/ShotParams;

    iget-wide v0, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    invoke-static {v0, v1, p0, v7}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_base_frame_override_index_set(JLcom/google/googlex/gcam/ShotParams;I)V

    new-instance v0, LX96Dark483;

    invoke-direct {v0, p0, v6}, LX96Dark483;-><init>(Ljava/lang/Object;Z)V

    sput-object v0, LX96Dark483;->cur:LX96Dark483;

    return-void

    :cond_b
    :goto_2
    if-gtz v1, :cond_c

    sput v8, LX96Dark483;->few:I

    :cond_c
    if-lez v1, :cond_d

    const-string p0, "viewfinder not looked at"

    goto :goto_3

    :cond_d
    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {p0, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " of a million places blown in the viewfinder"

    invoke-virtual {p0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    :goto_3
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
    monitor-exit v2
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

    :cond_e
    :goto_4
    return-void
.end method

.method private static sky(J)Z
    .locals 1

    invoke-static {p0, p1}, LX96Dark483;->dim(J)Z

    move-result v0

    if-nez v0, :cond_0

    invoke-static {p0, p1}, LX96Sky505;->outside(J)Z

    move-result p0

    if-eqz p0, :cond_0

    sget-boolean p0, LX96Tap500;->tapped:Z

    if-nez p0, :cond_0

    sget p0, LX96Tap500;->faces:I

    if-nez p0, :cond_0

    const-string p0, "x96_sky505_off.txt"

    invoke-static {p0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p0

    if-nez p0, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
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

.method private sun(JI)Z
    .locals 24

    move-object/from16 v0, p0

    move-wide/from16 v1, p1

    move/from16 v3, p3

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v4

    const-string v5, "X96PSZ"

    invoke-interface {v4, v5}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v5

    invoke-static {}, Lacquire;->he()Z

    move-result v6

    const/4 v7, 0x2

    const/4 v8, 0x0

    if-eqz v6, :cond_1

    instance-of v6, v5, Ljava/lang/Long;

    if-eqz v6, :cond_0

    check-cast v5, Ljava/lang/Long;

    invoke-virtual {v5}, Ljava/lang/Long;->intValue()I

    move-result v5

    goto :goto_0

    :cond_0
    move v5, v8

    goto :goto_0

    :cond_1
    invoke-static {}, LX96Mem489;->frames()I

    move-result v5

    add-int/2addr v5, v7

    :goto_0
    const-string v6, "X96P2"

    invoke-interface {v4, v6}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v6

    const/4 v9, 0x1

    if-eqz v6, :cond_2

    move v6, v9

    goto :goto_1

    :cond_2
    move v6, v8

    :goto_1
    iput-boolean v6, v0, LX96Dark483;->own:Z

    const/16 v6, 0x485

    const-wide/16 v10, 0x5

    invoke-static {v6, v10, v11, v8}, LX96Cfa187;->d(IJI)I

    move-result v6

    sub-int/2addr v6, v9

    const/4 v10, 0x3

    and-int/2addr v6, v10

    mul-int/lit8 v6, v6, 0x4

    add-int/lit8 v11, v6, 0x9

    invoke-static {v11}, LX96Dark483;->state(I)F

    move-result v11

    add-int/lit8 v6, v6, 0xa

    invoke-static {v6}, LX96Dark483;->state(I)F

    move-result v6

    long-to-double v12, v1

    int-to-double v14, v3

    mul-double/2addr v14, v12

    const-wide v16, 0x412e848000000000L    # 1000000.0

    div-double v14, v14, v16

    move/from16 v18, v8

    move/from16 v19, v9

    float-to-double v8, v11

    div-double/2addr v14, v8

    sget-object v8, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v11}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v9

    invoke-static {v6}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v11

    filled-new-array {v9, v11}, [Ljava/lang/Object;

    move-result-object v9

    const-string v11, "outdoors, GCam\'s plan: white %.2f ms, ground %.2f ms"

    invoke-static {v8, v11, v9}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v8

    iput-object v8, v0, LX96Dark483;->why:Ljava/lang/String;

    const-string v8, "X96P2BAD"

    invoke-interface {v4, v8}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    if-nez v4, :cond_7

    const/16 v4, 0x8

    if-lt v5, v4, :cond_7

    const-wide/32 v8, 0x2625a00

    cmp-long v4, v1, v8

    if-gtz v4, :cond_7

    const-wide v8, 0x4046800000000000L    # 45.0

    cmpl-double v4, v14, v8

    if-lez v4, :cond_7

    const-wide v8, 0x405b800000000000L    # 110.0

    cmpg-double v4, v14, v8

    if-gez v4, :cond_7

    const/4 v4, 0x0

    cmpl-float v4, v6, v4

    if-lez v4, :cond_7

    const-wide/high16 v20, 0x3ffc000000000000L    # 1.75

    div-double v8, v12, v20

    const-wide v22, 0x40ed4c0000000000L    # 60000.0

    cmpg-double v4, v8, v22

    if-gez v4, :cond_3

    goto :goto_5

    :cond_3
    mul-double v14, v14, v16

    iput-wide v14, v0, LX96Dark483;->unit:D

    iput v6, v0, LX96Dark483;->room:F

    const/16 v1, 0xc

    const-wide/high16 v14, 0x4008000000000000L    # 3.0

    if-lt v5, v1, :cond_4

    div-double v1, v12, v14

    cmpl-double v1, v1, v22

    if-ltz v1, :cond_4

    move/from16 v1, v19

    goto :goto_2

    :cond_4
    move/from16 v1, v18

    :goto_2
    const-wide/high16 v4, 0x3ff0000000000000L    # 1.0

    if-eqz v1, :cond_5

    new-array v2, v10, [D

    aput-wide v4, v2, v18

    aput-wide v20, v2, v19

    aput-wide v14, v2, v7

    goto :goto_3

    :cond_5
    new-array v2, v7, [D

    aput-wide v4, v2, v18

    aput-wide v20, v2, v19

    :goto_3
    iput-object v2, v0, LX96Dark483;->part:[D

    if-eqz v1, :cond_6

    new-array v1, v7, [[J

    div-double/2addr v12, v14

    double-to-long v4, v12

    int-to-long v2, v3

    new-array v6, v7, [J

    aput-wide v4, v6, v18

    aput-wide v2, v6, v19

    aput-object v6, v1, v18

    double-to-long v4, v8

    new-array v6, v7, [J

    aput-wide v4, v6, v18

    aput-wide v2, v6, v19

    aput-object v6, v1, v19

    move-object v2, v1

    move/from16 v1, v19

    goto :goto_4

    :cond_6
    move/from16 v1, v19

    new-array v2, v1, [[J

    double-to-long v4, v8

    int-to-long v8, v3

    new-array v3, v7, [J

    aput-wide v4, v3, v18

    aput-wide v8, v3, v1

    aput-object v3, v2, v18

    :goto_4
    iput-object v2, v0, LX96Dark483;->kind:[[J

    return v1

    :cond_7
    :goto_5
    iget-object v4, v0, LX96Dark483;->why:Ljava/lang/String;

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v6, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v4, "; "

    invoke-virtual {v6, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v4, " frames, "

    invoke-virtual {v6, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ns, ISO "

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, ": does not fit"

    invoke-virtual {v6, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    iput-object v1, v0, LX96Dark483;->why:Ljava/lang/String;

    return v18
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
    const/4 p0, 0x2

    :try_start_2
    invoke-static {p0}, LX96Dark483;->state(I)F

    move-result p0

    const/4 v1, 0x3

    invoke-static {v1}, LX96Dark483;->state(I)F

    move-result v1

    const-wide/16 v7, 0x0

    invoke-static {v6, v7, v8}, LX96Dark483;->put(ID)V

    const/16 v5, 0x1c

    invoke-static {v5, v7, v8}, LX96Dark483;->put(ID)V

    sput-wide v3, LX96Dark483;->asked:J

    if-nez v2, :cond_3

    const-string p0, "X96_484 GCam did not ask for the planned brightness"

    goto :goto_1

    :cond_3
    sget-object v2, Ljava/util/Locale;->US:Ljava/util/Locale;

    cmpg-float v3, v1, p0

    if-gez v3, :cond_4

    const-string v3, "X96_484 room as bright as planned: %.1f (GCam measured %.1f on the dark frame)"

    goto :goto_0

    :cond_4
    const-string v3, "X96_485 room as GCam measured it on the dark frame, not under %.1f: %.1f"

    :goto_0
    invoke-static {p0}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object p0

    invoke-static {v1}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v1

    filled-new-array {p0, v1}, [Ljava/lang/Object;

    move-result-object p0

    invoke-static {v2, v3, p0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    :goto_1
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

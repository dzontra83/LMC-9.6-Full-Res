.class public final LX96Pro471;
.super Ljava/lang/Object;
.source "X96Pro471.java"

# interfaces
.implements Lpro;


# static fields
.field private static final ASKED:[Landroid/hardware/camera2/CaptureRequest$Key;

.field private static final SAID:[Landroid/hardware/camera2/CaptureResult$Key;


# instance fields
.field private final c:Landroid/hardware/camera2/CaptureRequest;

.field private final m:Lpro;

.field private final n:J

.field private final o:Lpro;

.field private final q:Lprj;

.field private final r:Landroid/hardware/camera2/TotalCaptureResult;


# direct methods
.method static constructor <clinit>()V
    .locals 12

    const/16 v0, 0x9

    new-array v1, v0, [Landroid/hardware/camera2/CaptureResult$Key;

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_MODE:Landroid/hardware/camera2/CaptureResult$Key;

    const/4 v3, 0x0

    aput-object v2, v1, v3

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AE_MODE:Landroid/hardware/camera2/CaptureResult$Key;

    const/4 v4, 0x1

    aput-object v2, v1, v4

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AE_LOCK:Landroid/hardware/camera2/CaptureResult$Key;

    const/4 v5, 0x2

    aput-object v2, v1, v5

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AE_EXPOSURE_COMPENSATION:Landroid/hardware/camera2/CaptureResult$Key;

    const/4 v6, 0x3

    aput-object v2, v1, v6

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AE_PRECAPTURE_TRIGGER:Landroid/hardware/camera2/CaptureResult$Key;

    const/4 v7, 0x4

    aput-object v2, v1, v7

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AWB_MODE:Landroid/hardware/camera2/CaptureResult$Key;

    const/4 v8, 0x5

    aput-object v2, v1, v8

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AWB_LOCK:Landroid/hardware/camera2/CaptureResult$Key;

    const/4 v9, 0x6

    aput-object v2, v1, v9

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AF_MODE:Landroid/hardware/camera2/CaptureResult$Key;

    const/4 v10, 0x7

    aput-object v2, v1, v10

    sget-object v2, Landroid/hardware/camera2/CaptureResult;->CONTROL_AF_TRIGGER:Landroid/hardware/camera2/CaptureResult$Key;

    const/16 v11, 0x8

    aput-object v2, v1, v11

    sput-object v1, LX96Pro471;->SAID:[Landroid/hardware/camera2/CaptureResult$Key;

    new-array v0, v0, [Landroid/hardware/camera2/CaptureRequest$Key;

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v3

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v4

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_LOCK:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v5

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_EXPOSURE_COMPENSATION:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v6

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_PRECAPTURE_TRIGGER:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v7

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AWB_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v8

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AWB_LOCK:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v9

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v10

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_TRIGGER:Landroid/hardware/camera2/CaptureRequest$Key;

    aput-object v1, v0, v11

    sput-object v0, LX96Pro471;->ASKED:[Landroid/hardware/camera2/CaptureRequest$Key;

    return-void
.end method

.method constructor <init>(Lpro;Landroid/hardware/camera2/TotalCaptureResult;Landroid/hardware/camera2/CaptureRequest;Lprj;J)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Pro471;->o:Lpro;

    iput-object p2, p0, LX96Pro471;->r:Landroid/hardware/camera2/TotalCaptureResult;

    iput-object p3, p0, LX96Pro471;->c:Landroid/hardware/camera2/CaptureRequest;

    iput-object p4, p0, LX96Pro471;->q:Lprj;

    iput-wide p5, p0, LX96Pro471;->n:J

    new-instance p3, LX96Meta153;

    invoke-direct {p3, p1, p2}, LX96Meta153;-><init>(Lpro;Landroid/hardware/camera2/TotalCaptureResult;)V

    iput-object p3, p0, LX96Pro471;->m:Lpro;

    return-void
.end method


# virtual methods
.method public a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;
    .locals 3

    const/4 v0, 0x0

    :goto_0
    sget-object v1, LX96Pro471;->SAID:[Landroid/hardware/camera2/CaptureResult$Key;

    array-length v2, v1

    if-ge v0, v2, :cond_1

    aget-object v1, v1, v0

    invoke-virtual {v1, p1}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_0

    iget-object v1, p0, LX96Pro471;->c:Landroid/hardware/camera2/CaptureRequest;

    sget-object v2, LX96Pro471;->ASKED:[Landroid/hardware/camera2/CaptureRequest$Key;

    aget-object v0, v2, v0

    invoke-virtual {v1, v0}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :cond_1

    return-object v0

    :cond_0
    add-int/lit8 v0, v0, 0x1

    goto :goto_0

    :cond_1
    sget-object v0, Landroid/hardware/camera2/CaptureResult;->SENSOR_DYNAMIC_BLACK_LEVEL:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v0, p1}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_3

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->SENSOR_NOISE_PROFILE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v0, p1}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_2

    goto :goto_1

    :cond_2
    iget-object p0, p0, LX96Pro471;->m:Lpro;

    invoke-interface {p0, p1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    return-object p0

    :cond_3
    :goto_1
    iget-object v0, p0, LX96Pro471;->r:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-virtual {v0, p1}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :cond_4

    return-object v0

    :cond_4
    iget-object p0, p0, LX96Pro471;->o:Lpro;

    invoke-interface {p0, p1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    return-object p0
.end method

.method public b()Ljava/lang/String;
    .locals 0

    iget-object p0, p0, LX96Pro471;->o:Lpro;

    invoke-interface {p0}, Lpro;->b()Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method public d()I
    .locals 0

    iget-object p0, p0, LX96Pro471;->r:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-virtual {p0}, Landroid/hardware/camera2/TotalCaptureResult;->getSequenceId()I

    move-result p0

    return p0
.end method

.method public dy(Ljava/lang/Class;)Ljava/lang/Object;
    .locals 0

    iget-object p0, p0, LX96Pro471;->r:Landroid/hardware/camera2/TotalCaptureResult;

    return-object p0
.end method

.method public e()J
    .locals 2

    iget-wide v0, p0, LX96Pro471;->n:J

    return-wide v0
.end method

.method public f()Lprj;
    .locals 0

    iget-object p0, p0, LX96Pro471;->q:Lprj;

    return-object p0
.end method

.method public g()Ljava/util/List;
    .locals 0

    iget-object p0, p0, LX96Pro471;->o:Lpro;

    invoke-interface {p0}, Lpro;->g()Ljava/util/List;

    move-result-object p0

    return-object p0
.end method

.method public h()Ljava/util/Map;
    .locals 0

    iget-object p0, p0, LX96Pro471;->o:Lpro;

    invoke-interface {p0}, Lpro;->h()Ljava/util/Map;

    move-result-object p0

    return-object p0
.end method

.method public i()Ljava/util/Map;
    .locals 0

    iget-object p0, p0, LX96Pro471;->m:Lpro;

    invoke-interface {p0}, Lpro;->i()Ljava/util/Map;

    move-result-object p0

    return-object p0
.end method

.method public j()Lpic;
    .locals 1

    new-instance v0, Lpic;

    iget-object p0, p0, LX96Pro471;->r:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-direct {v0, p0}, Lpic;-><init>(Ljava/lang/Object;)V

    return-object v0
.end method

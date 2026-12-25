.class public final LX96Pro471;
.super Ljava/lang/Object;
.source "X96Pro471.java"

# interfaces
.implements Lpro;


# instance fields
.field private final m:Lpro;

.field private final n:J

.field private final o:Lpro;

.field private final q:Lprj;

.field private final r:Landroid/hardware/camera2/TotalCaptureResult;


# direct methods
.method constructor <init>(Lpro;Landroid/hardware/camera2/TotalCaptureResult;Lprj;J)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Pro471;->o:Lpro;

    iput-object p2, p0, LX96Pro471;->r:Landroid/hardware/camera2/TotalCaptureResult;

    iput-object p3, p0, LX96Pro471;->q:Lprj;

    iput-wide p4, p0, LX96Pro471;->n:J

    new-instance p3, LX96Meta153;

    invoke-direct {p3, p1, p2}, LX96Meta153;-><init>(Lpro;Landroid/hardware/camera2/TotalCaptureResult;)V

    iput-object p3, p0, LX96Pro471;->m:Lpro;

    return-void
.end method


# virtual methods
.method public a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;
    .locals 1

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->SENSOR_DYNAMIC_BLACK_LEVEL:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v0, p1}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_1

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->SENSOR_NOISE_PROFILE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v0, p1}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    goto :goto_0

    :cond_0
    iget-object p0, p0, LX96Pro471;->m:Lpro;

    invoke-interface {p0, p1}, Lpro;->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    return-object p0

    :cond_1
    :goto_0
    iget-object v0, p0, LX96Pro471;->r:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-virtual {v0, p1}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :cond_2

    return-object v0

    :cond_2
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

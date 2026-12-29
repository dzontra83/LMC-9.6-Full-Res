.class final LX96Hold$Still;
.super Ljava/lang/Object;
.source "X96Hold.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Hold;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x1a
    name = "Still"
.end annotation


# instance fields
.field final a:Lpll;

.field all:Ljava/util/List;

.field final c:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

.field dist:Lphx;

.field final h:Landroid/os/Handler;

.field p:Lpng;

.field final q:Landroid/hardware/camera2/CaptureRequest;

.field r:Landroid/hardware/camera2/TotalCaptureResult;

.field raw:Lpmo;

.field set:Ljava/util/Set;

.field to:Lpuq;

.field v:Ljava/lang/Object;

.field view:Ljava/util/ArrayList;


# direct methods
.method constructor <init>(Lpll;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)V
    .locals 1

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    iput-object v0, p0, LX96Hold$Still;->view:Ljava/util/ArrayList;

    iput-object p1, p0, LX96Hold$Still;->a:Lpll;

    iput-object p2, p0, LX96Hold$Still;->q:Landroid/hardware/camera2/CaptureRequest;

    iput-object p3, p0, LX96Hold$Still;->c:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    iput-object p4, p0, LX96Hold$Still;->h:Landroid/os/Handler;

    return-void
.end method


# virtual methods
.method find()Ljava/lang/String;
    .locals 4
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    iget-object v0, p0, LX96Hold$Still;->a:Lpll;

    iget-object v0, v0, Lpll;->a:Lrzd;

    check-cast v0, Ljava/util/Map;

    iget-object v1, p0, LX96Hold$Still;->q:Landroid/hardware/camera2/CaptureRequest;

    invoke-virtual {v1}, Landroid/hardware/camera2/CaptureRequest;->getTag()Ljava/lang/Object;

    move-result-object v1

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lpuq;

    iput-object v0, p0, LX96Hold$Still;->to:Lpuq;

    instance-of v1, v0, Lphg;

    if-eqz v1, :cond_0

    const-class v0, Lphg;

    const-string v1, "b"

    invoke-static {v0, v1}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v0

    iget-object v1, p0, LX96Hold$Still;->to:Lpuq;

    invoke-virtual {v0, v1}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lpuq;

    :cond_0
    instance-of v1, v0, Lpgj;

    if-nez v1, :cond_1

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "listener "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    return-object p0

    :cond_1
    const-class v1, Lpgj;

    const-string v2, "a"

    invoke-static {v1, v2}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v1

    invoke-virtual {v1, v0}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Ljava/util/List;

    iput-object v0, p0, LX96Hold$Still;->all:Ljava/util/List;

    const/4 v0, 0x0

    move v1, v0

    :goto_0
    iget-object v2, p0, LX96Hold$Still;->all:Ljava/util/List;

    invoke-interface {v2}, Ljava/util/List;->size()I

    move-result v2

    if-ge v1, v2, :cond_4

    iget-object v2, p0, LX96Hold$Still;->all:Ljava/util/List;

    invoke-interface {v2, v1}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v2

    instance-of v2, v2, Lphx;

    if-eqz v2, :cond_3

    iget-object v2, p0, LX96Hold$Still;->dist:Lphx;

    if-eqz v2, :cond_2

    const-string p0, "two distributors"

    return-object p0

    :cond_2
    iget-object v2, p0, LX96Hold$Still;->all:Ljava/util/List;

    invoke-interface {v2, v1}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Lphx;

    iput-object v2, p0, LX96Hold$Still;->dist:Lphx;

    const-class v2, Lphx;

    const-string v3, "d"

    invoke-static {v2, v3}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v2

    iget-object v3, p0, LX96Hold$Still;->dist:Lphx;

    invoke-virtual {v2, v3}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Ljava/util/Set;

    iput-object v2, p0, LX96Hold$Still;->set:Ljava/util/Set;

    :cond_3
    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_4
    iget-object v1, p0, LX96Hold$Still;->set:Ljava/util/Set;

    if-eqz v1, :cond_c

    invoke-interface {v1}, Ljava/util/Set;->size()I

    move-result v1

    const/4 v2, 0x1

    if-eq v1, v2, :cond_5

    goto :goto_3

    :cond_5
    iget-object v1, p0, LX96Hold$Still;->set:Ljava/util/Set;

    invoke-interface {v1}, Ljava/util/Set;->iterator()Ljava/util/Iterator;

    move-result-object v1

    invoke-interface {v1}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v1

    check-cast v1, Lpir;

    iget-object v1, v1, Lpir;->b:Ljava/util/Set;

    invoke-interface {v1}, Ljava/util/Set;->toArray()[Ljava/lang/Object;

    move-result-object v1

    :goto_1
    array-length v2, v1

    if-ge v0, v2, :cond_a

    aget-object v2, v1, v0

    instance-of v3, v2, Lpmh;

    if-eqz v3, :cond_9

    check-cast v2, Lpmo;

    invoke-interface {v2}, Lpmo;->d()Lphh;

    move-result-object v2

    invoke-interface {v2}, Lphh;->a()I

    move-result v2

    const/16 v3, 0x22

    if-ne v2, v3, :cond_6

    iget-object v2, p0, LX96Hold$Still;->view:Ljava/util/ArrayList;

    aget-object v3, v1, v0

    invoke-virtual {v2, v3}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    goto :goto_2

    :cond_6
    iget-object v3, p0, LX96Hold$Still;->raw:Lpmo;

    if-nez v3, :cond_8

    const/16 v3, 0x20

    if-eq v2, v3, :cond_7

    const/16 v3, 0x25

    if-eq v2, v3, :cond_7

    const/16 v3, 0x26

    if-ne v2, v3, :cond_8

    :cond_7
    aget-object v2, v1, v0

    check-cast v2, Lpmo;

    iput-object v2, p0, LX96Hold$Still;->raw:Lpmo;

    goto :goto_2

    :cond_8
    new-instance p0, Ljava/lang/StringBuilder;

    const-string v0, "picture format "

    invoke-direct {p0, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    return-object p0

    :cond_9
    :goto_2
    add-int/lit8 v0, v0, 0x1

    goto :goto_1

    :cond_a
    iget-object p0, p0, LX96Hold$Still;->raw:Lpmo;

    if-eqz p0, :cond_b

    const/4 p0, 0x0

    return-object p0

    :cond_b
    const-string p0, "no RAW picture"

    return-object p0

    :cond_c
    :goto_3
    iget-object p0, p0, LX96Hold$Still;->set:Ljava/util/Set;

    if-nez p0, :cond_d

    const-string p0, "no frame"

    return-object p0

    :cond_d
    invoke-interface {p0}, Ljava/util/Set;->size()I

    move-result p0

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " frames"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method public run()V
    .locals 13

    iget-object v0, p0, LX96Hold$Still;->set:Ljava/util/Set;

    invoke-interface {v0}, Ljava/util/Set;->iterator()Ljava/util/Iterator;

    move-result-object v0

    invoke-interface {v0}, Ljava/util/Iterator;->next()Ljava/lang/Object;

    move-result-object v0

    move-object v1, v0

    check-cast v1, Lpir;

    const/4 v2, 0x0

    :try_start_0
    invoke-static {}, LX96Hold;->now()J

    move-result-wide v3

    sput-wide v3, LX96Hold;->at:J

    iget-object v0, p0, LX96Hold$Still;->p:Lpng;

    invoke-virtual {v0}, Lpng;->d()J

    move-result-wide v3

    sput-wide v3, LX96Hold;->given:J

    iget-object v0, p0, LX96Hold$Still;->r:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-virtual {v0}, Landroid/hardware/camera2/TotalCaptureResult;->getFrameNumber()J

    move-result-wide v6

    new-instance v0, Lpnb;

    iget-object v3, p0, LX96Hold$Still;->q:Landroid/hardware/camera2/CaptureRequest;

    invoke-direct {v0, v3}, Lpnb;-><init>(Landroid/hardware/camera2/CaptureRequest;)V

    iget-object v3, p0, LX96Hold$Still;->v:Ljava/lang/Object;

    instance-of v3, v3, Landroid/hardware/camera2/TotalCaptureResult;

    if-eqz v3, :cond_0

    new-instance v3, Lpnq;

    iget-object v4, p0, LX96Hold$Still;->v:Ljava/lang/Object;

    check-cast v4, Landroid/hardware/camera2/TotalCaptureResult;

    invoke-direct {v3, v4}, Lpnq;-><init>(Landroid/hardware/camera2/TotalCaptureResult;)V

    goto :goto_0

    :cond_0
    new-instance v3, Lpnq;

    iget-object v4, p0, LX96Hold$Still;->r:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-direct {v3, v4}, Lpnq;-><init>(Landroid/hardware/camera2/TotalCaptureResult;)V

    :goto_0
    move-object v10, v3

    new-instance v3, Lpgi;

    iget-object v4, p0, LX96Hold$Still;->p:Lpng;

    invoke-virtual {v4}, Lpng;->d()J

    move-result-wide v4

    iget-object v8, p0, LX96Hold$Still;->a:Lpll;

    iget-object v8, v8, Lpll;->c:Lplm;

    invoke-virtual {v8}, Lplm;->g()J

    move-result-wide v8

    invoke-direct/range {v3 .. v9}, Lpgi;-><init>(JJJ)V

    move-object v11, v3

    const/4 v12, 0x0

    move v3, v12

    :goto_1
    iget-object v4, p0, LX96Hold$Still;->all:Ljava/util/List;

    invoke-interface {v4}, Ljava/util/List;->size()I

    move-result v4

    if-ge v3, v4, :cond_2

    iget-object v4, p0, LX96Hold$Still;->all:Ljava/util/List;

    invoke-interface {v4, v3}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v4

    iget-object v5, p0, LX96Hold$Still;->dist:Lphx;

    if-eq v4, v5, :cond_1

    iget-object v4, p0, LX96Hold$Still;->all:Ljava/util/List;

    invoke-interface {v4, v3}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Lpuq;

    invoke-virtual {v4, v11}, Lpuq;->l(Lpgi;)V

    :cond_1
    add-int/lit8 v3, v3, 0x1

    goto :goto_1

    :cond_2
    new-instance v3, LX96Pro471;

    iget-object v5, p0, LX96Hold$Still;->r:Landroid/hardware/camera2/TotalCaptureResult;

    move-wide v8, v6

    iget-object v6, p0, LX96Hold$Still;->q:Landroid/hardware/camera2/CaptureRequest;

    move-object v7, v0

    move-object v4, v10

    invoke-direct/range {v3 .. v9}, LX96Pro471;-><init>(Lpro;Landroid/hardware/camera2/TotalCaptureResult;Landroid/hardware/camera2/CaptureRequest;Lprj;J)V

    invoke-virtual {v1, v11}, Lpir;->j(Lpgi;)V

    iget-object v0, p0, LX96Hold$Still;->raw:Lpmo;

    new-instance v4, Lphk;

    iget-object v5, p0, LX96Hold$Still;->raw:Lpmo;

    invoke-interface {v5}, Lpmo;->d()Lphh;

    move-result-object v5

    invoke-interface {v5}, Lphh;->d()Lpnx;

    move-result-object v5

    new-instance v6, LX96Still471;

    iget-object v7, p0, LX96Hold$Still;->p:Lpng;

    invoke-direct {v6, v7}, LX96Still471;-><init>(Lpng;)V

    invoke-direct {v4, v5, v6}, Lphk;-><init>(Lpnx;Lprw;)V

    invoke-interface {v0, v4}, Lpmo;->i(Lphk;)V

    :goto_2
    iget-object v0, p0, LX96Hold$Still;->view:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->size()I

    move-result v0

    if-ge v12, v0, :cond_3

    iget-object v0, p0, LX96Hold$Still;->view:Ljava/util/ArrayList;

    invoke-virtual {v0, v12}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lpmo;

    invoke-interface {v0, v2}, Lpmo;->i(Lphk;)V

    add-int/lit8 v12, v12, 0x1

    goto :goto_2

    :cond_3
    invoke-virtual {v1, v3}, Lpir;->k(Lpro;)V

    iget-object v0, p0, LX96Hold$Still;->dist:Lphx;

    invoke-virtual {v0}, Lphx;->close()V

    iget-object v0, p0, LX96Hold$Still;->to:Lpuq;

    invoke-virtual {v0, v3}, Lpuq;->a(Lpro;)V

    iget-object v0, p0, LX96Hold$Still;->a:Lpll;

    iget-object v3, v0, Lpll;->c:Lplm;

    monitor-enter v3
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    :try_start_1
    iget-object v0, p0, LX96Hold$Still;->a:Lpll;

    iget-object v0, v0, Lpll;->c:Lplm;

    iget-object v4, p0, LX96Hold$Still;->q:Landroid/hardware/camera2/CaptureRequest;

    invoke-virtual {v4}, Landroid/hardware/camera2/CaptureRequest;->getTag()Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Ljava/lang/Long;

    invoke-virtual {v4}, Ljava/lang/Long;->longValue()J

    move-result-wide v4

    invoke-virtual {v0, v4, v5}, Lplm;->k(J)V

    monitor-exit v3

    return-void

    :catchall_0
    move-exception v0

    monitor-exit v3
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :try_start_2
    throw v0
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    :catchall_1
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v3, Ljava/lang/StringBuilder;

    const-string v4, "X96_471 still of GCam not filled: "

    invoke-direct {v3, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V

    :try_start_3
    iget-object p0, p0, LX96Hold$Still;->to:Lpuq;

    invoke-virtual {p0, v2}, Lpuq;->cI(Lpna;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_2

    :catchall_2
    invoke-virtual {v1}, Lpir;->h()V

    invoke-virtual {v1}, Lpir;->g()V

    return-void
.end method

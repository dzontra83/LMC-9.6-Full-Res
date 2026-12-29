.class final LX96Hold$Fail;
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
    name = "Fail"
.end annotation


# instance fields
.field final c:Ljava/lang/Object;

.field final l:Ljava/util/List;


# direct methods
.method constructor <init>(Ljava/lang/Object;Ljava/util/List;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Hold$Fail;->c:Ljava/lang/Object;

    iput-object p2, p0, LX96Hold$Fail;->l:Ljava/util/List;

    return-void
.end method


# virtual methods
.method public run()V
    .locals 4

    :try_start_0
    iget-object v0, p0, LX96Hold$Fail;->c:Ljava/lang/Object;

    instance-of v0, v0, Lpmv;

    if-nez v0, :cond_0

    goto :goto_1

    :cond_0
    const-class v0, Lpmv;

    const-string v1, "a"

    invoke-static {v0, v1}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v0

    iget-object v1, p0, LX96Hold$Fail;->c:Ljava/lang/Object;

    invoke-virtual {v0, v1}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lpll;

    const/4 v1, 0x0

    :goto_0
    iget-object v2, p0, LX96Hold$Fail;->l:Ljava/util/List;

    invoke-interface {v2}, Ljava/util/List;->size()I

    move-result v2

    if-ge v1, v2, :cond_1

    new-instance v2, Lpnb;

    iget-object v3, p0, LX96Hold$Fail;->l:Ljava/util/List;

    invoke-interface {v3, v1}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, Landroid/hardware/camera2/CaptureRequest;

    invoke-direct {v2, v3}, Lpnb;-><init>(Landroid/hardware/camera2/CaptureRequest;)V

    const/4 v3, 0x0

    invoke-virtual {v0, v2, v3}, Lpll;->b(Lprj;Lpna;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "X96_471 "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V

    :cond_1
    :goto_1
    return-void
.end method

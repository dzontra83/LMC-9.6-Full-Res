.class final LX96Lut492$Out;
.super Ljava/lang/Object;
.source "X96Lut492.java"

# interfaces
.implements Lpci;


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Lut492;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x18
    name = "Out"
.end annotation


# instance fields
.field fbo:I

.field final h:I

.field final hb:Landroid/hardware/HardwareBuffer;

.field img:Lcom/google/android/libraries/oliveoil/gl/EGLImage;

.field lost:Z

.field final own:LX96Lut492;

.field rbo:I

.field final w:I


# direct methods
.method constructor <init>(LX96Lut492;II)V
    .locals 12

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, LX96Lut492$Out;->own:LX96Lut492;

    iput p2, p0, LX96Lut492$Out;->w:I

    iput p3, p0, LX96Lut492$Out;->h:I

    const/4 v2, 0x1

    const/4 v3, 0x1

    const-wide/16 v4, 0xb00

    move v0, p2

    move v1, p3

    invoke-static/range {v0 .. v5}, Landroid/hardware/HardwareBuffer;->isSupported(IIIIJ)Z

    move-result p1

    if-eqz p1, :cond_0

    goto :goto_0

    :cond_0
    const-wide/16 v4, 0x300

    :goto_0
    move-wide v10, v4

    const/4 v8, 0x1

    const/4 v9, 0x1

    move v6, v0

    move v7, v1

    invoke-static/range {v6 .. v11}, Landroid/hardware/HardwareBuffer;->create(IIIIJ)Landroid/hardware/HardwareBuffer;

    move-result-object p1

    iput-object p1, p0, LX96Lut492$Out;->hb:Landroid/hardware/HardwareBuffer;

    return-void
.end method


# virtual methods
.method public close()V
    .locals 1

    iget-object v0, p0, LX96Lut492$Out;->own:LX96Lut492;

    invoke-static {v0, p0}, LX96Lut492;->-$$Nest$mback(LX96Lut492;LX96Lut492$Out;)V

    return-void
.end method

.method drop()V
    .locals 2

    :try_start_0
    iget-object v0, p0, LX96Lut492$Out;->img:Lcom/google/android/libraries/oliveoil/gl/EGLImage;

    if-eqz v0, :cond_0

    invoke-virtual {v0}, Lcom/google/android/libraries/oliveoil/gl/EGLImage;->close()V

    :cond_0
    iget-object p0, p0, LX96Lut492$Out;->hb:Landroid/hardware/HardwareBuffer;

    invoke-virtual {p0}, Landroid/hardware/HardwareBuffer;->close()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "closing: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Lut492;->say(Ljava/lang/String;)V

    return-void
.end method

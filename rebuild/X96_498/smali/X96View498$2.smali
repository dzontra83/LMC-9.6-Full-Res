.class LX96View498$2;
.super Ljava/lang/Object;
.source "X96View498.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96View498;->lost(Ljava/lang/String;Ljava/lang/String;I)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# direct methods
.method constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 2

    :try_start_0
    invoke-static {}, LX96View498;->-$$Nest$smfront()Z

    move-result p0

    if-eqz p0, :cond_1

    sget p0, Lmod/add;->hdr_processing:I

    if-eqz p0, :cond_0

    goto :goto_0

    :cond_0
    const-string p0, "the app starts again"

    invoke-static {p0}, LX96View498;->-$$Nest$smsay(Ljava/lang/String;)V

    const/4 p0, 0x1

    sput p0, Lmod/add;->camera_fast_restart:I

    invoke-static {}, Lmod/add;->onRestart()I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "restart: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96View498;->-$$Nest$smsay(Ljava/lang/String;)V

    :cond_1
    :goto_0
    return-void
.end method

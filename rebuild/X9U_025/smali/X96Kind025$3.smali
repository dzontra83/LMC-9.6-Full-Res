.class LX96Kind025$3;
.super Ljava/lang/Object;
.source "X96Kind025.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Kind025;->restart(I)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic val$tries:I


# direct methods
.method constructor <init>(I)V
    .locals 0
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput p1, p0, LX96Kind025$3;->val$tries:I

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 2

    :try_start_0
    invoke-static {}, LX96Kind025;->-$$Nest$smfront()Z

    move-result v0

    if-nez v0, :cond_0

    const/4 p0, 0x0

    invoke-static {p0}, LX96Kind025;->-$$Nest$sfputagain(Z)V

    return-void

    :cond_0
    sget v0, Lmod/add;->hdr_processing:I

    const/4 v1, 0x1

    if-le v0, v1, :cond_1

    iget p0, p0, LX96Kind025$3;->val$tries:I

    if-lez p0, :cond_1

    sub-int/2addr p0, v1

    invoke-static {p0}, LX96Kind025;->-$$Nest$smrestart(I)V

    return-void

    :cond_1
    const-string p0, "the app starts again"

    invoke-static {p0}, LX96Kind025;->-$$Nest$smsay(Ljava/lang/String;)V

    sput v1, Lmod/add;->camera_fast_restart:I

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

    invoke-static {p0}, LX96Kind025;->-$$Nest$smsay(Ljava/lang/String;)V

    return-void
.end method

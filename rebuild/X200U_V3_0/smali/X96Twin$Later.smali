.class final LX96Twin$Later;
.super Ljava/lang/Object;
.source "X96Twin.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Twin;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x1a
    name = "Later"
.end annotation


# instance fields
.field private final since:J


# direct methods
.method private constructor <init>()V
    .locals 2

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    invoke-static {}, LX96Twin;->-$$Nest$smnow()J

    move-result-wide v0

    iput-wide v0, p0, LX96Twin$Later;->since:J

    return-void
.end method

.method synthetic constructor <init>(LX96Twin-IA;)V
    .locals 0

    invoke-direct {p0}, LX96Twin$Later;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 4

    invoke-static {}, LX96Twin;->busy()Z

    move-result v0

    if-eqz v0, :cond_0

    invoke-static {}, LX96Twin;->-$$Nest$smnow()J

    move-result-wide v0

    iget-wide v2, p0, LX96Twin$Later;->since:J

    sub-long/2addr v0, v2

    const-wide/16 v2, 0x3a98

    cmp-long v0, v0, v2

    if-gez v0, :cond_0

    new-instance v0, Landroid/os/Handler;

    invoke-static {}, Landroid/os/Looper;->getMainLooper()Landroid/os/Looper;

    move-result-object v1

    invoke-direct {v0, v1}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    const-wide/16 v1, 0x32

    invoke-virtual {v0, p0, v1, v2}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    return-void

    :cond_0
    const/4 p0, 0x0

    invoke-static {p0}, LX96Twin;->-$$Nest$sfputcur(LX96Twin;)V

    const/4 p0, 0x0

    invoke-static {p0}, LX96Twin;->-$$Nest$sfputlater(Z)V

    invoke-static {}, Lcamera_fast_restart;->onRestart()V

    return-void
.end method

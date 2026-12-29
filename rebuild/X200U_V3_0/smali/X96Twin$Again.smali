.class final LX96Twin$Again;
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
    name = "Again"
.end annotation


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method synthetic constructor <init>(LX96Twin-IA;)V
    .locals 0

    invoke-direct {p0}, LX96Twin$Again;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 5

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object p0

    const-string v0, "X96HB366"

    invoke-interface {p0, v0}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    invoke-static {}, LX96Twin;->busy()Z

    move-result v1

    if-nez v1, :cond_1

    const-string v1, "X96STOP282"

    invoke-interface {p0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p0

    if-nez p0, :cond_1

    instance-of p0, v0, Ljava/lang/Long;

    if-eqz p0, :cond_0

    invoke-static {}, LX96Twin;->-$$Nest$smnow()J

    move-result-wide v1

    check-cast v0, Ljava/lang/Long;

    invoke-virtual {v0}, Ljava/lang/Long;->longValue()J

    move-result-wide v3

    sub-long/2addr v1, v3

    const-wide/16 v3, 0x4b0

    cmp-long p0, v1, v3

    if-gez p0, :cond_0

    goto :goto_0

    :cond_0
    const-string p0, "camera started again"

    invoke-static {p0}, LX96Twin;->-$$Nest$smsay(Ljava/lang/String;)V

    const/4 p0, 0x1

    sput p0, Lmod/add;->camera_fast_restart:I

    invoke-static {}, Lmod/add;->onRestart()I

    :cond_1
    :goto_0
    return-void
.end method

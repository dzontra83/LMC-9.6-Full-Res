.class LX96Lut492$2;
.super Ljava/lang/Thread;
.source "X96Lut492.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Lut492;->next(Landroid/hardware/HardwareBuffer;Lows;)Landroid/hardware/HardwareBuffer;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic val$n:Ljava/lang/String;


# direct methods
.method constructor <init>(Ljava/lang/String;Ljava/lang/String;)V
    .locals 0

    iput-object p2, p0, LX96Lut492$2;->val$n:Ljava/lang/String;

    invoke-direct {p0, p1}, Ljava/lang/Thread;-><init>(Ljava/lang/String;)V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 0

    iget-object p0, p0, LX96Lut492$2;->val$n:Ljava/lang/String;

    invoke-static {p0}, LX96Lut492;->-$$Nest$smread(Ljava/lang/String;)V

    return-void
.end method

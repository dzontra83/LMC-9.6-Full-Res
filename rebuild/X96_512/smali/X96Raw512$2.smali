.class LX96Raw512$2;
.super Ljava/lang/Object;
.source "X96Raw512.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Raw512;->came(Landroid/media/Image;)V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:LX96Raw512;

.field final synthetic val$i:Landroid/media/Image;


# direct methods
.method constructor <init>(LX96Raw512;Landroid/media/Image;)V
    .locals 0
    .annotation system Ldalvik/annotation/MethodParameters;
        accessFlags = {
            0x8010,
            0x1010
        }
        names = {
            null,
            null
        }
    .end annotation

    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput-object p1, p0, LX96Raw512$2;->this$0:LX96Raw512;

    iput-object p2, p0, LX96Raw512$2;->val$i:Landroid/media/Image;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 1

    iget-object v0, p0, LX96Raw512$2;->this$0:LX96Raw512;

    iget-object p0, p0, LX96Raw512$2;->val$i:Landroid/media/Image;

    invoke-static {v0, p0}, LX96Raw512;->-$$Nest$mtake(LX96Raw512;Landroid/media/Image;)V

    return-void
.end method

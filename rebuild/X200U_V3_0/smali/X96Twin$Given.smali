.class final LX96Twin$Given;
.super Ljava/lang/Object;
.source "X96Twin.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Twin;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x12
    name = "Given"
.end annotation


# instance fields
.field private final i:Landroid/media/Image;

.field final synthetic this$0:LX96Twin;


# direct methods
.method constructor <init>(LX96Twin;Landroid/media/Image;)V
    .locals 0
    .annotation system Ldalvik/annotation/MethodParameters;
        accessFlags = {
            0x1010,
            0x0
        }
        names = {
            null,
            null
        }
    .end annotation

    iput-object p1, p0, LX96Twin$Given;->this$0:LX96Twin;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p2, p0, LX96Twin$Given;->i:Landroid/media/Image;

    return-void
.end method


# virtual methods
.method public run()V
    .locals 1

    iget-object v0, p0, LX96Twin$Given;->this$0:LX96Twin;

    iget-object p0, p0, LX96Twin$Given;->i:Landroid/media/Image;

    invoke-static {v0, p0}, LX96Twin;->-$$Nest$mgive(LX96Twin;Landroid/media/Image;)V

    return-void
.end method

.class LX96Kind025$2;
.super Ljava/lang/Object;
.source "X96Kind025.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Kind025;->fired()V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic val$i:I

.field final synthetic val$j:I


# direct methods
.method constructor <init>(II)V
    .locals 0
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput p1, p0, LX96Kind025$2;->val$i:I

    iput p2, p0, LX96Kind025$2;->val$j:I

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 1

    iget v0, p0, LX96Kind025$2;->val$i:I

    iget p0, p0, LX96Kind025$2;->val$j:I

    invoke-static {v0, p0}, LX96Kind025;->-$$Nest$smnone(II)V

    return-void
.end method

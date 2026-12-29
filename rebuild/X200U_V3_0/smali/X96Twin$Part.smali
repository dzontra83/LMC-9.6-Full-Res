.class final LX96Twin$Part;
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
    name = "Part"
.end annotation


# instance fields
.field private final a:I

.field private final b:I

.field private final from:J

.field private final row:I

.field private final to:J

.field private final w:I


# direct methods
.method constructor <init>(JJIIII)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-wide p1, p0, LX96Twin$Part;->to:J

    iput-wide p3, p0, LX96Twin$Part;->from:J

    iput p5, p0, LX96Twin$Part;->row:I

    iput p6, p0, LX96Twin$Part;->w:I

    iput p7, p0, LX96Twin$Part;->a:I

    iput p8, p0, LX96Twin$Part;->b:I

    return-void
.end method


# virtual methods
.method public run()V
    .locals 9

    const/4 v0, -0x4

    invoke-static {v0}, Landroid/os/Process;->setThreadPriority(I)V

    iget-wide v1, p0, LX96Twin$Part;->to:J

    iget-wide v3, p0, LX96Twin$Part;->from:J

    iget v5, p0, LX96Twin$Part;->row:I

    iget v6, p0, LX96Twin$Part;->w:I

    iget v7, p0, LX96Twin$Part;->a:I

    iget v8, p0, LX96Twin$Part;->b:I

    invoke-static/range {v1 .. v8}, LX96Twin;->-$$Nest$smcopy(JJIIII)V

    return-void
.end method

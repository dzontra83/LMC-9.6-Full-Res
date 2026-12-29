.class final LX96Uhdr506$Head;
.super Ljava/lang/Object;
.source "X96Uhdr506.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Uhdr506;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x1a
    name = "Head"
.end annotation


# instance fields
.field mpf:[B

.field mpfAt:J

.field note:Ljava/lang/String;

.field pictureAt:J

.field size:I

.field final xmp:Ljava/util/List;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/List<",
            "[B>;"
        }
    .end annotation
.end field


# direct methods
.method private constructor <init>()V
    .locals 1

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    iput-object v0, p0, LX96Uhdr506$Head;->xmp:Ljava/util/List;

    const-string v0, ""

    iput-object v0, p0, LX96Uhdr506$Head;->note:Ljava/lang/String;

    return-void
.end method

.method synthetic constructor <init>(LX96Uhdr506-IA;)V
    .locals 0

    invoke-direct {p0}, LX96Uhdr506$Head;-><init>()V

    return-void
.end method

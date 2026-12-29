.class final LX96Wb487$Kept;
.super Ljava/lang/Object;
.source "X96Wb487.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Wb487;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x1a
    name = "Kept"
.end annotation


# instance fields
.field born:J

.field fifty:Z

.field from:Ljava/lang/String;

.field g:[F

.field light:D

.field m:[I

.field final seen:Ljava/util/Map;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/Map<",
            "Ljava/lang/String;",
            "[D>;"
        }
    .end annotation
.end field

.field used:J

.field wall:J


# direct methods
.method private constructor <init>()V
    .locals 1

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    new-instance v0, Ljava/util/TreeMap;

    invoke-direct {v0}, Ljava/util/TreeMap;-><init>()V

    iput-object v0, p0, LX96Wb487$Kept;->seen:Ljava/util/Map;

    return-void
.end method

.method synthetic constructor <init>(LX96Wb487-IA;)V
    .locals 0

    invoke-direct {p0}, LX96Wb487$Kept;-><init>()V

    return-void
.end method

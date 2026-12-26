.class final LX96Side494$Own;
.super Ljava/lang/Object;
.source "X96Side494.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingClass;
    value = LX96Side494;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x1a
    name = "Own"
.end annotation


# instance fields
.field final list:Z

.field final outer:LX96Side494$Own;

.field final side:I

.field suffix:Ljava/lang/String;


# direct methods
.method constructor <init>(IZLX96Side494$Own;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput p1, p0, LX96Side494$Own;->side:I

    iput-boolean p2, p0, LX96Side494$Own;->list:Z

    iput-object p3, p0, LX96Side494$Own;->outer:LX96Side494$Own;

    return-void
.end method

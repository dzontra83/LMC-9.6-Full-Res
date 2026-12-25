.class public final LX96Tele477;
.super Ljava/lang/Object;
.source "X96Tele477.java"


# direct methods
.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static ev(JFLjava/lang/Object;)F
    .locals 5

    const-wide/16 v0, 0x0

    cmp-long v0, p0, v0

    if-gtz v0, :cond_0

    goto :goto_0

    :cond_0
    long-to-double p0, p0

    invoke-static {p0, p1}, Ljava/lang/Math;->log10(D)D

    move-result-wide p0

    instance-of v0, p3, Ljava/lang/Float;

    const-wide v1, 0x3fd3441355475a32L    # 0.30103

    if-eqz v0, :cond_1

    check-cast p3, Ljava/lang/Float;

    invoke-virtual {p3}, Ljava/lang/Float;->floatValue()F

    move-result p3

    float-to-double v3, p3

    mul-double/2addr v3, v1

    sub-double/2addr p0, v3

    :cond_1
    const-wide/high16 v3, 0x4026000000000000L    # 11.0

    sub-double/2addr p0, v3

    div-double/2addr p0, v1

    const-wide/high16 v0, 0x3ff0000000000000L    # 1.0

    invoke-static {v0, v1, p0, p1}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    const-wide/16 v0, 0x0

    cmpg-double p3, p0, v0

    if-lez p3, :cond_3

    const-string p3, "x96_teledark477_off.txt"

    invoke-static {p3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p3

    if-nez p3, :cond_3

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object p3

    const-string v0, "X96MANUALNS"

    invoke-virtual {p3, v0}, Ljava/util/Properties;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p3

    if-eqz p3, :cond_2

    goto :goto_0

    :cond_2
    const-wide v0, 0x3fd999999999999aL    # 0.4

    mul-double/2addr p0, v0

    const-wide v0, -0x402ccccccccccccdL    # -0.3

    sub-double/2addr v0, p0

    double-to-float p0, v0

    invoke-static {p2, p0}, Ljava/lang/Math;->min(FF)F

    move-result p0

    return p0

    :cond_3
    :goto_0
    return p2
.end method

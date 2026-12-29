.class final LX96View023;
.super Ljava/lang/Object;
.source "X96View023.java"


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96View023$Ask;
    }
.end annotation


# static fields
.field static final FS:Ljava/lang/String; = "#version 300 es\n#extension GL_OES_EGL_image_external_essl3 : require\nprecision highp float;uniform samplerExternalOES cam;in vec2 p;out vec4 o;vec3 L(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}void main(){vec3 s=vec3(0.);for(int i=0;i<16;i++)s+=L(clamp(texture(cam,p+(vec2(float(i&3),float(i>>2))-1.5)/vec2(192.,144.)).rgb,0.,1.));o=vec4(sqrt(s/16.),1.);}"

.field static final GRADE:Ljava/lang/String; = "vec3 L(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}uniform float haze,gain;uniform mat3 mat;const vec3 Y=vec3(.2126,.7152,.0722);vec3 grade(vec3 c){vec3 l=max(L(c)-haze,0.)/(1.-haze),r=max(mat*l,0.);r*=dot(l,Y)/max(dot(r,Y),1e-5);r=min(r*gain/(1.+(gain-1.)*max(r.r,max(r.g,r.b))),1.);return mix(r*12.92,1.055*pow(max(r,1e-5),vec3(1./2.4))-.055,step(.0031308,r));}"

.field static final H:I = 0x24

.field static final LIGHT:Ljava/lang/String; = "vec3 L(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}"

.field static final W:I = 0x30

.field private static at:J = 0x0L

.field private static drawn:J = 0x0L

.field private static gain:F = 1.0f

.field private static haze:F = 0.0f

.field private static lens:Ljava/lang/String; = ""

.field private static lines:I

.field private static mat:[F

.field private static said:J


# direct methods
.method static constructor <clinit>()V
    .locals 0

    return-void
.end method

.method constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static ask()LX96View023$Ask;
    .locals 4

    invoke-static {}, LX96Phone;->tele()Ljava/lang/String;

    move-result-object v0

    if-nez v0, :cond_0

    const/4 v0, 0x0

    return-object v0

    :cond_0
    new-instance v1, LX96View023$Ask;

    invoke-direct {v1}, LX96View023$Ask;-><init>()V

    iput-object v0, v1, LX96View023$Ask;->lens:Ljava/lang/String;

    invoke-static {}, LX96Phone;->iso()I

    move-result v2

    iput v2, v1, LX96View023$Ask;->iso:I

    iget v2, v1, LX96View023$Ask;->iso:I

    int-to-float v2, v2

    const v3, 0x46473800    # 12750.0f

    div-float/2addr v2, v3

    const v3, 0x3fa66666    # 1.3f

    invoke-static {v3, v2}, Ljava/lang/Math;->min(FF)F

    move-result v2

    const v3, 0x3e99999a    # 0.3f

    invoke-static {v3, v2}, Ljava/lang/Math;->max(FF)F

    move-result v2

    const v3, 0x3d23d70a    # 0.04f

    mul-float/2addr v2, v3

    iput v2, v1, LX96View023$Ask;->most:F

    invoke-static {v0}, LX96Phone;->normal(Ljava/lang/String;)[F

    move-result-object v0

    iput-object v0, v1, LX96View023$Ask;->mat:[F

    return-object v1
.end method

.method private static d(D)D
    .locals 2

    const-wide v0, 0x40c3880000000000L    # 10000.0

    mul-double/2addr p0, v0

    invoke-static {p0, p1}, Ljava/lang/Math;->round(D)J

    move-result-wide p0

    long-to-double p0, p0

    div-double/2addr p0, v0

    return-wide p0
.end method

.method static declared-synchronized due(LX96View023$Ask;J)Z
    .locals 5

    const-class v0, LX96View023;

    monitor-enter v0

    :try_start_0
    iget-object p0, p0, LX96View023$Ask;->lens:Ljava/lang/String;

    sget-object v1, LX96View023;->lens:Ljava/lang/String;

    invoke-virtual {p0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_1

    sget-wide v1, LX96View023;->at:J

    sub-long v1, p1, v1

    const-wide/16 v3, 0xb4

    cmp-long p0, v1, v3

    if-gez p0, :cond_1

    sget-wide v1, LX96View023;->drawn:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    sub-long/2addr p1, v1

    const-wide/16 v1, 0x5dc

    cmp-long p0, p1, v1

    if-lez p0, :cond_0

    goto :goto_0

    :cond_0
    const/4 p0, 0x0

    goto :goto_1

    :cond_1
    :goto_0
    const/4 p0, 0x1

    :goto_1
    monitor-exit v0

    return p0

    :catchall_0
    move-exception p0

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method

.method static declared-synchronized learn(Ljava/nio/ByteBuffer;LX96View023$Ask;J)V
    .locals 18

    move-object/from16 v0, p1

    const-class v1, LX96View023;

    monitor-enter v1

    const/16 v2, 0x1440

    :try_start_0
    new-array v2, v2, [F

    const/16 v3, 0x6c0

    new-array v4, v3, [F

    const-wide/16 v5, 0x0

    move-wide v9, v5

    const/4 v8, 0x0

    :goto_0
    if-ge v8, v3, :cond_1

    const/4 v11, 0x0

    :goto_1
    const/4 v12, 0x3

    if-ge v11, v12, :cond_0

    mul-int/lit8 v12, v8, 0x4

    add-int/2addr v12, v11

    move-object/from16 v13, p0

    invoke-virtual {v13, v12}, Ljava/nio/ByteBuffer;->get(I)B

    move-result v12

    and-int/lit16 v12, v12, 0xff

    int-to-float v12, v12

    const/high16 v14, 0x437f0000    # 255.0f

    div-float/2addr v12, v14

    mul-int/lit8 v14, v8, 0x3

    add-int/2addr v14, v11

    mul-float/2addr v12, v12

    aput v12, v2, v14

    add-int/lit8 v11, v11, 0x1

    goto :goto_1

    :cond_0
    move-object/from16 v13, p0

    mul-int/lit8 v11, v8, 0x3

    aget v12, v2, v11

    const v14, 0x3e59b3d0    # 0.2126f

    mul-float/2addr v12, v14

    add-int/lit8 v14, v11, 0x1

    aget v14, v2, v14

    const v15, 0x3f371759    # 0.7152f

    mul-float/2addr v14, v15

    add-float/2addr v12, v14

    add-int/lit8 v11, v11, 0x2

    aget v11, v2, v11

    const v14, 0x3d93dd98    # 0.0722f

    mul-float/2addr v11, v14

    add-float/2addr v12, v11

    aput v12, v4, v8

    float-to-double v11, v12

    add-double/2addr v9, v11

    add-int/lit8 v8, v8, 0x1

    goto :goto_0

    :cond_1
    invoke-virtual {v4}, [F->clone()Ljava/lang/Object;

    move-result-object v8

    check-cast v8, [F

    invoke-static {v8}, Ljava/util/Arrays;->sort([F)V

    const/16 v11, 0x11

    aget v8, v8, v11

    int-to-double v11, v3

    div-double/2addr v9, v11

    double-to-float v9, v9

    move-wide v10, v5

    move-wide v12, v10

    const/4 v14, 0x0

    const/4 v15, 0x0

    :goto_2
    if-ge v14, v3, :cond_3

    aget v16, v4, v14

    cmpg-float v16, v16, v8

    if-gtz v16, :cond_2

    mul-int/lit8 v16, v14, 0x3

    aget v3, v2, v16

    move/from16 p0, v8

    float-to-double v7, v3

    add-double/2addr v5, v7

    add-int/lit8 v3, v16, 0x1

    aget v3, v2, v3

    float-to-double v7, v3

    add-double/2addr v10, v7

    add-int/lit8 v16, v16, 0x2

    aget v3, v2, v16

    float-to-double v7, v3

    add-double/2addr v12, v7

    add-int/lit8 v15, v15, 0x1

    goto :goto_3

    :cond_2
    move/from16 p0, v8

    :goto_3
    add-int/lit8 v14, v14, 0x1

    const/16 v3, 0x6c0

    move/from16 v8, p0

    goto :goto_2

    :cond_3
    iget v2, v0, LX96View023$Ask;->most:F

    invoke-static {v10, v11, v12, v13}, Ljava/lang/Math;->min(DD)D

    move-result-wide v3

    invoke-static {v5, v6, v3, v4}, Ljava/lang/Math;->min(DD)D

    move-result-wide v3

    int-to-double v7, v15

    div-double/2addr v3, v7

    double-to-float v3, v3

    const v4, 0x3f6b851f    # 0.92f

    mul-float/2addr v3, v4

    invoke-static {v2, v3}, Ljava/lang/Math;->min(FF)F

    move-result v2

    const/high16 v3, 0x3f800000    # 1.0f

    sub-float v4, v3, v2

    mul-float/2addr v4, v9

    sub-float v14, v9, v2

    const v15, 0x358637bd    # 1.0E-6f

    invoke-static {v14, v15}, Ljava/lang/Math;->max(FF)F

    move-result v14

    div-float/2addr v4, v14

    const/high16 v14, 0x40400000    # 3.0f

    invoke-static {v14, v4}, Ljava/lang/Math;->min(FF)F

    move-result v4

    cmpl-float v14, v4, v3

    if-gez v14, :cond_4

    move v4, v3

    :cond_4
    iget-object v14, v0, LX96View023$Ask;->lens:Ljava/lang/String;

    sget-object v15, LX96View023;->lens:Ljava/lang/String;

    invoke-virtual {v14, v15}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v14

    if-eqz v14, :cond_6

    sget-wide v14, LX96View023;->drawn:J

    sub-long v14, p2, v14

    const-wide/16 v16, 0x5dc

    cmp-long v14, v14, v16

    if-lez v14, :cond_5

    goto :goto_4

    :cond_5
    const/4 v14, 0x0

    goto :goto_5

    :cond_6
    :goto_4
    const/4 v14, 0x1

    :goto_5
    if-eqz v14, :cond_7

    move/from16 v17, v4

    goto :goto_6

    :cond_7
    sget-wide v15, LX96View023;->at:J

    move/from16 p0, v3

    move/from16 v17, v4

    sub-long v3, p2, v15

    neg-long v3, v3

    long-to-double v3, v3

    const-wide v15, 0x4075e00000000000L    # 350.0

    div-double/2addr v3, v15

    invoke-static {v3, v4}, Ljava/lang/Math;->exp(D)D

    move-result-wide v3

    double-to-float v3, v3

    sub-float v3, p0, v3

    :goto_6
    sget v4, LX96View023;->haze:F

    sub-float/2addr v2, v4

    mul-float/2addr v2, v3

    add-float/2addr v4, v2

    sput v4, LX96View023;->haze:F

    sget v2, LX96View023;->gain:F

    sub-float v4, v17, v2

    mul-float/2addr v4, v3

    add-float/2addr v2, v4

    sput v2, LX96View023;->gain:F

    iget-object v2, v0, LX96View023$Ask;->lens:Ljava/lang/String;

    sput-object v2, LX96View023;->lens:Ljava/lang/String;

    sput-wide p2, LX96View023;->at:J

    if-nez v14, :cond_8

    sget-wide v2, LX96View023;->said:J

    sub-long v2, p2, v2

    const-wide/16 v14, 0x2710

    cmp-long v2, v2, v14

    if-lez v2, :cond_9

    :cond_8
    sget v2, LX96View023;->lines:I

    add-int/lit8 v3, v2, 0x1

    sput v3, LX96View023;->lines:I

    const/16 v3, 0x28

    if-ge v2, v3, :cond_9

    sput-wide p2, LX96View023;->said:J

    iget-object v2, v0, LX96View023$Ask;->lens:Ljava/lang/String;

    iget v0, v0, LX96View023$Ask;->iso:I

    div-double/2addr v5, v7

    invoke-static {v5, v6}, LX96View023;->d(D)D

    move-result-wide v3

    div-double/2addr v10, v7

    invoke-static {v10, v11}, LX96View023;->d(D)D

    move-result-wide v5

    div-double/2addr v12, v7

    invoke-static {v12, v13}, LX96View023;->d(D)D

    move-result-wide v7

    float-to-double v9, v9

    invoke-static {v9, v10}, LX96View023;->d(D)D

    move-result-wide v9

    sget v11, LX96View023;->haze:F

    float-to-double v11, v11

    invoke-static {v11, v12}, LX96View023;->d(D)D

    move-result-wide v11

    sget v13, LX96View023;->gain:F

    float-to-double v13, v13

    invoke-static {v13, v14}, LX96View023;->d(D)D

    move-result-wide v13

    new-instance v15, Ljava/lang/StringBuilder;

    invoke-direct {v15}, Ljava/lang/StringBuilder;-><init>()V

    move-wide/from16 p0, v13

    const-string v13, "X9U_023 viewfinder of camera "

    invoke-virtual {v15, v13}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, ", ISO "

    invoke-virtual {v15, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, ": darkest places "

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v3, v4}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    const-string v0, " "

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v5, v6}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    const-string v0, " "

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v7, v8}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    const-string v0, ", middle "

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v9, v10}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    const-string v0, "; veil of "

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v11, v12}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    const-string v0, " taken off, x "

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-wide/from16 v2, p0

    invoke-virtual {v15, v2, v3}, Ljava/lang/StringBuilder;->append(D)Ljava/lang/StringBuilder;

    const-string v0, " (off: x9u_view023_off.txt)"

    invoke-virtual {v15, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_9
    monitor-exit v1

    return-void

    :catchall_0
    move-exception v0

    :try_start_1
    monitor-exit v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0
.end method

.method static declared-synchronized now(LX96View023$Ask;J)[F
    .locals 6

    const-class v0, LX96View023;

    monitor-enter v0

    const/16 v1, 0xb

    :try_start_0
    new-array v1, v1, [F

    sget v2, LX96View023;->haze:F

    const/4 v3, 0x0

    aput v2, v1, v3

    sget v2, LX96View023;->gain:F

    const/4 v4, 0x1

    aput v2, v1, v4

    iget-object v2, p0, LX96View023$Ask;->mat:[F

    const/4 v4, 0x2

    const/16 v5, 0x9

    invoke-static {v2, v3, v1, v4, v5}, Ljava/lang/System;->arraycopy(Ljava/lang/Object;ILjava/lang/Object;II)V

    iget-object p0, p0, LX96View023$Ask;->mat:[F

    sput-object p0, LX96View023;->mat:[F

    sput-wide p1, LX96View023;->drawn:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit v0

    return-object v1

    :catchall_0
    move-exception p0

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method

.method static declared-synchronized soon()Z
    .locals 5

    const-class v0, LX96View023;

    monitor-enter v0

    :try_start_0
    sget-object v1, LX96View023;->mat:[F

    if-eqz v1, :cond_0

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v1

    sget-wide v3, LX96View023;->drawn:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    sub-long/2addr v1, v3

    const-wide/16 v3, 0x5dc

    cmp-long v1, v1, v3

    if-gtz v1, :cond_0

    const/4 v1, 0x1

    goto :goto_0

    :cond_0
    const/4 v1, 0x0

    :goto_0
    monitor-exit v0

    return v1

    :catchall_0
    move-exception v1

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v1
.end method

.method static still([I)V
    .locals 26

    move-object/from16 v0, p0

    const-class v1, LX96View023;

    monitor-enter v1

    :try_start_0
    sget-object v2, LX96View023;->mat:[F

    if-eqz v2, :cond_6

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v2

    sget-wide v4, LX96View023;->drawn:J

    sub-long/2addr v2, v4

    const-wide/16 v4, 0x5dc

    cmp-long v2, v2, v4

    if-lez v2, :cond_0

    goto/16 :goto_5

    :cond_0
    sget v2, LX96View023;->haze:F

    sget v3, LX96View023;->gain:F

    sget-object v4, LX96View023;->mat:[F

    monitor-exit v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const/16 v1, 0x100

    new-array v5, v1, [F

    const/16 v6, 0x1001

    new-array v6, v6, [I

    const/4 v8, 0x0

    :goto_0
    const-wide v11, 0x3ff0e147ae147ae1L    # 1.055

    const-wide v13, 0x3fac28f5c28f5c29L    # 0.055

    const-wide v15, 0x406fe00000000000L    # 255.0

    const/16 v17, 0x0

    const/4 v7, 0x0

    const-wide v18, 0x4029d70a3d70a3d7L    # 12.92

    const/high16 v9, 0x3f800000    # 1.0f

    if-ge v8, v1, :cond_2

    move v10, v2

    int-to-double v1, v8

    div-double/2addr v1, v15

    const-wide v15, 0x3fa4b5dcc63f1412L    # 0.04045

    cmpg-double v15, v1, v15

    if-gtz v15, :cond_1

    div-double v1, v1, v18

    goto :goto_1

    :cond_1
    add-double/2addr v1, v13

    div-double/2addr v1, v11

    const-wide v11, 0x4003333333333333L    # 2.4

    invoke-static {v1, v2, v11, v12}, Ljava/lang/Math;->pow(DD)D

    move-result-wide v1

    :goto_1
    double-to-float v1, v1

    sub-float/2addr v1, v10

    invoke-static {v7, v1}, Ljava/lang/Math;->max(FF)F

    move-result v1

    sub-float/2addr v9, v10

    div-float/2addr v1, v9

    aput v1, v5, v8

    add-int/lit8 v8, v8, 0x1

    move v2, v10

    const/16 v1, 0x100

    goto :goto_0

    :cond_2
    move/from16 v1, v17

    :goto_2
    const/16 v2, 0x1000

    const-wide/high16 v20, 0x40b0000000000000L    # 4096.0

    if-gt v1, v2, :cond_4

    move-wide/from16 v22, v11

    int-to-double v11, v1

    div-double v24, v11, v20

    mul-double v24, v24, v11

    div-double v10, v24, v20

    const-wide v20, 0x3f69a5c37387b719L    # 0.0031308

    cmpg-double v2, v10, v20

    if-gtz v2, :cond_3

    mul-double v10, v10, v18

    move-wide/from16 v24, v13

    goto :goto_3

    :cond_3
    move-wide/from16 v24, v13

    const-wide v13, 0x3fdaaaaaaaaaaaabL    # 0.4166666666666667

    invoke-static {v10, v11, v13, v14}, Ljava/lang/Math;->pow(DD)D

    move-result-wide v10

    mul-double v10, v10, v22

    sub-double v10, v10, v24

    :goto_3
    mul-double/2addr v10, v15

    invoke-static {v10, v11}, Ljava/lang/Math;->round(D)J

    move-result-wide v10

    long-to-int v2, v10

    aput v2, v6, v1

    add-int/lit8 v1, v1, 0x1

    move-wide/from16 v11, v22

    move-wide/from16 v13, v24

    goto :goto_2

    :cond_4
    move/from16 v1, v17

    :goto_4
    array-length v2, v0

    if-ge v1, v2, :cond_5

    aget v2, v0, v1

    shr-int/lit8 v8, v2, 0x10

    and-int/lit16 v8, v8, 0xff

    aget v8, v5, v8

    shr-int/lit8 v10, v2, 0x8

    and-int/lit16 v10, v10, 0xff

    aget v10, v5, v10

    and-int/lit16 v11, v2, 0xff

    aget v11, v5, v11

    aget v12, v4, v17

    mul-float/2addr v12, v8

    const/4 v13, 0x1

    aget v13, v4, v13

    mul-float/2addr v13, v10

    add-float/2addr v12, v13

    const/4 v13, 0x2

    aget v13, v4, v13

    mul-float/2addr v13, v11

    add-float/2addr v12, v13

    invoke-static {v7, v12}, Ljava/lang/Math;->max(FF)F

    move-result v12

    const/4 v13, 0x3

    aget v13, v4, v13

    mul-float/2addr v13, v8

    const/4 v14, 0x4

    aget v14, v4, v14

    mul-float/2addr v14, v10

    add-float/2addr v13, v14

    const/4 v14, 0x5

    aget v14, v4, v14

    mul-float/2addr v14, v11

    add-float/2addr v13, v14

    invoke-static {v7, v13}, Ljava/lang/Math;->max(FF)F

    move-result v13

    const/4 v14, 0x6

    aget v14, v4, v14

    mul-float/2addr v14, v8

    const/4 v15, 0x7

    aget v15, v4, v15

    mul-float/2addr v15, v10

    add-float/2addr v14, v15

    const/16 v15, 0x8

    aget v16, v4, v15

    mul-float v16, v16, v11

    add-float v14, v14, v16

    invoke-static {v7, v14}, Ljava/lang/Math;->max(FF)F

    move-result v14

    const v16, 0x3e59b3d0    # 0.2126f

    mul-float v8, v8, v16

    const v18, 0x3f371759    # 0.7152f

    mul-float v10, v10, v18

    add-float/2addr v8, v10

    const v10, 0x3d93dd98    # 0.0722f

    mul-float/2addr v11, v10

    add-float/2addr v8, v11

    mul-float v16, v16, v12

    mul-float v18, v18, v13

    add-float v16, v16, v18

    mul-float/2addr v10, v14

    add-float v10, v16, v10

    const v11, 0x3727c5ac    # 1.0E-5f

    invoke-static {v10, v11}, Ljava/lang/Math;->max(FF)F

    move-result v10

    div-float/2addr v8, v10

    mul-float v10, v8, v3

    sub-float v11, v3, v9

    mul-float/2addr v11, v8

    invoke-static {v13, v14}, Ljava/lang/Math;->max(FF)F

    move-result v8

    invoke-static {v12, v8}, Ljava/lang/Math;->max(FF)F

    move-result v8

    mul-float/2addr v11, v8

    add-float/2addr v11, v9

    div-float/2addr v10, v11

    const/high16 v8, -0x1000000

    and-int/2addr v2, v8

    mul-float/2addr v12, v10

    invoke-static {v9, v12}, Ljava/lang/Math;->min(FF)F

    move-result v8

    float-to-double v11, v8

    invoke-static {v11, v12}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v11

    mul-double v11, v11, v20

    const-wide/high16 v18, 0x3fe0000000000000L    # 0.5

    add-double v11, v11, v18

    double-to-int v8, v11

    aget v8, v6, v8

    shl-int/lit8 v8, v8, 0x10

    or-int/2addr v2, v8

    mul-float/2addr v13, v10

    invoke-static {v9, v13}, Ljava/lang/Math;->min(FF)F

    move-result v8

    float-to-double v11, v8

    invoke-static {v11, v12}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v11

    mul-double v11, v11, v20

    add-double v11, v11, v18

    double-to-int v8, v11

    aget v8, v6, v8

    shl-int/2addr v8, v15

    or-int/2addr v2, v8

    mul-float/2addr v14, v10

    invoke-static {v9, v14}, Ljava/lang/Math;->min(FF)F

    move-result v8

    float-to-double v10, v8

    invoke-static {v10, v11}, Ljava/lang/Math;->sqrt(D)D

    move-result-wide v10

    mul-double v10, v10, v20

    add-double v10, v10, v18

    double-to-int v8, v10

    aget v8, v6, v8

    or-int/2addr v2, v8

    aput v2, v0, v1

    add-int/lit8 v1, v1, 0x1

    goto/16 :goto_4

    :cond_5
    return-void

    :cond_6
    :goto_5
    :try_start_1
    monitor-exit v1

    return-void

    :catchall_0
    move-exception v0

    monitor-exit v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v0
.end method

.class public final LX96Big508;
.super Ljava/lang/Object;
.source "X96Big508.java"


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96Big508$Shot;,
        LX96Big508$Step;,
        LX96Big508$Drain;,
        LX96Big508$Choice;,
        LX96Big508$Cue;,
        LX96Big508$Open;,
        LX96Big508$Frame;
    }
.end annotation


# static fields
.field private static final ABOUT:[Ljava/lang/String;

.field static final CAMERA:I = 0x2

.field static final CHOOSE:I = 0x1

.field static final DECIDE:I = 0x7d0

.field static final EACH:I = 0xfa0

.field static final FIRST:I = 0x2ee0

.field static final GCAM:I = 0x3

.field static final H35:I = 0x2fe0

.field static final H85:I = 0x3000

.field static final KEEP:Ljava/lang/String; = "x96big513"

.field private static final KEY:[Ljava/lang/String;

.field static final LIGHT:Ljava/lang/String; = "x96_200light510_off.txt"

.field private static final LIT:J = 0x59682f00L

.field static final MAKE:I = 0x15f90

.field static final MANY:Ljava/lang/String; = "x96_200more_on.txt"

.field static final MORE:I = 0x1388

.field static final OFF:Ljava/lang/String; = "x96_200mp508_off.txt"

.field static final RAWFIRST:I = 0x1388

.field static final RECIPE:[[I

.field static final REST:I = 0x61a8

.field static final ROOM35:[I

.field static final ROOM85:[I

.field static final SHUTTER:Ljava/lang/String; = "x96_200shutter511_off.txt"

.field static final THREE:Ljava/lang/String; = "x96_200frames511_off.txt"

.field private static final TOOK:Ljava/lang/String; = "the camera took the 200 MP frames"

.field private static final TOOKRAW:Ljava/lang/String; = "the camera took raw 200 MP frames"

.field private static final VAL:[I

.field private static final VIVO:[Ljava/lang/String;

.field static final W:I = 0x3fc0

.field private static final WRITE:Ljava/lang/String; = "a 200 MP frame was brought back to the planned light"

.field static final ZERO:Ljava/lang/String; = "x96_200merge0_on.txt"

.field private static volatile blue:D

.field private static volatile built:Landroid/hardware/camera2/CaptureRequest$Builder;

.field private static volatile count:I

.field private static volatile dead:Ljava/lang/Object;

.field private static volatile lit:[D

.field private static volatile middle:D

.field private static volatile mode:I

.field private static own:Landroid/os/Handler;

.field static volatile raw:Z

.field private static volatile recipe:I

.field private static volatile red:D

.field private static final rest:Ljava/lang/ThreadLocal;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/lang/ThreadLocal<",
            "[",
            "Ljava/lang/Object;",
            ">;"
        }
    .end annotation
.end field

.field private static volatile scale:I

.field private static volatile shot:LX96Big508$Shot;

.field private static volatile small35:Landroid/media/ImageReader;

.field private static volatile small85:Landroid/media/ImageReader;

.field private static volatile star:D

.field private static volatile starAt:J

.field private static volatile starLight:J

.field private static final told:Ljava/util/HashSet;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/HashSet<",
            "Ljava/lang/String;",
            ">;"
        }
    .end annotation
.end field

.field private static volatile way:I


# direct methods
.method static bridge synthetic -$$Nest$sfgetshot()LX96Big508$Shot;
    .locals 1

    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    return-object v0
.end method

.method static bridge synthetic -$$Nest$smburst(LX96Big508$Shot;)V
    .locals 0

    invoke-static {p0}, LX96Big508;->burst(LX96Big508$Shot;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smcue(LX96Big508$Shot;)V
    .locals 0

    invoke-static {p0}, LX96Big508;->cue(LX96Big508$Shot;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smonce(Ljava/lang/String;)V
    .locals 0

    invoke-static {p0}, LX96Big508;->once(Ljava/lang/String;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smrefill([S[S[S[SIIII)I
    .locals 0

    invoke-static/range {p0 .. p7}, LX96Big508;->refill([S[S[S[SIIII)I

    move-result p0

    return p0
.end method

.method static bridge synthetic -$$Nest$smrefused(Ljava/lang/String;)V
    .locals 0

    invoke-static {p0}, LX96Big508;->refused(Ljava/lang/String;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smrow([S[SII)I
    .locals 0

    invoke-static {p0, p1, p2, p3}, LX96Big508;->row([S[SII)I

    move-result p0

    return p0
.end method

.method static bridge synthetic -$$Nest$smtidy(LX96Big508$Shot;)V
    .locals 0

    invoke-static {p0}, LX96Big508;->tidy(LX96Big508$Shot;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smunraw(Ljava/lang/String;)V
    .locals 0

    invoke-static {p0}, LX96Big508;->unraw(Ljava/lang/String;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$smwatch(LX96Big508$Shot;)V
    .locals 0

    invoke-static {p0}, LX96Big508;->watch(LX96Big508$Shot;)V

    return-void
.end method

.method static constructor <clinit>()V
    .locals 18

    const/4 v0, 0x6

    const/4 v1, 0x3

    filled-new-array {v1, v0}, [I

    move-result-object v0

    filled-new-array {v1, v1}, [I

    move-result-object v2

    const/4 v3, 0x0

    filled-new-array {v3, v1}, [I

    move-result-object v1

    const/4 v4, 0x1

    filled-new-array {v3, v4}, [I

    move-result-object v3

    filled-new-array {v0, v2, v1, v3}, [[I

    move-result-object v0

    sput-object v0, LX96Big508;->RECIPE:[[I

    const/16 v0, 0x1068

    const/16 v1, 0x1388

    const/16 v2, 0x898

    const/16 v3, 0xa8c

    filled-new-array {v2, v3, v0, v1}, [I

    move-result-object v0

    sput-object v0, LX96Big508;->ROOM35:[I

    const/16 v0, 0x1130

    const/16 v1, 0x12c0

    const/16 v5, 0xfa0

    filled-new-array {v2, v3, v5, v0, v1}, [I

    move-result-object v0

    sput-object v0, LX96Big508;->ROOM85:[I

    new-instance v0, Ljava/util/HashSet;

    invoke-direct {v0}, Ljava/util/HashSet;-><init>()V

    sput-object v0, LX96Big508;->told:Ljava/util/HashSet;

    const-string v0, "vivo.control.scenery.subfunction"

    const-string v1, "vivo.control.session.uiSwitch_state"

    const-string v2, "vivo.control.ultra_highresolution"

    const-string v3, "vivo.control.is_ProRaw_on"

    const-string v5, "vivo.control.echo.mode"

    filled-new-array {v2, v3, v5, v0, v1}, [Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Big508;->KEY:[Ljava/lang/String;

    const/4 v0, 0x2

    const/4 v1, 0x5

    filled-new-array {v4, v0, v0, v1, v0}, [I

    move-result-object v0

    sput-object v0, LX96Big508;->VAL:[I

    const-wide/high16 v0, 0x4000000000000000L    # 2.0

    sput-wide v0, LX96Big508;->red:D

    const-wide v0, 0x3ff999999999999aL    # 1.6

    sput-wide v0, LX96Big508;->blue:D

    const-string v8, "vivo.control.ai_highresolution"

    const-string v9, "vivo.control.ultra_highresolution"

    const-string v2, "vivo.control.is_ProRaw_on"

    const-string v3, "vivo.control.echo.mode"

    const-string v4, "vivo.control.scenery.subfunction"

    const-string v5, "vivo.control.session.uiSwitch_state"

    const-string v6, "vivo.control.is_pro_mode"

    const-string v7, "com.vivo.current_ui_module"

    filled-new-array/range {v2 .. v9}, [Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Big508;->VIVO:[Ljava/lang/String;

    new-instance v0, Ljava/lang/ThreadLocal;

    invoke-direct {v0}, Ljava/lang/ThreadLocal;-><init>()V

    sput-object v0, LX96Big508;->rest:Ljava/lang/ThreadLocal;

    const-string v16, "too much gain"

    const-string v17, "input frame SNR"

    const-string v1, "Merge method"

    const-string v2, "Merge frame count"

    const-string v3, "Base frame index"

    const-string v4, "Base frame SNR"

    const-string v5, "Merged frame"

    const-string v6, " frames."

    const-string v7, "erge factor"

    const-string v8, "merge weight"

    const-string v9, "Bento"

    const-string v10, "Processor."

    const-string v11, "iscard"

    const-string v12, "Dropping"

    const-string v13, "ERROR"

    const-string v14, "erge failed"

    const-string v15, "TET ratio"

    filled-new-array/range {v1 .. v17}, [Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Big508;->ABOUT:[Ljava/lang/String;

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method static again()V
    .locals 4

    new-instance v0, Landroid/os/Handler;

    invoke-static {}, Landroid/os/Looper;->getMainLooper()Landroid/os/Looper;

    move-result-object v1

    invoke-direct {v0, v1}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    new-instance v1, LX96Big508$3;

    invoke-direct {v1}, LX96Big508$3;-><init>()V

    const-wide/16 v2, 0x12c

    invoke-virtual {v0, v1, v2, v3}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    return-void
.end method

.method private static against(Ljava/nio/ByteBuffer;IILandroid/hardware/camera2/TotalCaptureResult;)Ljava/lang/String;
    .locals 8

    :try_start_0
    sget-wide v0, LX96Big508;->middle:D

    sget-wide v2, LX96Big508;->starLight:J

    long-to-double v2, v2

    invoke-virtual {p0}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object p0

    sget-object v4, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    invoke-virtual {p0, v4}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object p0

    invoke-virtual {p0}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object p0

    div-int/lit8 p1, p1, 0x2

    const/16 v4, 0x3fc0

    const/16 v5, 0x7f8

    invoke-static {p0, p1, v4, p2, v5}, LX96Big508;->middle(Ljava/nio/ShortBuffer;IIII)D

    move-result-wide p0

    sget-object p2, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p3, p2}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p2

    check-cast p2, Ljava/lang/Long;

    invoke-virtual {p2}, Ljava/lang/Long;->longValue()J

    move-result-wide v4

    long-to-double v4, v4

    sget-object p2, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p3, p2}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p2

    check-cast p2, Ljava/lang/Integer;

    invoke-virtual {p2}, Ljava/lang/Integer;->intValue()I

    move-result p2

    int-to-double p2, p2

    mul-double/2addr v4, p2

    sget-object p2, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string p3, "; middle %.1f over black, viewfinder %.1f: %.2f x its light at the same shutter and ISO"

    invoke-static {p0, p1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v6

    invoke-static {v0, v1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v7

    div-double/2addr p0, v4

    div-double/2addr v0, v2

    div-double/2addr p0, v0

    invoke-static {p0, p1}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object p0

    filled-new-array {v6, v7, p0}, [Ljava/lang/Object;

    move-result-object p0

    invoke-static {p2, p3, p0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object p0

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string p2, "; "

    invoke-direct {p1, p2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method private static alone(LX96Big508$Shot;)V
    .locals 2

    iget-object v0, p0, LX96Big508$Shot;->cam:Ljava/lang/String;

    invoke-static {v0}, LX96Big508;->small(Ljava/lang/String;)Landroid/view/Surface;

    move-result-object v0

    if-eqz v0, :cond_0

    iget-object v1, p0, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    invoke-virtual {v1, v0}, Landroid/hardware/camera2/CaptureRequest$Builder;->removeTarget(Landroid/view/Surface;)V

    :cond_0
    const/4 v0, 0x0

    iput v0, p0, LX96Big508$Shot;->both:I

    invoke-static {p0}, LX96Big508;->list(LX96Big508$Shot;)Ljava/util/List;

    move-result-object v0

    iput-object v0, p0, LX96Big508$Shot;->l:Ljava/util/List;

    return-void
.end method

.method static any(Ljava/nio/ByteBuffer;IIII)Z
    .locals 4

    const/4 v0, 0x0

    move v1, v0

    :goto_0
    const/16 v2, 0xc8

    if-ge v1, v2, :cond_3

    mul-int/lit16 v2, v1, 0xa6f

    add-int/lit8 v2, v2, 0x25

    rem-int/lit16 v2, v2, 0x3fc0

    mul-int/lit16 v3, v1, 0x6fd

    add-int/lit8 v3, v3, 0xb

    rem-int/2addr v3, p2

    if-lez p3, :cond_0

    if-ge v2, p3, :cond_0

    if-ge v3, p4, :cond_0

    add-int/2addr v2, p3

    :cond_0
    if-nez p3, :cond_1

    rem-int/lit16 v2, v2, 0xfa0

    rem-int/lit16 v3, v3, 0xbb8

    :cond_1
    mul-int/2addr v3, p1

    mul-int/lit8 v2, v2, 0x2

    add-int/2addr v3, v2

    invoke-virtual {p0, v3}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v2

    if-eqz v2, :cond_2

    const/4 p0, 0x1

    return p0

    :cond_2
    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_3
    return v0
.end method

.method static bad(Landroid/media/Image;)Z
    .locals 25

    const-string v0, "; the camera says: black "

    const-string v1, "all "

    const-string v2, "picture "

    const/4 v3, 0x0

    if-eqz p0, :cond_19

    :try_start_0
    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->getWidth()I

    move-result v4

    const/16 v5, 0x3fc0

    if-ne v4, v5, :cond_19

    invoke-static {}, LX96Big508;->on()Z

    move-result v4

    if-nez v4, :cond_0

    goto/16 :goto_f

    :cond_0
    sget-object v8, LX96Big508;->shot:LX96Big508$Shot;

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->getTimestamp()J

    move-result-wide v4

    const/4 v11, 0x1

    if-eqz v8, :cond_17

    invoke-static {v8}, LX96Big508;->gone(LX96Big508$Shot;)Z

    move-result v6

    if-nez v6, :cond_17

    iget v6, v8, LX96Big508$Shot;->phase:I

    const/4 v7, 0x3

    if-ne v6, v7, :cond_1

    iget-boolean v6, v8, LX96Big508$Shot;->full:Z

    if-eqz v6, :cond_1

    goto/16 :goto_d

    :cond_1
    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->getPlanes()[Landroid/media/Image$Plane;

    move-result-object v6

    aget-object v6, v6, v3

    invoke-virtual {v6}, Landroid/media/Image$Plane;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v7

    invoke-virtual {v7}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v12

    sget-object v7, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    invoke-virtual {v12, v7}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    invoke-virtual {v6}, Landroid/media/Image$Plane;->getRowStride()I

    move-result v6

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->getHeight()I

    move-result v15

    const/16 v7, 0x1068

    const/16 v9, 0xc80

    invoke-static {v12, v6, v15, v7, v9}, LX96Big508;->any(Ljava/nio/ByteBuffer;IIII)Z

    move-result v20

    if-nez v20, :cond_3

    invoke-static {v12, v6, v15, v3, v3}, LX96Big508;->any(Ljava/nio/ByteBuffer;IIII)Z

    move-result v7

    if-eqz v7, :cond_2

    const-string v7, "12 MP in the corner"

    goto :goto_0

    :cond_2
    const-string v7, "empty"

    goto :goto_0

    :cond_3
    invoke-static {v12, v6, v15}, LX96Big508;->plain(Ljava/nio/ByteBuffer;II)Ljava/lang/String;

    move-result-object v7

    :goto_0
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v9

    iget-object v13, v8, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    instance-of v13, v13, LX96C;

    const/16 v21, 0x0

    if-eqz v13, :cond_4

    iget-object v13, v8, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    check-cast v13, LX96C;

    iget-object v13, v13, LX96C;->full153:Ljava/util/concurrent/ConcurrentHashMap;

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v4

    invoke-virtual {v13, v4}, Ljava/util/concurrent/ConcurrentHashMap;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    goto :goto_1

    :cond_4
    move-object/from16 v4, v21

    :goto_1
    instance-of v5, v4, Landroid/hardware/camera2/TotalCaptureResult;

    if-eqz v5, :cond_5

    check-cast v4, Landroid/hardware/camera2/TotalCaptureResult;

    goto :goto_2

    :cond_5
    move-object/from16 v4, v21

    :goto_2
    iput-wide v9, v8, LX96Big508$Shot;->last:J

    iget v5, v8, LX96Big508$Shot;->good:I

    iget v9, v8, LX96Big508$Shot;->bad:I

    add-int/2addr v5, v9

    add-int/2addr v5, v11

    iget-wide v9, v8, LX96Big508$Shot;->last:J

    iget-wide v13, v8, LX96Big508$Shot;->sent:J

    sub-long/2addr v9, v13

    invoke-virtual {v12}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v13
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const-string v22, ""

    const-string v14, ", "

    if-nez v4, :cond_6

    move/from16 v24, v11

    move-object/from16 v16, v12

    move/from16 v17, v15

    move-object/from16 v3, v22

    goto :goto_3

    :cond_6
    :try_start_1
    sget-object v3, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v3}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v3

    invoke-static {v3}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    move/from16 v24, v11

    sget-object v11, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v11}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v11

    invoke-static {v11}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v11

    move-object/from16 v16, v12

    invoke-static {v4}, LX96Big508;->seamless(Landroid/hardware/camera2/TotalCaptureResult;)Ljava/lang/String;

    move-result-object v12

    move/from16 v17, v15

    new-instance v15, Ljava/lang/StringBuilder;

    invoke-direct {v15, v14}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v15, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, " ns ISO "

    invoke-virtual {v15, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, ", sensor mode "

    invoke-virtual {v15, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    :goto_3
    new-instance v11, Ljava/lang/StringBuilder;

    invoke-direct {v11, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v11, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v14}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v9, v10}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v2, " ms after the burst: "

    invoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, "; row "

    invoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " bytes, "

    invoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v13}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " in all"

    invoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, LX96Big508;->say(Ljava/lang/String;)V

    if-eqz v20, :cond_a

    sget-boolean v2, LX96Big508;->raw:Z

    if-eqz v2, :cond_a

    move-object/from16 v5, v16

    move/from16 v15, v17

    sget-wide v16, LX96Big508;->red:D

    sget-wide v18, LX96Big508;->blue:D

    move-object v2, v14

    const/16 v14, 0x3fc0

    move-object v12, v5

    move v13, v6

    invoke-static/range {v12 .. v19}, LX96Cell513;->sort(Ljava/nio/ByteBuffer;IIIDD)Ljava/lang/String;

    move-result-object v3

    if-nez v3, :cond_7

    iget v0, v8, LX96Big508$Shot;->bad:I

    add-int/lit8 v0, v0, 0x1

    iput v0, v8, LX96Big508$Shot;->bad:I

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->close()V

    return v24

    :cond_7
    invoke-static {v5, v6, v15}, LX96Big508;->plain(Ljava/nio/ByteBuffer;II)Ljava/lang/String;

    move-result-object v7

    iget v9, v8, LX96Big508$Shot;->good:I

    if-gtz v9, :cond_9

    if-nez v4, :cond_8

    goto :goto_4

    :cond_8
    invoke-static {v5, v6, v15, v4}, LX96Big508;->against(Ljava/nio/ByteBuffer;IILandroid/hardware/camera2/TotalCaptureResult;)Ljava/lang/String;

    move-result-object v9

    goto :goto_5

    :cond_9
    :goto_4
    move-object/from16 v9, v22

    :goto_5
    new-instance v10, Ljava/lang/StringBuilder;

    invoke-direct {v10}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v10, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, ": "

    invoke-virtual {v10, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v9

    iput-wide v9, v8, LX96Big508$Shot;->last:J

    goto :goto_6

    :cond_a
    move-object v2, v14

    move-object/from16 v5, v16

    move/from16 v15, v17

    :goto_6
    if-eqz v20, :cond_e

    iget-wide v9, v8, LX96Big508$Shot;->light:D

    const-wide/high16 v11, 0x3ff0000000000000L    # 1.0

    cmpl-double v3, v9, v11

    if-lez v3, :cond_c

    if-eqz v4, :cond_b

    sget-object v3, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v3}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v3

    sget-object v7, LX96Big508;->lit:[D

    invoke-static {v3, v7}, LX96Big508;->lifted(Ljava/lang/Object;[D)Z

    move-result v3

    if-eqz v3, :cond_c

    :cond_b
    iget-wide v11, v8, LX96Big508$Shot;->light:D

    :cond_c
    move-wide v9, v11

    move v7, v15

    invoke-static/range {v5 .. v10}, LX96Big508;->bring(Ljava/nio/ByteBuffer;IILX96Big508$Shot;D)Ljava/lang/String;

    move-result-object v3

    move v15, v7

    if-nez v3, :cond_d

    iget v0, v8, LX96Big508$Shot;->bad:I

    add-int/lit8 v0, v0, 0x1

    iput v0, v8, LX96Big508$Shot;->bad:I

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->close()V

    return v24

    :cond_d
    invoke-virtual {v3}, Ljava/lang/String;->length()I

    move-result v7

    if-lez v7, :cond_e

    invoke-static {v3}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_e
    if-eqz v20, :cond_12

    iget v3, v8, LX96Big508$Shot;->good:I

    if-nez v3, :cond_12

    if-nez v4, :cond_f

    :goto_7
    move-object/from16 v3, v21

    goto :goto_8

    :cond_f
    sget-object v3, Landroid/hardware/camera2/CaptureResult;->SENSOR_NOISE_PROFILE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v3}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v3

    move-object/from16 v21, v3

    check-cast v21, [Landroid/util/Pair;

    goto :goto_7

    :goto_8
    invoke-static {v5, v6, v15, v8, v3}, LX96Big508;->light(Ljava/nio/ByteBuffer;IILX96Big508$Shot;[Landroid/util/Pair;)Ljava/lang/String;

    move-result-object v3

    if-nez v4, :cond_10

    :goto_9
    move-object/from16 v0, v22

    goto :goto_b

    :cond_10
    sget-object v5, Landroid/hardware/camera2/CaptureResult;->SENSOR_DYNAMIC_BLACK_LEVEL:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v5}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v5

    check-cast v5, [F

    invoke-static {v5}, Ljava/util/Arrays;->toString([F)Ljava/lang/String;

    move-result-object v5

    sget-object v6, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v6}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v6

    invoke-static {v6}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v6

    sget-object v7, Landroid/hardware/camera2/CaptureResult;->STATISTICS_LENS_SHADING_CORRECTION_MAP:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v7}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v7

    if-eqz v7, :cond_11

    move/from16 v7, v24

    goto :goto_a

    :cond_11
    const/4 v7, 0x0

    :goto_a
    sget-object v9, Landroid/hardware/camera2/CaptureResult;->CONTROL_POST_RAW_SENSITIVITY_BOOST:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v9}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v4

    invoke-static {v4}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v4

    new-instance v9, Ljava/lang/StringBuilder;

    invoke-direct {v9, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v9, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", lens shading "

    invoke-virtual {v9, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v7}, Ljava/lang/StringBuilder;->append(Z)Ljava/lang/StringBuilder;

    const-string v0, ", gain "

    invoke-virtual {v9, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v22

    goto :goto_9

    :goto_b
    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_12
    if-nez v20, :cond_13

    iget v0, v8, LX96Big508$Shot;->bad:I

    add-int/lit8 v0, v0, 0x1

    iput v0, v8, LX96Big508$Shot;->bad:I

    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->close()V

    return v24

    :cond_13
    iget v0, v8, LX96Big508$Shot;->good:I

    add-int/lit8 v0, v0, 0x1

    iput v0, v8, LX96Big508$Shot;->good:I

    move/from16 v2, v24

    if-ne v0, v2, :cond_15

    sget-boolean v0, LX96Big508;->raw:Z

    if-nez v0, :cond_15

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    const-string v2, "keys"

    iget v3, v8, LX96Big508$Shot;->both:I

    if-lez v3, :cond_14

    const/4 v3, 0x0

    goto :goto_c

    :cond_14
    const/4 v3, 0x1

    :goto_c
    invoke-interface {v0, v2, v3}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->apply()V

    :cond_15
    iget v0, v8, LX96Big508$Shot;->good:I

    iget v2, v8, LX96Big508$Shot;->want:I

    if-lt v0, v2, :cond_18

    const/4 v2, 0x1

    iput-boolean v2, v8, LX96Big508$Shot;->full:Z

    sget-boolean v0, LX96Big508;->raw:Z

    if-eqz v0, :cond_16

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    const-string v2, "raw"

    const/4 v3, 0x0

    invoke-interface {v0, v2, v3}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->apply()V

    :cond_16
    invoke-static {v8}, LX96Big508;->cue(LX96Big508$Shot;)V

    iget v0, v8, LX96Big508$Shot;->good:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v2

    iget-wide v4, v8, LX96Big508$Shot;->t0:J

    sub-long/2addr v2, v4

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " frame(s) are in after "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    goto :goto_e

    :cond_17
    :goto_d
    invoke-virtual/range {p0 .. p0}, Landroid/media/Image;->close()V

    const-string v0, "a 200 MP picture nobody waits for"

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    const/16 v24, 0x1

    return v24

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "picture: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_18
    :goto_e
    const/16 v23, 0x0

    return v23

    :cond_19
    :goto_f
    move/from16 v23, v3

    return v23
.end method

.method private static bento(Lcom/google/googlex/gcam/ShotParams;)Z
    .locals 4

    iget-wide v0, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    const-wide/16 v2, 0x1

    add-long/2addr v0, v2

    invoke-static {v0, v1, p0}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_cyclops_use_psl_for_base_frame_get(JLcom/google/googlex/gcam/ShotParams;)Z

    move-result p0

    return p0
.end method

.method static black(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;
    .locals 6

    instance-of p0, p1, [F

    if-eqz p0, :cond_5

    invoke-static {}, LX96Big508;->on()Z

    move-result p0

    if-nez p0, :cond_0

    goto :goto_3

    :cond_0
    move-object p0, p1

    check-cast p0, [F

    array-length v0, p0

    const/4 v1, 0x1

    const/4 v2, 0x0

    const/4 v3, 0x4

    if-lt v0, v3, :cond_1

    move v0, v1

    goto :goto_0

    :cond_1
    move v0, v2

    :goto_0
    move v4, v2

    :goto_1
    if-eqz v0, :cond_3

    if-ge v4, v3, :cond_3

    aget v0, p0, v4

    const/high16 v5, 0x42600000    # 56.0f

    cmpl-float v5, v0, v5

    if-lez v5, :cond_2

    const/high16 v5, 0x42900000    # 72.0f

    cmpg-float v0, v0, v5

    if-gez v0, :cond_2

    move v0, v1

    goto :goto_2

    :cond_2
    move v0, v2

    :goto_2
    add-int/lit8 v4, v4, 0x1

    goto :goto_1

    :cond_3
    if-eqz v0, :cond_4

    goto :goto_3

    :cond_4
    invoke-static {p0}, Ljava/util/Arrays;->toString([F)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string v0, "black: "

    invoke-direct {p1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ", GCam gets 64"

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->once(Ljava/lang/String;)V

    new-array p0, v3, [F

    fill-array-data p0, :array_0

    return-object p0

    :cond_5
    :goto_3
    return-object p1

    :array_0
    .array-data 4
        0x42800000    # 64.0f
        0x42800000    # 64.0f
        0x42800000    # 64.0f
        0x42800000    # 64.0f
    .end array-data
.end method

.method static brightest(Ljava/nio/ShortBuffer;IIIDD)D
    .locals 24

    move-object/from16 v0, p0

    move/from16 v1, p2

    move/from16 v2, p3

    new-array v3, v1, [S

    new-array v4, v1, [S

    const/16 v5, 0x81

    new-array v5, v5, [I

    const/16 v7, 0x10

    move v8, v7

    const/4 v9, 0x0

    :goto_0
    add-int/lit8 v10, v8, 0x1

    const v11, 0xffff

    if-ge v10, v2, :cond_1

    mul-int v10, v8, p1

    invoke-virtual {v0, v10}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v0, v3}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    const/4 v10, 0x0

    :goto_1
    if-ge v10, v1, :cond_0

    aget-short v12, v3, v10

    and-int/2addr v12, v11

    invoke-static {v9, v12}, Ljava/lang/Math;->max(II)I

    move-result v9

    add-int/lit8 v10, v10, 0x1

    goto :goto_1

    :cond_0
    add-int/lit8 v8, v8, 0x20

    goto :goto_0

    :cond_1
    const/16 v8, 0x1068

    if-le v9, v8, :cond_2

    const/16 v8, 0x3fff

    goto :goto_2

    :cond_2
    const/16 v8, 0x44c

    if-le v9, v8, :cond_3

    const/16 v8, 0xfff

    goto :goto_2

    :cond_3
    const/16 v8, 0x3ff

    :goto_2
    sput v8, LX96Big508;->scale:I

    int-to-double v8, v8

    const-wide/high16 v12, 0x4030000000000000L    # 16.0

    div-double v12, v8, v12

    const-wide/high16 v14, 0x3ff0000000000000L    # 1.0

    sub-double/2addr v8, v12

    div-double/2addr v14, v8

    const/4 v8, 0x0

    :goto_3
    add-int/lit8 v9, v7, 0x1

    const-wide/high16 v16, 0x4044000000000000L    # 40.0

    const-wide/high16 v18, 0x4022000000000000L    # 9.0

    if-ge v9, v2, :cond_8

    mul-int v10, v7, p1

    invoke-virtual {v0, v10}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v0, v3}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    mul-int v9, v9, p1

    invoke-virtual {v0, v9}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v0, v4}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    const/4 v9, 0x0

    :goto_4
    add-int/lit8 v10, v9, 0x3

    if-ge v10, v1, :cond_7

    aget-short v20, v3, v9

    and-int v6, v20, v11

    add-int/lit8 v20, v9, 0x2

    aget-short v21, v3, v20

    move/from16 v22, v11

    and-int v11, v21, v22

    invoke-static {v6, v11}, Ljava/lang/Math;->min(II)I

    move-result v6

    int-to-double v0, v6

    sub-double/2addr v0, v12

    mul-double/2addr v0, v14

    add-int/lit8 v6, v9, 0x1

    aget-short v11, v4, v6

    and-int v11, v11, v22

    aget-short v21, v4, v10

    and-int v2, v21, v22

    invoke-static {v11, v2}, Ljava/lang/Math;->min(II)I

    move-result v2

    move-object v11, v3

    int-to-double v2, v2

    sub-double/2addr v2, v12

    mul-double/2addr v2, v14

    aget-short v6, v11, v6

    and-int v6, v6, v22

    aget-short v21, v4, v9

    move-object/from16 v23, v4

    and-int v4, v21, v22

    invoke-static {v6, v4}, Ljava/lang/Math;->max(II)I

    move-result v4

    aget-short v6, v11, v10

    and-int v6, v6, v22

    aget-short v10, v23, v20

    and-int v10, v10, v22

    invoke-static {v6, v10}, Ljava/lang/Math;->max(II)I

    move-result v6

    invoke-static {v4, v6}, Ljava/lang/Math;->min(II)I

    move-result v4

    move-object v6, v5

    int-to-double v4, v4

    sub-double/2addr v4, v12

    mul-double/2addr v4, v14

    move-object/from16 v20, v6

    move v10, v7

    invoke-static {v0, v1, v2, v3}, Ljava/lang/Math;->max(DD)D

    move-result-wide v6

    invoke-static {v4, v5, v6, v7}, Ljava/lang/Math;->max(DD)D

    move-result-wide v4

    const-wide v6, 0x3fee147ae147ae14L    # 0.94

    cmpl-double v21, v4, v6

    if-lez v21, :cond_6

    cmpl-double v21, v0, v6

    if-lez v21, :cond_4

    move-wide/from16 v4, v18

    goto :goto_6

    :cond_4
    cmpl-double v6, v2, v6

    mul-double v0, v0, p4

    if-lez v6, :cond_5

    const-wide v2, 0x3ff2666666666666L    # 1.15

    mul-double/2addr v0, v2

    const-wide/high16 v2, 0x3ff8000000000000L    # 1.5

    invoke-static {v2, v3, v0, v1}, Ljava/lang/Math;->max(DD)D

    move-result-wide v0

    goto :goto_5

    :cond_5
    mul-double v2, v2, p6

    invoke-static {v0, v1, v2, v3}, Ljava/lang/Math;->max(DD)D

    move-result-wide v0

    invoke-static {v4, v5, v0, v1}, Ljava/lang/Math;->max(DD)D

    move-result-wide v0

    :goto_5
    move-wide v4, v0

    :cond_6
    :goto_6
    const-wide/high16 v0, 0x4060000000000000L    # 128.0

    mul-double v4, v4, v16

    invoke-static {v0, v1, v4, v5}, Ljava/lang/Math;->min(DD)D

    move-result-wide v0

    const-wide/16 v2, 0x0

    invoke-static {v2, v3, v0, v1}, Ljava/lang/Math;->max(DD)D

    move-result-wide v0

    double-to-int v0, v0

    aget v1, v20, v0

    add-int/lit8 v1, v1, 0x1

    aput v1, v20, v0

    add-int/lit8 v9, v9, 0x4

    add-int/lit8 v8, v8, 0x1

    move-object/from16 v0, p0

    move/from16 v1, p2

    move/from16 v2, p3

    move v7, v10

    move-object v3, v11

    move-object/from16 v5, v20

    move/from16 v11, v22

    move-object/from16 v4, v23

    goto/16 :goto_4

    :cond_7
    move-object/from16 v23, v4

    move-object/from16 v20, v5

    move v10, v7

    move/from16 v22, v11

    move-object v11, v3

    add-int/lit8 v7, v10, 0x10

    move-object/from16 v0, p0

    move/from16 v1, p2

    move/from16 v2, p3

    move/from16 v11, v22

    goto/16 :goto_3

    :cond_8
    move-object/from16 v20, v5

    const/16 v0, 0x80

    move v1, v0

    const/4 v6, 0x0

    :goto_7
    if-ltz v1, :cond_b

    aget v2, v20, v1

    add-int/2addr v6, v2

    int-to-long v2, v6

    const-wide/16 v4, 0x3e8

    mul-long/2addr v2, v4

    int-to-long v4, v8

    cmp-long v2, v2, v4

    if-lez v2, :cond_a

    if-ne v1, v0, :cond_9

    return-wide v18

    :cond_9
    add-int/lit8 v1, v1, 0x1

    int-to-double v0, v1

    div-double v0, v0, v16

    return-wide v0

    :cond_a
    add-int/lit8 v1, v1, -0x1

    goto :goto_7

    :cond_b
    return-wide v18
.end method

.method private static bring(Ljava/nio/ByteBuffer;IILX96Big508$Shot;D)Ljava/lang/String;
    .locals 25

    move-object/from16 v1, p3

    const-string v0, "written"

    const-string v2, ""

    const-wide/high16 v3, 0x3ff0000000000000L    # 1.0

    const/4 v5, 0x0

    const/4 v6, 0x0

    :try_start_0
    iget v7, v1, LX96Big508$Shot;->rim:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_3

    if-gez v7, :cond_0

    :try_start_1
    invoke-static/range {p0 .. p2}, LX96Big508;->rim(Ljava/nio/ByteBuffer;II)I

    move-result v7

    iput v7, v1, LX96Big508$Shot;->rim:I

    goto :goto_0

    :catchall_0
    move-exception v0

    move-object/from16 v16, v5

    move v13, v6

    move/from16 v17, v13

    goto/16 :goto_6

    :cond_0
    :goto_0
    cmpl-double v7, p4, v3

    if-nez v7, :cond_1

    iget v8, v1, LX96Big508$Shot;->rim:I
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    if-nez v8, :cond_1

    return-object v2

    :cond_1
    :try_start_2
    invoke-virtual/range {p0 .. p0}, Ljava/nio/ByteBuffer;->isReadOnly()Z

    move-result v8
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_3

    if-eqz v8, :cond_2

    :try_start_3
    sput-object v5, LX96Big508;->lit:[D

    iput-wide v3, v1, LX96Big508$Shot;->light:D

    iput v6, v1, LX96Big508$Shot;->rim:I

    const-string v0, "the frames cannot be written to: GCam is told their real light"
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    return-object v0

    :cond_2
    :try_start_4
    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v8

    invoke-interface {v8, v0, v6}, Landroid/content/SharedPreferences;->getBoolean(Ljava/lang/String;Z)Z

    move-result v9
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_3

    const-string v10, "open"

    if-nez v9, :cond_3

    :try_start_5
    invoke-interface {v8}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v11

    const-string v12, "a 200 MP frame was brought back to the planned light"

    invoke-interface {v11, v10, v12}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v11

    invoke-interface {v11}, Landroid/content/SharedPreferences$Editor;->commit()Z
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_0

    :cond_3
    :try_start_6
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v11
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_3

    const/4 v13, 0x1

    if-nez v7, :cond_4

    move-object v7, v5

    goto :goto_1

    :cond_4
    :try_start_7
    iget v7, v1, LX96Big508$Shot;->rim:I

    sget-wide v20, LX96Big508;->red:D

    sget-wide v22, LX96Big508;->blue:D

    invoke-static/range {p0 .. p2}, LX96Big508;->full(Ljava/nio/ByteBuffer;II)I

    move-result v24

    move-object/from16 v14, p0

    move/from16 v15, p1

    move/from16 v16, p2

    move-wide/from16 v17, p4

    move/from16 v19, v7

    invoke-static/range {v14 .. v24}, LX96Big508;->level(Ljava/nio/ByteBuffer;IIDIDDI)[J

    move-result-object v7

    :goto_1
    if-nez v7, :cond_5

    iget v14, v1, LX96Big508$Shot;->rim:I
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_2

    move-object/from16 v15, p0

    move-object/from16 v16, v5

    move/from16 v17, v6

    move/from16 v5, p1

    move/from16 v6, p2

    :try_start_8
    invoke-static {v15, v5, v6, v14}, LX96Big508;->fill(Ljava/nio/ByteBuffer;III)V

    goto :goto_2

    :cond_5
    move-object/from16 v16, v5

    move/from16 v17, v6

    :goto_2
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v5

    sub-long/2addr v5, v11

    if-nez v9, :cond_7

    invoke-interface {v8}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v8

    invoke-interface {v8, v0, v13}, Landroid/content/SharedPreferences$Editor;->putBoolean(Ljava/lang/String;Z)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    sget-boolean v8, LX96Big508;->raw:Z

    if-eqz v8, :cond_6

    const-string v8, "the camera took raw 200 MP frames"

    goto :goto_3

    :cond_6
    const-string v8, "the camera took the 200 MP frames"

    :goto_3
    invoke-interface {v0, v10, v8}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    :cond_7
    if-nez v7, :cond_8

    move-object v0, v2

    goto :goto_4

    :cond_8
    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v8, "%.2f x the planned light, brought back; brightest %d, green full in %d cells of 50 million; "

    invoke-static/range {p4 .. p5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v9

    aget-wide v10, v7, v13

    invoke-static {v10, v11}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v10

    aget-wide v11, v7, v17

    invoke-static {v11, v12}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v7

    filled-new-array {v9, v10, v7}, [Ljava/lang/Object;

    move-result-object v7

    invoke-static {v0, v8, v7}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    :goto_4
    iget v7, v1, LX96Big508$Shot;->rim:I

    iget v8, v1, LX96Big508$Shot;->rim:I

    if-lez v8, :cond_9

    const-string v8, " filled"

    goto :goto_5

    :cond_9
    move-object v8, v2

    :goto_5
    new-instance v9, Ljava/lang/StringBuilder;

    invoke-direct {v9}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v9, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v7}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " dark columns at the right edge"

    invoke-virtual {v9, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, "; "

    invoke-virtual {v9, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v5, v6}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v9, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0
    :try_end_8
    .catchall {:try_start_8 .. :try_end_8} :catchall_1

    return-object v0

    :catchall_1
    move-exception v0

    goto :goto_6

    :catchall_2
    move-exception v0

    move-object/from16 v16, v5

    move/from16 v17, v6

    goto :goto_6

    :catchall_3
    move-exception v0

    move-object/from16 v16, v5

    move/from16 v17, v6

    move/from16 v13, v17

    :goto_6
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v6, "frame not brought back: "

    invoke-direct {v5, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    if-eqz v13, :cond_a

    return-object v16

    :cond_a
    sput-object v16, LX96Big508;->lit:[D

    iput-wide v3, v1, LX96Big508$Shot;->light:D

    move/from16 v3, v17

    iput v3, v1, LX96Big508$Shot;->rim:I

    return-object v2
.end method

.method private static burst(LX96Big508$Shot;)V
    .locals 4
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    invoke-static {p0}, LX96Big508;->gone(LX96Big508$Shot;)Z

    move-result v0

    if-eqz v0, :cond_0

    return-void

    :cond_0
    const/4 v0, 0x2

    iput v0, p0, LX96Big508$Shot;->phase:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v0

    iput-wide v0, p0, LX96Big508$Shot;->sent:J

    iput-wide v0, p0, LX96Big508$Shot;->at:J

    const-wide/16 v0, 0x0

    iput-wide v0, p0, LX96Big508$Shot;->last:J

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v0

    const-string v1, "X96WD324"

    invoke-interface {v0, v1, v1}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    sget-boolean v1, LX96Big508;->raw:Z

    if-eqz v1, :cond_1

    const-string v1, "the camera took raw 200 MP frames"

    goto :goto_0

    :cond_1
    const-string v1, "the camera took the 200 MP frames"

    :goto_0
    const-string v2, "open"

    invoke-interface {v0, v2, v1}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    const-string v1, "recipe"

    iget v2, p0, LX96Big508$Shot;->recipe:I

    invoke-interface {v0, v1, v2}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    iget-object v0, p0, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0}, Landroid/hardware/camera2/CameraCaptureSession;->stopRepeating()V

    :try_start_0
    iget-object v0, p0, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    iget-object v1, p0, LX96Big508$Shot;->l:Ljava/util/List;

    new-instance v2, LX96Big508$Cue;

    invoke-direct {v2, p0}, LX96Big508$Cue;-><init>(LX96Big508$Shot;)V

    iget-object v3, p0, LX96Big508$Shot;->hd:Landroid/os/Handler;

    invoke-virtual {v0, v1, v2, v3}, Landroid/hardware/camera2/CameraCaptureSession;->captureBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I
    :try_end_0
    .catch Ljava/lang/IllegalArgumentException; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_1

    :catch_0
    move-exception v0

    iget v1, p0, LX96Big508$Shot;->both:I

    if-eqz v1, :cond_3

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "not with GCam\'s small stream: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {p0}, LX96Big508;->alone(LX96Big508$Shot;)V

    iget-object v0, p0, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    iget-object v1, p0, LX96Big508$Shot;->l:Ljava/util/List;

    new-instance v2, LX96Big508$Cue;

    invoke-direct {v2, p0}, LX96Big508$Cue;-><init>(LX96Big508$Shot;)V

    iget-object v3, p0, LX96Big508$Shot;->hd:Landroid/os/Handler;

    invoke-virtual {v0, v1, v2, v3}, Landroid/hardware/camera2/CameraCaptureSession;->captureBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    :goto_1
    iget-object v0, p0, LX96Big508$Shot;->l:Ljava/util/List;

    invoke-interface {v0}, Ljava/util/List;->size()I

    move-result v0

    iget p0, p0, LX96Big508$Shot;->both:I

    if-lez p0, :cond_2

    const-string p0, ", to both RAW streams"

    goto :goto_2

    :cond_2
    const-string p0, ", to the 200 MP stream only"

    :goto_2
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " still(s) sent"

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-void

    :cond_3
    throw v0
.end method

.method static busy()Z
    .locals 5

    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    if-nez v0, :cond_0

    invoke-static {}, LX96Big508;->press()V

    const/4 v0, 0x0

    return v0

    :cond_0
    iget v1, v0, LX96Big508$Shot;->phase:I

    const/4 v2, 0x3

    if-ne v1, v2, :cond_1

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iget-wide v3, v0, LX96Big508$Shot;->t0:J

    sub-long/2addr v1, v3

    const-wide/16 v3, 0x3e8

    div-long/2addr v1, v3

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v3, "The 200 MP photo before is still being made ("

    invoke-direct {v0, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " s)"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    goto :goto_0

    :cond_1
    iget-boolean v0, v0, LX96Big508$Shot;->cued:Z

    if-eqz v0, :cond_2

    const-string v0, "The 200 MP frames are still coming"

    goto :goto_0

    :cond_2
    const-string v0, "Hold still, the 200 MP frames are being taken"

    :goto_0
    invoke-static {v0}, LX96Big508;->tell(Ljava/lang/String;)V

    const/4 v0, 0x1

    return v0
.end method

.method private static calm(LX96Big508$Shot;)V
    .locals 19

    move-object/from16 v0, p0

    const-string v1, "shutter: as planned, "

    :try_start_0
    iget v2, v0, LX96Big508$Shot;->iso:I

    const/16 v3, 0x3c

    if-le v2, v3, :cond_7

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v2

    const-wide/32 v4, 0x59682f00

    cmp-long v2, v2, v4

    if-lez v2, :cond_7

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v2

    const-string v3, "X96MANUALNS"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-nez v2, :cond_7

    const-string v2, "x96_200shutter511_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_0

    goto/16 :goto_2

    :cond_0
    const-class v2, LX96Move490;

    const-string v3, "seen"

    invoke-static {v2, v3}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v2

    const/4 v3, 0x0

    invoke-virtual {v2, v3}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, [[F

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v4

    const-class v6, LX96Move490;

    const-string v7, "T0"

    invoke-static {v6, v7}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v6

    invoke-virtual {v6, v3}, Ljava/lang/reflect/Field;->getLong(Ljava/lang/Object;)J

    move-result-wide v6

    sub-long/2addr v4, v6

    invoke-static {v2, v4, v5}, LX96Move490;->scene([[FJ)[F

    move-result-object v2

    const/4 v3, 0x0

    aget v2, v2, v3

    const/4 v4, 0x0

    cmpl-float v5, v2, v4

    if-eqz v5, :cond_2

    cmpl-float v0, v2, v4

    if-lez v0, :cond_1

    const-string v0, "something moves"

    goto :goto_0

    :cond_1
    const-string v0, "not known if something moves"

    :goto_0
    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    return-void

    :cond_2
    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v2

    const-string v4, "X96VET"

    invoke-interface {v2, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    instance-of v4, v2, Ljava/lang/Long;

    const-wide v5, 0x416312d000000000L    # 1.0E7

    const-wide/16 v7, 0x0

    if-eqz v4, :cond_3

    check-cast v2, Ljava/lang/Long;

    invoke-virtual {v2}, Ljava/lang/Long;->longValue()J

    move-result-wide v9

    long-to-double v9, v9

    div-double/2addr v9, v5

    goto :goto_1

    :cond_3
    move-wide v9, v7

    :goto_1
    const-wide v11, 0x3ff3333333333333L    # 1.2

    mul-double/2addr v11, v9

    invoke-static {v11, v12}, Ljava/lang/Math;->rint(D)D

    move-result-wide v13

    const-wide v15, 0x3fe999999999999aL    # 0.8

    cmpl-double v2, v9, v15

    if-lez v2, :cond_4

    sub-double/2addr v11, v13

    invoke-static {v11, v12}, Ljava/lang/Math;->abs(D)D

    move-result-wide v11

    const-wide v15, 0x3f847ae147ae147bL    # 0.01

    cmpg-double v2, v11, v15

    if-gez v2, :cond_4

    const-wide/high16 v11, 0x4010000000000000L    # 4.0

    rem-double/2addr v13, v11

    cmpl-double v2, v13, v7

    if-eqz v2, :cond_4

    invoke-static {v9, v10}, Ljava/lang/Math;->rint(D)D

    move-result-wide v7

    sub-double/2addr v9, v7

    invoke-static {v9, v10}, Ljava/lang/Math;->abs(D)D

    move-result-wide v7

    cmpl-double v2, v7, v15

    if-lez v2, :cond_4

    const/4 v3, 0x1

    :cond_4
    iget-wide v7, v0, LX96Big508$Shot;->et:J

    iget v9, v0, LX96Big508$Shot;->iso:I

    if-eqz v3, :cond_5

    const-wide v5, 0x415fca0555555555L    # 8333333.333333333

    :cond_5
    move-wide v10, v5

    const-string v2, "5"

    iget-object v3, v0, LX96Big508$Shot;->cam:Ljava/lang/String;

    invoke-virtual {v2, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v12

    invoke-static/range {v7 .. v12}, LX96Big508;->steady(JIDZ)J

    move-result-wide v2

    iget-wide v4, v0, LX96Big508$Shot;->et:J

    cmp-long v4, v2, v4

    if-nez v4, :cond_6

    const-string v0, "shutter: as planned"

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    return-void

    :cond_6
    iget-wide v4, v0, LX96Big508$Shot;->et:J

    long-to-double v4, v4

    iget v6, v0, LX96Big508$Shot;->iso:I

    int-to-double v6, v6

    mul-double/2addr v4, v6

    long-to-double v6, v2

    div-double/2addr v4, v6

    invoke-static {v4, v5}, Ljava/lang/Math;->rint(D)D

    move-result-wide v4

    const-wide/high16 v8, 0x4049000000000000L    # 50.0

    invoke-static {v8, v9, v4, v5}, Ljava/lang/Math;->max(DD)D

    move-result-wide v4

    double-to-int v4, v4

    sget-object v5, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v8, "shutter: nothing moves, %.1f ms ISO %d in place of %.1f ms ISO %d, %.1f x the light; off: %s"

    const-wide v9, 0x412e848000000000L    # 1000000.0

    div-double v11, v6, v9

    invoke-static {v11, v12}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v13

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v14

    iget-wide v11, v0, LX96Big508$Shot;->et:J

    long-to-double v11, v11

    div-double/2addr v11, v9

    invoke-static {v11, v12}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v15

    iget v9, v0, LX96Big508$Shot;->iso:I

    invoke-static {v9}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v16

    iget-wide v9, v0, LX96Big508$Shot;->et:J

    long-to-double v9, v9

    div-double/2addr v6, v9

    invoke-static {v6, v7}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v17

    const-string v18, "x96_200shutter511_off.txt"

    filled-new-array/range {v13 .. v18}, [Ljava/lang/Object;

    move-result-object v6

    invoke-static {v5, v8, v6}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v5

    invoke-static {v5}, LX96Big508;->say(Ljava/lang/String;)V

    iput-wide v2, v0, LX96Big508$Shot;->et:J

    iput v4, v0, LX96Big508$Shot;->iso:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_7
    :goto_2
    return-void
.end method

.method static cam(Ljava/lang/Object;)Z
    .locals 1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_0

    const-string v0, "5"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_1

    :cond_0
    invoke-static {}, LX96Big508;->mode()Z

    move-result p0

    if-eqz p0, :cond_1

    const/4 p0, 0x1

    return p0

    :cond_1
    const/4 p0, 0x0

    return p0
.end method

.method static choose(LX96Big508$Shot;)V
    .locals 15
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    invoke-static {p0}, LX96Big508;->gone(LX96Big508$Shot;)Z

    move-result v0

    if-eqz v0, :cond_0

    return-void

    :cond_0
    const/4 v0, 0x1

    iput v0, p0, LX96Big508$Shot;->phase:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iput-wide v1, p0, LX96Big508$Shot;->at:J

    iget v1, p0, LX96Big508$Shot;->lines:I

    if-nez v1, :cond_1

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v1

    new-instance v2, LX96Big508$Step;

    const/4 v3, 0x2

    invoke-direct {v2, p0, v3}, LX96Big508$Step;-><init>(LX96Big508$Shot;I)V

    const-wide/16 v3, 0xc8

    invoke-virtual {v1, v2, v3, v4}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    :cond_1
    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v1

    const-string v2, "X96Y413"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, Landroid/media/ImageReader;

    if-nez v1, :cond_2

    const-string v0, "no YUV stream, no decision frame"

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {p0}, LX96Big508;->burst(LX96Big508$Shot;)V

    return-void

    :cond_2
    new-instance v2, LX96Big508$Drain;

    invoke-direct {v2}, LX96Big508$Drain;-><init>()V

    invoke-virtual {v2, v1}, LX96Big508$Drain;->onImageAvailable(Landroid/media/ImageReader;)V

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v3

    invoke-virtual {v1, v2, v3}, Landroid/media/ImageReader;->setOnImageAvailableListener(Landroid/media/ImageReader$OnImageAvailableListener;Landroid/os/Handler;)V

    iget-object v2, p0, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v2}, Landroid/hardware/camera2/CameraCaptureSession;->getDevice()Landroid/hardware/camera2/CameraDevice;

    move-result-object v2

    invoke-virtual {v2, v0}, Landroid/hardware/camera2/CameraDevice;->createCaptureRequest(I)Landroid/hardware/camera2/CaptureRequest$Builder;

    move-result-object v2

    const/4 v3, 0x0

    move v4, v3

    :goto_0
    sget-object v5, LX96Big508;->KEY:[Ljava/lang/String;

    array-length v6, v5

    if-ge v4, v6, :cond_3

    aget-object v5, v5, v4

    sget-object v6, LX96Big508;->VAL:[I

    aget v6, v6, v4

    invoke-static {v6}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v6

    invoke-static {v2, v5, v6}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    add-int/lit8 v4, v4, 0x1

    goto :goto_0

    :cond_3
    const-string v4, "vivo.control.is_pro_mode"

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    invoke-static {v2, v4, v5}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v4, "vivo.control.camera_scenery_pro"

    invoke-static {v0}, Ljava/lang/Byte;->valueOf(B)Ljava/lang/Byte;

    move-result-object v5

    invoke-static {v2, v4, v5}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const/16 v4, 0x4a

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    const-string v5, "com.vivo.current_ui_module"

    invoke-static {v2, v5, v4}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v4

    const-string v5, "X96VET"

    invoke-interface {v4, v5}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    instance-of v5, v4, Ljava/lang/Long;

    if-eqz v5, :cond_4

    check-cast v4, Ljava/lang/Long;

    invoke-virtual {v4}, Ljava/lang/Long;->longValue()J

    move-result-wide v4

    goto :goto_1

    :cond_4
    const-wide/32 v4, 0x1fca055

    :goto_1
    const/16 v6, 0x32

    const/4 v7, 0x0

    :try_start_0
    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object v8

    const-string v9, "camera"

    invoke-virtual {v8, v9}, Landroid/app/Application;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;

    move-result-object v8

    check-cast v8, Landroid/hardware/camera2/CameraManager;

    iget-object v9, p0, LX96Big508$Shot;->cam:Ljava/lang/String;

    invoke-virtual {v8, v9}, Landroid/hardware/camera2/CameraManager;->getCameraCharacteristics(Ljava/lang/String;)Landroid/hardware/camera2/CameraCharacteristics;

    move-result-object v8

    sget-object v9, Landroid/hardware/camera2/CameraCharacteristics;->SENSOR_INFO_SENSITIVITY_RANGE:Landroid/hardware/camera2/CameraCharacteristics$Key;

    invoke-virtual {v8, v9}, Landroid/hardware/camera2/CameraCharacteristics;->get(Landroid/hardware/camera2/CameraCharacteristics$Key;)Ljava/lang/Object;

    move-result-object v9

    check-cast v9, Landroid/util/Range;

    if-eqz v9, :cond_5

    invoke-virtual {v9}, Landroid/util/Range;->getLower()Ljava/lang/Comparable;

    move-result-object v9

    check-cast v9, Ljava/lang/Integer;

    invoke-virtual {v9}, Ljava/lang/Integer;->intValue()I

    move-result v6

    :cond_5
    sget-object v9, Landroid/hardware/camera2/CameraCharacteristics;->CONTROL_AE_AVAILABLE_TARGET_FPS_RANGES:Landroid/hardware/camera2/CameraCharacteristics$Key;

    invoke-virtual {v8, v9}, Landroid/hardware/camera2/CameraCharacteristics;->get(Landroid/hardware/camera2/CameraCharacteristics$Key;)Ljava/lang/Object;

    move-result-object v8

    check-cast v8, [Landroid/util/Range;

    array-length v9, v8

    move v10, v3

    :goto_2
    if-ge v10, v9, :cond_8

    aget-object v11, v8, v10

    if-eqz v7, :cond_6

    invoke-virtual {v11}, Landroid/util/Range;->getUpper()Ljava/lang/Comparable;

    move-result-object v12

    check-cast v12, Ljava/lang/Integer;

    invoke-virtual {v12}, Ljava/lang/Integer;->intValue()I

    move-result v12

    invoke-virtual {v11}, Landroid/util/Range;->getLower()Ljava/lang/Comparable;

    move-result-object v13

    check-cast v13, Ljava/lang/Integer;

    invoke-virtual {v13}, Ljava/lang/Integer;->intValue()I

    move-result v13

    sub-int/2addr v12, v13

    invoke-virtual {v7}, Landroid/util/Range;->getUpper()Ljava/lang/Comparable;

    move-result-object v13

    check-cast v13, Ljava/lang/Integer;

    invoke-virtual {v13}, Ljava/lang/Integer;->intValue()I

    move-result v13

    invoke-virtual {v7}, Landroid/util/Range;->getLower()Ljava/lang/Comparable;

    move-result-object v14

    check-cast v14, Ljava/lang/Integer;

    invoke-virtual {v14}, Ljava/lang/Integer;->intValue()I

    move-result v14
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    sub-int/2addr v13, v14

    if-le v12, v13, :cond_7

    :cond_6
    move-object v7, v11

    :cond_7
    add-int/lit8 v10, v10, 0x1

    goto :goto_2

    :catchall_0
    move-exception v8

    invoke-static {v8}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v8

    new-instance v9, Ljava/lang/StringBuilder;

    const-string v10, "what the camera can do: "

    invoke-direct {v9, v10}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v9, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v8

    invoke-static {v8}, LX96Big508;->once(Ljava/lang/String;)V

    :cond_8
    sget-object v8, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    invoke-virtual {v2, v8, v3}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-static {v6}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v8

    invoke-virtual {v2, v3, v8}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    const-wide/32 v8, 0x5f5e100

    invoke-static {v4, v5, v8, v9}, Ljava/lang/Math;->min(JJ)J

    move-result-wide v8

    const-wide/32 v10, 0x186a0

    invoke-static {v10, v11, v8, v9}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v8

    invoke-static {v8, v9}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v8

    invoke-virtual {v2, v3, v8}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    if-eqz v7, :cond_9

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_TARGET_FPS_RANGE:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v2, v3, v7}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    :cond_9
    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    iget-object v8, p0, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    invoke-static {v3, v8, v2}, LX96Big508;->copy(Landroid/hardware/camera2/CaptureRequest$Key;Landroid/hardware/camera2/CaptureRequest$Builder;Landroid/hardware/camera2/CaptureRequest$Builder;)V

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->LENS_FOCUS_DISTANCE:Landroid/hardware/camera2/CaptureRequest$Key;

    iget-object v8, p0, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    invoke-static {v3, v8, v2}, LX96Big508;->copy(Landroid/hardware/camera2/CaptureRequest$Key;Landroid/hardware/camera2/CaptureRequest$Builder;Landroid/hardware/camera2/CaptureRequest$Builder;)V

    sget-object v3, Landroid/hardware/camera2/CaptureRequest;->LENS_OPTICAL_STABILIZATION_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    iget-object v8, p0, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    invoke-static {v3, v8, v2}, LX96Big508;->copy(Landroid/hardware/camera2/CaptureRequest$Key;Landroid/hardware/camera2/CaptureRequest$Builder;Landroid/hardware/camera2/CaptureRequest$Builder;)V

    invoke-virtual {v1}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object v1

    invoke-virtual {v2, v1}, Landroid/hardware/camera2/CaptureRequest$Builder;->addTarget(Landroid/view/Surface;)V

    iget-object v1, p0, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v2}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v2

    new-instance v3, LX96Big508$Choice;

    invoke-direct {v3, p0}, LX96Big508$Choice;-><init>(LX96Big508$Shot;)V

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v8

    invoke-virtual {v1, v2, v3, v8}, Landroid/hardware/camera2/CameraCaptureSession;->setRepeatingRequest(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v1

    new-instance v2, LX96Big508$Step;

    invoke-direct {v2, p0, v0}, LX96Big508$Step;-><init>(LX96Big508$Shot;I)V

    const-wide/16 v8, 0x7d0

    invoke-virtual {v1, v2, v8, v9}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    invoke-static {v7}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "decision frame asked for: ISO "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, ", "

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ns, pictures per second "

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-void
.end method

.method static choose(IIJZZ)[I
    .locals 5

    sget-object v0, LX96Big508;->RECIPE:[[I

    aget-object v0, v0, p0

    const/4 v1, 0x0

    aget v2, v0, v1

    const/4 v3, 0x1

    aget v0, v0, v3

    invoke-static {v2, v0, p2, p3, p4}, LX96Big508;->frames(IIJZ)I

    move-result v0

    if-ne p0, v3, :cond_2

    const/4 v2, 0x2

    if-ge v0, v2, :cond_2

    :goto_0
    sget-object v0, LX96Big508;->RECIPE:[[I

    array-length v4, v0

    if-ge v2, v4, :cond_1

    shr-int v4, p1, v2

    and-int/2addr v4, v3

    if-nez v4, :cond_0

    move p0, v2

    goto :goto_1

    :cond_0
    add-int/lit8 v2, v2, 0x1

    goto :goto_0

    :cond_1
    :goto_1
    aget-object v0, v0, p0

    aget v2, v0, v1

    aget v0, v0, v3

    invoke-static {v2, v0, p2, p3, p4}, LX96Big508;->frames(IIJZ)I

    move-result v0

    :cond_2
    sget-object v2, LX96Big508;->RECIPE:[[I

    aget-object v2, v2, v1

    aget v2, v2, v3

    const/4 v4, 0x3

    invoke-static {v4, v2, p2, p3, p4}, LX96Big508;->frames(IIJZ)I

    move-result p2

    if-ne p0, v3, :cond_3

    if-eqz p5, :cond_3

    if-le p2, v0, :cond_3

    and-int/2addr p1, v3

    if-nez p1, :cond_3

    move v0, p2

    goto :goto_2

    :cond_3
    move v1, p0

    :goto_2
    filled-new-array {v1, v0}, [I

    move-result-object p0

    return-object p0
.end method

.method static chosen(I)V
    .locals 2

    if-nez p0, :cond_0

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object p0

    invoke-interface {p0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "bad"

    const/4 v1, 0x0

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "starts"

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "errors"

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "keys"

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "raw"

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "dim"

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putBoolean(Ljava/lang/String;Z)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "why"

    const-string v1, ""

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "open"

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    invoke-interface {p0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    :cond_0
    return-void
.end method

.method private static copy(Landroid/hardware/camera2/CaptureRequest$Key;Landroid/hardware/camera2/CaptureRequest$Builder;Landroid/hardware/camera2/CaptureRequest$Builder;)V
    .locals 0
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "<T:",
            "Ljava/lang/Object;",
            ">(",
            "Landroid/hardware/camera2/CaptureRequest$Key<",
            "TT;>;",
            "Landroid/hardware/camera2/CaptureRequest$Builder;",
            "Landroid/hardware/camera2/CaptureRequest$Builder;",
            ")V"
        }
    .end annotation

    :try_start_0
    invoke-virtual {p1, p0}, Landroid/hardware/camera2/CaptureRequest$Builder;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object p1

    if-eqz p1, :cond_0

    invoke-virtual {p2, p0, p1}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string p2, "copy: "

    invoke-direct {p1, p2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->once(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method private static cue(LX96Big508$Shot;)V
    .locals 3

    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    if-ne v0, p0, :cond_3

    iget-boolean v0, p0, LX96Big508$Shot;->cued:Z

    if-eqz v0, :cond_0

    goto :goto_2

    :cond_0
    const/4 v0, 0x1

    iput-boolean v0, p0, LX96Big508$Shot;->cued:Z

    iget v0, p0, LX96Big508$Shot;->want:I

    sget-boolean v1, LX96Big508;->raw:Z

    if-eqz v1, :cond_1

    iget p0, p0, LX96Big508$Shot;->want:I

    mul-int/lit8 p0, p0, 0x2

    add-int/lit8 p0, p0, 0x8

    goto :goto_1

    :cond_1
    const-string v1, "5"

    iget-object v2, p0, LX96Big508$Shot;->cam:Ljava/lang/String;

    invoke-virtual {v1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    if-eqz v1, :cond_2

    iget p0, p0, LX96Big508$Shot;->want:I

    mul-int/lit8 p0, p0, 0x2

    goto :goto_0

    :cond_2
    iget p0, p0, LX96Big508$Shot;->want:I

    mul-int/lit8 p0, p0, 0x4

    :goto_0
    add-int/lit8 p0, p0, 0xa

    :goto_1
    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "Captured, you can move the phone. The 200 MP photo ("

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " frames) is ready in about "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " s, please stay in the app"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->tell(Ljava/lang/String;)V

    :cond_3
    :goto_2
    return-void
.end method

.method static cut([BLjava/lang/Object;)[B
    .locals 5

    :try_start_0
    sget-object v0, LX96Big508;->rest:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->remove()V

    if-eqz p0, :cond_5

    array-length v0, p0

    const v1, 0x2625a00

    if-lt v0, v1, :cond_5

    if-nez p1, :cond_0

    goto :goto_3

    :cond_0
    const/4 p1, 0x2

    move v0, p1

    :goto_0
    const v1, 0x3d0900

    const/16 v2, 0xda

    const/16 v3, 0xff

    if-ge v0, v1, :cond_2

    aget-byte v1, p0, v0

    and-int/2addr v1, v3

    if-ne v1, v3, :cond_2

    add-int/lit8 v1, v0, 0x1

    aget-byte v1, p0, v1

    and-int/lit16 v4, v1, 0xff

    if-eq v4, v2, :cond_2

    and-int/lit16 v1, v1, 0xff

    if-ne v1, v3, :cond_1

    const/4 v1, 0x1

    goto :goto_1

    :cond_1
    add-int/lit8 v1, v0, 0x2

    aget-byte v1, p0, v1

    and-int/2addr v1, v3

    shl-int/lit8 v1, v1, 0x8

    add-int/lit8 v2, v0, 0x3

    aget-byte v2, p0, v2

    and-int/2addr v2, v3

    or-int/2addr v1, v2

    add-int/2addr v1, p1

    :goto_1
    add-int/2addr v0, v1

    goto :goto_0

    :cond_2
    aget-byte p1, p0, v0

    and-int/2addr p1, v3

    if-ne p1, v3, :cond_4

    add-int/lit8 p1, v0, 0x1

    aget-byte p1, p0, p1

    and-int/2addr p1, v3

    if-eq p1, v2, :cond_3

    goto :goto_2

    :cond_3
    add-int/lit16 v0, v0, 0x1000

    sget-object p1, LX96Big508;->rest:Ljava/lang/ThreadLocal;

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    filled-new-array {p0, v1}, [Ljava/lang/Object;

    move-result-object v1

    invoke-virtual {p1, v1}, Ljava/lang/ThreadLocal;->set(Ljava/lang/Object;)V

    invoke-static {p0, v0}, Ljava/util/Arrays;->copyOf([BI)[B

    move-result-object p0

    return-object p0

    :cond_4
    :goto_2
    array-length p1, p0

    shr-int/lit8 p1, p1, 0x14

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    const-string v2, "a JPEG of "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, " MB saved the usual way, its head ends in a strange way at "

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_5
    :goto_3
    return-object p0

    :catchall_0
    move-exception p1

    sget-object v0, LX96Big508;->rest:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->remove()V

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "cut: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, LX96Big508;->once(Ljava/lang/String;)V

    return-object p0
.end method

.method private static declared-synchronized decide()Z
    .locals 21

    const-string v0, ", start "

    const-string v1, "frames put in order by vivo"

    const-string v2, ", raw ones failed "

    const-string v3, "200 MP test is off: "

    const-string v4, "off: "

    const-string v5, "the app ended while "

    const-string v6, "off: "

    const-class v7, LX96Big508;

    monitor-enter v7

    :try_start_0
    sget v8, LX96Big508;->mode:I

    const/4 v9, 0x1

    const/4 v10, 0x0

    if-eqz v8, :cond_1

    sget v0, LX96Big508;->mode:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_5

    if-lez v0, :cond_0

    goto :goto_0

    :cond_0
    move v9, v10

    :goto_0
    monitor-exit v7

    return v9

    :cond_1
    :try_start_1
    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object v8
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_5

    if-nez v8, :cond_2

    monitor-exit v7

    return v10

    :cond_2
    :try_start_2
    invoke-static {}, Lacquire;->on()Z

    move-result v12
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_4

    if-eqz v12, :cond_14

    :try_start_3
    const-string v12, "0"

    const-string v13, "quick_save"

    invoke-static {v13}, Lmod/Fix/Pref;->MenuValueString(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v13

    invoke-virtual {v12, v13}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v12

    if-eqz v12, :cond_14

    const-string v12, "x96_200mp508_off.txt"

    invoke-static {v12}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v12

    if-eqz v12, :cond_3

    goto/16 :goto_d

    :cond_3
    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v12

    const-string v13, "bad"

    invoke-interface {v12, v13, v10}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v13

    const-string v14, "starts"

    invoke-interface {v12, v14, v10}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v14

    add-int/2addr v14, v9

    const-string v15, "open"
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_2

    const/16 v16, -0x1

    :try_start_4
    const-string v11, ""

    invoke-interface {v12, v15, v11}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v11

    const-string v15, "why"

    const-string v10, ""

    invoke-interface {v12, v15, v10}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v10

    invoke-virtual {v10}, Ljava/lang/String;->length()I

    move-result v15
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_3

    if-nez v15, :cond_a

    :try_start_5
    invoke-virtual {v11}, Ljava/lang/String;->length()I

    move-result v15

    if-lez v15, :cond_a

    invoke-static {v8}, LX96Big508;->ended(Landroid/app/Application;)I

    move-result v8

    const-string v15, "the camera took raw 200 MP frames"

    invoke-virtual {v11, v15}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v15

    const/4 v9, 0x1

    if-eq v8, v9, :cond_5

    const/16 v9, 0xa

    if-eq v8, v9, :cond_5

    const/16 v9, 0xb

    if-ne v8, v9, :cond_4

    goto :goto_1

    :cond_4
    const/16 v19, 0x0

    goto :goto_2

    :cond_5
    :goto_1
    const/16 v19, 0x1

    :goto_2
    const/4 v9, 0x2

    if-eq v8, v9, :cond_7

    const/4 v9, 0x3

    if-ne v8, v9, :cond_6

    goto :goto_3

    :cond_6
    const/4 v9, 0x0

    goto :goto_4

    :cond_7
    :goto_3
    const/4 v9, 0x1

    :goto_4
    move-object/from16 v20, v10

    new-instance v10, Ljava/lang/StringBuilder;

    invoke-direct {v10, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v10, v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v5, ", reason "

    invoke-virtual {v10, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v5, " (2, 3 memory, 4, 5 crash, 6 hanging, 1, 10, 11 closed)"

    invoke-virtual {v10, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v10}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    invoke-static {v5}, LX96Big508;->say(Ljava/lang/String;)V

    if-nez v19, :cond_8

    const-string v5, "a 200 MP frame was brought back to the planned light"

    invoke-virtual {v11, v5}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v5

    if-eqz v5, :cond_8

    invoke-interface {v12}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    const-string v8, "dim"

    const/4 v9, 0x1

    invoke-interface {v5, v8, v9}, Landroid/content/SharedPreferences$Editor;->putBoolean(Ljava/lang/String;Z)Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    invoke-interface {v5}, Landroid/content/SharedPreferences$Editor;->commit()Z

    const-string v5, "no more light for the frames from now on"

    invoke-static {v5}, LX96Big508;->say(Ljava/lang/String;)V

    goto :goto_5

    :cond_8
    if-nez v19, :cond_9

    if-eqz v15, :cond_9

    if-nez v9, :cond_9

    invoke-interface {v12}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    const-string v8, "raw"

    const-string v9, "raw"

    const/4 v10, 0x0

    invoke-interface {v12, v9, v10}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v9

    const/16 v18, 0x1

    add-int/lit8 v9, v9, 0x1

    invoke-interface {v5, v8, v9}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    invoke-interface {v5}, Landroid/content/SharedPreferences$Editor;->commit()Z

    goto :goto_5

    :cond_9
    if-nez v19, :cond_b

    const-string v5, "recipe"

    const/4 v10, 0x0

    invoke-interface {v12, v5, v10}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v5

    invoke-static {v13, v5, v9}, LX96Big508;->tried(IIZ)I

    move-result v13

    goto :goto_5

    :cond_a
    move-object/from16 v20, v10

    :cond_b
    :goto_5
    invoke-virtual/range {v20 .. v20}, Ljava/lang/String;->length()I

    move-result v5

    if-nez v5, :cond_c

    const/4 v9, 0x3

    if-le v14, v9, :cond_c

    const-string v10, "the app ended 3 times right after its start"

    goto :goto_6

    :cond_c
    move-object/from16 v10, v20

    :goto_6
    const-string v5, "x96_200merge0_on.txt"

    invoke-static {v5}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v5

    invoke-static {v13, v5}, LX96Big508;->pick(IZ)I

    move-result v5

    sput v5, LX96Big508;->recipe:I

    invoke-virtual {v10}, Ljava/lang/String;->length()I

    move-result v5

    if-nez v5, :cond_d

    sget v5, LX96Big508;->recipe:I

    if-gez v5, :cond_d

    const-string v10, "every way to merge was tried"

    :cond_d
    sget v5, LX96Big508;->recipe:I
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_1

    const/4 v9, 0x1

    :try_start_6
    invoke-static {v5, v9}, Ljava/lang/Math;->max(II)I

    move-result v5
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_3

    :try_start_7
    sput v5, LX96Big508;->way:I

    invoke-interface {v12}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    const-string v8, "bad"

    invoke-interface {v5, v8, v13}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    const-string v8, "starts"

    invoke-interface {v5, v8, v14}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    const-string v8, "recipe"

    sget v9, LX96Big508;->way:I

    invoke-interface {v5, v8, v9}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    const-string v8, "open"

    const-string v9, ""

    invoke-interface {v5, v8, v9}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    const-string v8, "why"

    invoke-interface {v5, v8, v10}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v5

    invoke-interface {v5}, Landroid/content/SharedPreferences$Editor;->commit()Z

    invoke-virtual {v10}, Ljava/lang/String;->length()I

    move-result v5

    if-lez v5, :cond_e

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, ". ER is the normal 50 MP ER. Choose ER again in the menu to start over."

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->tell(Ljava/lang/String;)V

    sput v16, LX96Big508;->mode:I
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_1

    monitor-exit v7

    :goto_7
    const/16 v17, 0x0

    return v17

    :cond_e
    :try_start_8
    const-string v3, "x96_200raw513_off.txt"

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-nez v3, :cond_f

    const-string v3, "raw"

    const/4 v10, 0x0

    invoke-interface {v12, v3, v10}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v3

    const/4 v9, 0x2

    if-ge v3, v9, :cond_f

    invoke-static {}, LX96Cell513;->lib()Z

    move-result v3

    if-eqz v3, :cond_f

    const/4 v3, 0x1

    goto :goto_8

    :cond_f
    const/4 v3, 0x0

    :goto_8
    sput-boolean v3, LX96Big508;->raw:Z

    sget-boolean v3, LX96Big508;->raw:Z

    if-eqz v3, :cond_10

    const-string v1, "raw frames, put in order here (off: x96_200raw513_off.txt); "

    goto :goto_a

    :cond_10
    const-string v3, "x96_200raw513_off.txt"

    invoke-static {v3}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v3

    if-eqz v3, :cond_11

    const-string v2, ""

    goto :goto_9

    :cond_11
    const-string v3, "raw"

    const/4 v10, 0x0

    invoke-interface {v12, v3, v10}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v3

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " times"

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    :goto_9
    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, "; "

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    :goto_a
    sget-object v2, LX96Big508;->RECIPE:[[I

    sget v3, LX96Big508;->recipe:I

    aget-object v3, v2, v3

    const/4 v10, 0x0

    aget v3, v3, v10

    sget v4, LX96Big508;->recipe:I

    aget-object v2, v2, v4
    :try_end_8
    .catchall {:try_start_8 .. :try_end_8} :catchall_1

    const/16 v18, 0x1

    :try_start_9
    aget v2, v2, v18
    :try_end_9
    .catchall {:try_start_9 .. :try_end_9} :catchall_0

    :try_start_a
    const-string v4, "keys"

    invoke-interface {v12, v4, v10}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v4

    if-nez v4, :cond_12

    const-string v4, "to both RAW streams"

    goto :goto_b

    :cond_12
    const-string v4, "to the 200 MP stream only"
    :try_end_a
    .catchall {:try_start_a .. :try_end_a} :catchall_1

    :goto_b
    const/4 v9, 0x1

    if-le v14, v9, :cond_13

    :try_start_b
    new-instance v5, Ljava/lang/StringBuilder;

    invoke-direct {v5, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v14}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    goto :goto_c

    :cond_13
    const-string v0, ""

    :goto_c
    new-instance v5, Ljava/lang/StringBuilder;

    invoke-direct {v5}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v5, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, "on: 35 and 85 mm, merge "

    invoke-virtual {v5, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, ", "

    invoke-virtual {v5, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " frame(s), stills "

    invoke-virtual {v5, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, ", given up so far "

    invoke-virtual {v5, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v13}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, "; off: x96_200mp508_off.txt"

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    move v11, v9

    const/16 v17, 0x0

    goto :goto_10

    :catchall_0
    move-exception v0

    move/from16 v9, v18

    goto :goto_e

    :catchall_1
    move-exception v0

    const/4 v9, 0x1

    goto :goto_e

    :catchall_2
    move-exception v0

    const/16 v16, -0x1

    goto :goto_e

    :cond_14
    :goto_d
    const/16 v16, -0x1

    sput v16, LX96Big508;->mode:I
    :try_end_b
    .catchall {:try_start_b .. :try_end_b} :catchall_3

    monitor-exit v7

    goto/16 :goto_7

    :catchall_3
    move-exception v0

    :goto_e
    const/16 v17, 0x0

    goto :goto_f

    :catchall_4
    move-exception v0

    move/from16 v17, v10

    const/16 v16, -0x1

    :goto_f
    :try_start_c
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    move/from16 v11, v16

    :goto_10
    sput v11, LX96Big508;->mode:I
    :try_end_c
    .catchall {:try_start_c .. :try_end_c} :catchall_5

    if-lez v11, :cond_15

    goto :goto_11

    :cond_15
    move/from16 v9, v17

    :goto_11
    monitor-exit v7

    return v9

    :catchall_5
    move-exception v0

    :try_start_d
    monitor-exit v7
    :try_end_d
    .catchall {:try_start_d .. :try_end_d} :catchall_5

    throw v0
.end method

.method private static ended(Landroid/app/Application;)I
    .locals 3

    const-string v0, "activity"

    invoke-virtual {p0, v0}, Landroid/app/Application;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Landroid/app/ActivityManager;

    invoke-virtual {p0}, Landroid/app/Application;->getPackageName()Ljava/lang/String;

    move-result-object p0

    const/4 v1, 0x1

    const/4 v2, 0x0

    invoke-virtual {v0, p0, v2, v1}, Landroid/app/ActivityManager;->getHistoricalProcessExitReasons(Ljava/lang/String;II)Ljava/util/List;

    move-result-object p0

    invoke-interface {p0}, Ljava/util/List;->isEmpty()Z

    move-result v0

    if-eqz v0, :cond_0

    return v2

    :cond_0
    invoke-interface {p0, v2}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object p0

    check-cast p0, Landroid/app/ApplicationExitInfo;

    invoke-virtual {p0}, Landroid/app/ApplicationExitInfo;->getReason()I

    move-result p0

    return p0
.end method

.method static enhanced(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 2

    instance-of v0, p0, Ljava/lang/Integer;

    if-eqz v0, :cond_0

    invoke-static {}, LX96Big508;->on()Z

    move-result v0

    if-eqz v0, :cond_0

    invoke-static {}, Lacquire;->he()Z

    move-result v0

    if-eqz v0, :cond_0

    check-cast p0, Ljava/lang/Integer;

    invoke-virtual {p0}, Ljava/lang/Integer;->intValue()I

    move-result p0

    const/4 v0, 0x1

    sget v1, LX96Big508;->count:I

    invoke-static {v0, v1}, Ljava/lang/Math;->max(II)I

    move-result v0

    invoke-static {p0, v0}, Ljava/lang/Math;->min(II)I

    move-result p0

    invoke-static {p0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object p0

    :cond_0
    return-object p0
.end method

.method static error(Ljava/lang/Object;I)V
    .locals 5

    const-string v0, "errors"

    const-string v1, "camera error "

    const-string v2, ", number "

    :try_start_0
    check-cast p0, Landroid/hardware/camera2/CameraDevice;

    invoke-virtual {p0}, Landroid/hardware/camera2/CameraDevice;->getId()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->cam(Ljava/lang/Object;)Z

    move-result p0

    if-nez p0, :cond_0

    goto/16 :goto_1

    :cond_0
    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object p0

    const/4 v3, 0x0

    invoke-interface {p0, v0, v3}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result p0

    const/4 v3, 0x1

    add-int/2addr p0, v3

    if-le p0, v3, :cond_1

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    goto :goto_0

    :cond_1
    const-string v2, ""

    :goto_0
    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, LX96Big508;->say(Ljava/lang/String;)V

    sget-object v2, LX96Big508;->shot:LX96Big508$Shot;

    const/4 v3, 0x3

    if-eqz v2, :cond_2

    iget v4, v2, LX96Big508$Shot;->phase:I

    if-eq v4, v3, :cond_2

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {v2, p0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void

    :cond_2
    if-le p1, v3, :cond_3

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v2

    invoke-interface {v2}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v2

    invoke-interface {v2, v0, p0}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    if-lt p0, v3, :cond_3

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, ", 3 times"

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->refused(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string v0, "error: "

    invoke-direct {p1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_3
    :goto_1
    return-void
.end method

.method static failed(Ljava/lang/Object;)V
    .locals 2

    :try_start_0
    check-cast p0, Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {p0}, Landroid/hardware/camera2/CameraCaptureSession;->getDevice()Landroid/hardware/camera2/CameraDevice;

    move-result-object p0

    invoke-virtual {p0}, Landroid/hardware/camera2/CameraDevice;->getId()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->cam(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_1

    sget-boolean p0, LX96Big508;->raw:Z

    if-eqz p0, :cond_0

    const-string p0, "the camera did not take the streams"

    invoke-static {p0}, LX96Big508;->unraw(Ljava/lang/String;)V

    return-void

    :cond_0
    const-string p0, "the camera did not take the 200 MP stream"

    invoke-static {p0}, LX96Big508;->refused(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "failed: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_1
    return-void
.end method

.method static few(I)I
    .locals 2

    :try_start_0
    invoke-static {}, Lmod/lens/LensValue;->CurrentLensID()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->cam(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    sget-object v0, LX96Big508;->RECIPE:[[I

    const/4 v1, 0x0

    aget-object v0, v0, v1

    const/4 v1, 0x1

    aget v0, v0, v1

    invoke-static {p0, v0}, Ljava/lang/Math;->min(II)I

    move-result p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    :cond_0
    return p0
.end method

.method private static fill(Ljava/nio/ByteBuffer;III)V
    .locals 5

    const/4 v0, 0x0

    :goto_0
    if-ge v0, p2, :cond_1

    rsub-int v1, p3, 0x3fc0

    :goto_1
    const/16 v2, 0x3fc0

    if-ge v1, v2, :cond_0

    mul-int v2, v0, p1

    mul-int/lit8 v3, v1, 0x2

    add-int/2addr v3, v2

    sub-int v4, v1, p3

    mul-int/lit8 v4, v4, 0x2

    add-int/2addr v2, v4

    invoke-virtual {p0, v2}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v2

    invoke-virtual {p0, v3, v2}, Ljava/nio/ByteBuffer;->putShort(IS)Ljava/nio/ByteBuffer;

    add-int/lit8 v1, v1, 0x1

    goto :goto_1

    :cond_0
    add-int/lit8 v0, v0, 0x1

    goto :goto_0

    :cond_1
    return-void
.end method

.method static frames(IIJZ)I
    .locals 4

    const/4 v0, 0x3

    if-ne p0, v0, :cond_2

    if-eqz p4, :cond_0

    sget-object p0, LX96Big508;->ROOM85:[I

    goto :goto_0

    :cond_0
    sget-object p0, LX96Big508;->ROOM35:[I

    :goto_0
    array-length p4, p0

    const/4 v0, 0x1

    const/4 v1, 0x0

    :goto_1
    if-ge v1, p4, :cond_3

    aget v2, p0, v1

    int-to-long v2, v2

    cmp-long v2, p2, v2

    if-ltz v2, :cond_1

    add-int/lit8 v0, v0, 0x1

    :cond_1
    add-int/lit8 v1, v1, 0x1

    goto :goto_1

    :cond_2
    const-wide/16 v0, 0x4b0

    sub-long/2addr p2, v0

    const-wide/16 v0, 0x190

    div-long/2addr p2, v0

    const-wide/16 v0, 0x1

    invoke-static {v0, v1, p2, p3}, Ljava/lang/Math;->max(JJ)J

    move-result-wide p2

    long-to-int v0, p2

    :cond_3
    invoke-static {p1, v0}, Ljava/lang/Math;->min(II)I

    move-result p0

    return p0
.end method

.method static full(Ljava/nio/ByteBuffer;II)I
    .locals 9

    const/4 v0, 0x0

    move v1, v0

    move v2, v1

    :goto_0
    const v3, 0x61a80

    if-ge v0, v3, :cond_2

    int-to-long v3, v0

    const-wide/16 v5, 0x6fd

    mul-long/2addr v5, v3

    const-wide/16 v7, 0x7

    add-long/2addr v5, v7

    int-to-long v7, p2

    rem-long/2addr v5, v7

    long-to-int v5, v5

    mul-int/2addr v5, p1

    const-wide/16 v6, 0xa6f

    mul-long/2addr v3, v6

    const-wide/16 v6, 0x5

    add-long/2addr v3, v6

    const-wide/16 v6, 0x3fc0

    rem-long/2addr v3, v6

    long-to-int v3, v3

    mul-int/lit8 v3, v3, 0x2

    add-int/2addr v5, v3

    invoke-virtual {p0, v5}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v3

    const v4, 0xffff

    and-int/2addr v3, v4

    if-le v3, v1, :cond_0

    const/4 v1, 0x1

    move v2, v1

    move v1, v3

    goto :goto_1

    :cond_0
    if-ne v3, v1, :cond_1

    add-int/lit8 v2, v2, 0x1

    :cond_1
    :goto_1
    add-int/lit8 v0, v0, 0x1

    goto :goto_0

    :cond_2
    const/16 p0, 0x384

    const/16 p1, 0x3ff

    if-lt v1, p0, :cond_3

    if-ge v1, p1, :cond_3

    const/16 p0, 0x28

    if-le v2, p0, :cond_3

    return v1

    :cond_3
    return p1
.end method

.method static go(Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;)V
    .locals 13

    const-string v0, ", "

    const-string v1, "photo: camera "

    new-instance v2, LX96Big508$Shot;

    invoke-direct {v2}, LX96Big508$Shot;-><init>()V

    :try_start_0
    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v3

    const-string v4, "X96GEN150"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v4

    iput-object v4, v2, LX96Big508$Shot;->gen:Ljava/lang/Object;

    move-object v4, p0

    check-cast v4, Landroid/hardware/camera2/CameraCaptureSession;

    iput-object v4, v2, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    check-cast p1, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    iput-object p1, v2, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    check-cast p2, Landroid/os/Handler;

    iput-object p2, v2, LX96Big508$Shot;->hd:Landroid/os/Handler;

    sget-object p1, LX96Big508;->built:Landroid/hardware/camera2/CaptureRequest$Builder;

    iput-object p1, v2, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    const-string p1, "X96_388_device"

    invoke-interface {v3, p1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p1

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    iput-object p1, v2, LX96Big508$Shot;->cam:Ljava/lang/String;

    const-string p1, "X96R"

    invoke-interface {v3, p1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object p1

    check-cast p1, Landroid/media/ImageReader;

    iput-object p1, v2, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    const-string p1, "MemAvailable:"

    invoke-static {p1}, LX96Big508;->mem(Ljava/lang/String;)J

    move-result-wide p1

    sget v4, LX96Big508;->way:I

    iput v4, v2, LX96Big508$Shot;->recipe:I

    sget v4, LX96Big508;->count:I

    const/4 v5, 0x1

    invoke-static {v5, v4}, Ljava/lang/Math;->max(II)I

    move-result v4

    iput v4, v2, LX96Big508$Shot;->want:I

    sget-boolean v4, LX96Big508;->raw:Z

    const/4 v6, 0x0

    if-nez v4, :cond_0

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v4

    const-string v7, "keys"

    invoke-interface {v4, v7, v6}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v4

    if-nez v4, :cond_0

    move v4, v5

    goto :goto_0

    :cond_0
    move v4, v6

    :goto_0
    iput v4, v2, LX96Big508$Shot;->both:I

    iget-object v4, v2, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    sget-object v7, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v4, v7}, Landroid/hardware/camera2/CaptureRequest$Builder;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Ljava/lang/Long;

    invoke-virtual {v4}, Ljava/lang/Long;->longValue()J

    move-result-wide v7

    iput-wide v7, v2, LX96Big508$Shot;->et:J

    iget-object v4, v2, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    sget-object v7, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v4, v7}, Landroid/hardware/camera2/CaptureRequest$Builder;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, Ljava/lang/Integer;

    invoke-virtual {v4}, Ljava/lang/Integer;->intValue()I

    move-result v4

    iput v4, v2, LX96Big508$Shot;->iso:I

    invoke-static {v2}, LX96Big508;->calm(LX96Big508$Shot;)V

    invoke-static {v2}, LX96Big508;->room(LX96Big508$Shot;)D

    move-result-wide v7

    iput-wide v7, v2, LX96Big508$Shot;->light:D

    invoke-static {v2}, LX96Big508;->list(LX96Big508$Shot;)Ljava/util/List;

    move-result-object v4

    iput-object v4, v2, LX96Big508$Shot;->l:Ljava/util/List;

    const-string v4, "X96N"

    invoke-static {v6}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    invoke-interface {v3, v4, v7}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v4, "X96M358"

    iget v7, v2, LX96Big508$Shot;->want:I

    invoke-static {v7}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    invoke-interface {v3, v4, v7}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v4, "X96ZP222"

    invoke-static {v5}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    invoke-interface {v3, v4, v7}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v4, "X96RC"

    const/16 v7, 0x63

    invoke-static {v7}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v7

    invoke-interface {v3, v4, v7}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v4, "X96Sent392"

    iget-object v7, v2, LX96Big508$Shot;->gen:Ljava/lang/Object;

    invoke-interface {v3, v4, v7}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v4, "X96UREQ189"

    invoke-interface {v3, v4}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;

    const-string v4, "X96USET189"

    invoke-interface {v3, v4}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;

    const-string v4, "X96SHORT149"

    invoke-interface {v3, v4}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;

    const-string v4, "X96GF366G"

    invoke-interface {v3, v4}, Ljava/util/Map;->remove(Ljava/lang/Object;)Ljava/lang/Object;

    sput-object v2, LX96Big508;->shot:LX96Big508$Shot;

    iget-object v3, v2, LX96Big508$Shot;->l:Ljava/util/List;

    invoke-static {v3}, LX96Dark483;->mix(Ljava/util/List;)V

    iget-object v3, v2, LX96Big508$Shot;->l:Ljava/util/List;

    invoke-static {p0, v3}, LX96Hold;->arm(Ljava/lang/Object;Ljava/util/List;)V

    iget-object p0, v2, LX96Big508$Shot;->l:Ljava/util/List;

    iget-object v3, v2, LX96Big508$Shot;->l:Ljava/util/List;

    invoke-interface {v3}, Ljava/util/List;->size()I

    move-result v3

    sub-int/2addr v3, v5

    invoke-interface {p0, v3}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object p0

    check-cast p0, Landroid/hardware/camera2/CaptureRequest;

    iget-object v3, v2, LX96Big508$Shot;->cam:Ljava/lang/String;

    iget v4, v2, LX96Big508$Shot;->want:I

    sget-object v5, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {p0, v5}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v5

    invoke-static {v5}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v5

    iget-wide v7, v2, LX96Big508$Shot;->et:J

    sget-object v9, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {p0, v9}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    sget-object v9, LX96Big508;->RECIPE:[[I

    sget v10, LX96Big508;->way:I

    aget-object v9, v9, v10

    aget v9, v9, v6

    invoke-static {}, Ljava/lang/Runtime;->getRuntime()Ljava/lang/Runtime;

    move-result-object v10

    invoke-virtual {v10}, Ljava/lang/Runtime;->maxMemory()J

    move-result-wide v10

    const/16 v12, 0x14

    shr-long/2addr v10, v12

    new-instance v12, Ljava/lang/StringBuilder;

    invoke-direct {v12, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v12, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " frame(s) of "

    invoke-virtual {v12, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v1, " ns (planned "

    invoke-virtual {v12, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, ") ISO "

    invoke-virtual {v12, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ", merge "

    invoke-virtual {v12, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, p1, p2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " MB free, Java may use "

    invoke-virtual {v12, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12, v10, v11}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " MB"

    invoke-virtual {v12, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v12}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object p0

    new-instance p1, LX96Big508$Step;

    invoke-direct {p1, v2, v6}, LX96Big508$Step;-><init>(LX96Big508$Shot;I)V

    invoke-virtual {p0, p1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance p2, Ljava/lang/StringBuilder;

    const-string v0, "photo: "

    invoke-direct {p2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    invoke-static {v2, p0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void
.end method

.method private static gone(LX96Big508$Shot;)Z
    .locals 3

    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    if-ne v0, p0, :cond_0

    iget-object v0, p0, LX96Big508$Shot;->gen:Ljava/lang/Object;

    if-eqz v0, :cond_0

    iget-object v0, p0, LX96Big508$Shot;->gen:Ljava/lang/Object;

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v1

    const-string v2, "X96GEN150"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    if-ne v0, v1, :cond_0

    const/4 p0, 0x0

    return p0

    :cond_0
    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    if-ne v0, p0, :cond_1

    iget-object p0, p0, LX96Big508$Shot;->gen:Ljava/lang/Object;

    sput-object p0, LX96Big508;->dead:Ljava/lang/Object;

    const/4 p0, 0x0

    sput-object p0, LX96Big508;->shot:LX96Big508$Shot;

    const-string p0, "photo over: lens or photo changed"

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object p0

    new-instance v0, LX96Big508$5;

    invoke-direct {v0}, LX96Big508$5;-><init>()V

    invoke-virtual {p0, v0}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    :cond_1
    const/4 p0, 0x1

    return p0
.end method

.method static declared-synchronized hand()Landroid/os/Handler;
    .locals 3

    const-class v0, LX96Big508;

    monitor-enter v0

    :try_start_0
    sget-object v1, LX96Big508;->own:Landroid/os/Handler;

    if-nez v1, :cond_0

    new-instance v1, Landroid/os/HandlerThread;

    const-string v2, "x508"

    invoke-direct {v1, v2}, Landroid/os/HandlerThread;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1}, Landroid/os/HandlerThread;->start()V

    new-instance v2, Landroid/os/Handler;

    invoke-virtual {v1}, Landroid/os/HandlerThread;->getLooper()Landroid/os/Looper;

    move-result-object v1

    invoke-direct {v2, v1}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    sput-object v2, LX96Big508;->own:Landroid/os/Handler;

    :cond_0
    sget-object v1, LX96Big508;->own:Landroid/os/Handler;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    monitor-exit v0

    return-object v1

    :catchall_0
    move-exception v1

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw v1
.end method

.method static high(Ljava/lang/Object;I)I
    .locals 1

    invoke-static {p0}, LX96Big508;->cam(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_0

    return p1

    :cond_0
    const-string p1, "3"

    invoke-virtual {p1, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_1

    const/16 p0, 0x2fe0

    return p0

    :cond_1
    const/16 p0, 0x3000

    return p0
.end method

.method static jpeg()V
    .locals 15

    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    if-eqz v0, :cond_1

    iget-boolean v1, v0, LX96Big508$Shot;->made:Z

    if-nez v1, :cond_0

    goto/16 :goto_0

    :cond_0
    const/4 v1, 0x0

    sput-object v1, LX96Big508;->shot:LX96Big508$Shot;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iget-wide v3, v0, LX96Big508$Shot;->t0:J

    sub-long/2addr v1, v3

    const-wide/16 v3, 0x1f4

    add-long/2addr v1, v3

    const-wide/16 v3, 0x3e8

    div-long/2addr v1, v3

    iget v3, v0, LX96Big508$Shot;->w:I

    iget v4, v0, LX96Big508$Shot;->h:I

    sget-object v5, LX96Big508;->RECIPE:[[I

    iget v6, v0, LX96Big508$Shot;->recipe:I

    aget-object v6, v5, v6

    const/4 v7, 0x0

    aget v6, v6, v7

    iget v8, v0, LX96Big508$Shot;->good:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v9

    iget-wide v11, v0, LX96Big508$Shot;->t0:J

    sub-long/2addr v9, v11

    const-string v11, "MemAvailable:"

    invoke-static {v11}, LX96Big508;->mem(Ljava/lang/String;)J

    move-result-wide v11

    new-instance v13, Ljava/lang/StringBuilder;

    const-string v14, "DONE: JPEG "

    invoke-direct {v13, v14}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v13, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, "x"

    invoke-virtual {v13, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, ", merge "

    invoke-virtual {v13, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, ", "

    invoke-virtual {v13, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v4, " frame(s), "

    invoke-virtual {v13, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v9, v10}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v4, " ms after the press, "

    invoke-virtual {v13, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v11, v12}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v4, " MB free"

    invoke-virtual {v13, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v4

    invoke-static {v4}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v4

    new-instance v6, LX96Big508$8;

    invoke-direct {v6}, LX96Big508$8;-><init>()V

    invoke-virtual {v4, v6}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    iget v4, v0, LX96Big508$Shot;->w:I

    iget v6, v0, LX96Big508$Shot;->h:I

    iget v8, v0, LX96Big508$Shot;->w:I

    int-to-double v8, v8

    const-wide v10, 0x408f400000000000L    # 1000.0

    div-double/2addr v8, v10

    iget v12, v0, LX96Big508$Shot;->h:I

    int-to-double v12, v12

    mul-double/2addr v8, v12

    div-double/2addr v8, v10

    invoke-static {v8, v9}, Ljava/lang/Math;->round(D)J

    move-result-wide v8

    iget v0, v0, LX96Big508$Shot;->recipe:I

    aget-object v0, v5, v0

    aget v0, v0, v7

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v7, "Photo ready: "

    invoke-direct {v5, v7}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v4, " x "

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v8, v9}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v3, " MP, merge "

    invoke-virtual {v5, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, ", after "

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " s"

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->tell(Ljava/lang/String;)V

    :cond_1
    :goto_0
    return-void
.end method

.method static keep()Landroid/content/SharedPreferences;
    .locals 3

    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object v0

    const-string v1, "x96big513"

    const/4 v2, 0x0

    invoke-virtual {v0, v1, v2}, Landroid/app/Application;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;

    move-result-object v0

    return-object v0
.end method

.method static large(Ljava/lang/String;)Z
    .locals 8

    const-string v0, "saved: "

    const/4 v1, 0x0

    :try_start_0
    new-instance v2, Landroid/graphics/BitmapFactory$Options;

    invoke-direct {v2}, Landroid/graphics/BitmapFactory$Options;-><init>()V

    const/4 v3, 0x1

    iput-boolean v3, v2, Landroid/graphics/BitmapFactory$Options;->inJustDecodeBounds:Z

    invoke-static {p0, v2}, Landroid/graphics/BitmapFactory;->decodeFile(Ljava/lang/String;Landroid/graphics/BitmapFactory$Options;)Landroid/graphics/Bitmap;

    iget v4, v2, Landroid/graphics/BitmapFactory$Options;->outWidth:I

    int-to-long v4, v4

    iget v2, v2, Landroid/graphics/BitmapFactory$Options;->outHeight:I

    int-to-long v6, v2

    mul-long/2addr v4, v6

    const-wide/32 v6, 0x5f5e100

    cmp-long v2, v4, v6

    if-gez v2, :cond_0

    return v1

    :cond_0
    new-instance v2, Ljava/io/File;

    invoke-direct {v2, p0}, Ljava/io/File;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2}, Ljava/io/File;->getName()Ljava/lang/String;

    move-result-object v2

    new-instance v4, Ljava/io/File;

    invoke-direct {v4, p0}, Ljava/io/File;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4}, Ljava/io/File;->length()J

    move-result-wide v4

    const/16 p0, 0x14

    shr-long/2addr v4, p0

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", "

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " MB; no LUT and no watermark on 200 MP"

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return v3

    :catchall_0
    return v1
.end method

.method static leave(Lprw;)Z
    .locals 1

    if-eqz p0, :cond_1

    invoke-static {}, LX96Big508;->on()Z

    move-result v0

    if-nez v0, :cond_0

    goto :goto_0

    :cond_0
    invoke-interface {p0}, Lprw;->close()V

    const/4 p0, 0x1

    return p0

    :cond_1
    :goto_0
    const/4 p0, 0x0

    return p0
.end method

.method private static less(II)S
    .locals 0

    mul-int/2addr p0, p1

    const p1, 0x8000

    add-int/2addr p0, p1

    shr-int/lit8 p0, p0, 0x10

    add-int/lit8 p0, p0, 0x40

    const/16 p1, 0x3ff

    invoke-static {p1, p0}, Ljava/lang/Math;->min(II)I

    move-result p0

    int-to-short p0, p0

    return p0
.end method

.method static level(Ljava/nio/ByteBuffer;IIDIDDI)[J
    .locals 15
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    const-wide/high16 v0, 0x40f0000000000000L    # 65536.0

    div-double v0, v0, p3

    invoke-static {v0, v1}, Ljava/lang/Math;->rint(D)D

    move-result-wide v0

    double-to-int v7, v0

    const-wide/high16 v0, 0x4070000000000000L    # 256.0

    mul-double v2, p6, v0

    invoke-static {v2, v3}, Ljava/lang/Math;->rint(D)D

    move-result-wide v2

    double-to-int v9, v2

    mul-double v0, v0, p8

    invoke-static {v0, v1}, Ljava/lang/Math;->rint(D)D

    move-result-wide v0

    double-to-int v10, v0

    new-instance v5, Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-direct {v5}, Ljava/util/concurrent/atomic/AtomicInteger;-><init>()V

    new-instance v13, Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-direct {v13}, Ljava/util/concurrent/atomic/AtomicInteger;-><init>()V

    new-instance v12, Ljava/util/concurrent/atomic/AtomicLong;

    invoke-direct {v12}, Ljava/util/concurrent/atomic/AtomicLong;-><init>()V

    const/4 v0, 0x1

    new-array v14, v0, [Ljava/lang/Throwable;

    new-instance v2, LX96Big508$4;

    move-object v3, p0

    move/from16 v4, p1

    move/from16 v6, p2

    move/from16 v11, p5

    move/from16 v8, p10

    invoke-direct/range {v2 .. v14}, LX96Big508$4;-><init>(Ljava/nio/ByteBuffer;ILjava/util/concurrent/atomic/AtomicInteger;IIIIIILjava/util/concurrent/atomic/AtomicLong;Ljava/util/concurrent/atomic/AtomicInteger;[Ljava/lang/Throwable;)V

    const/4 p0, 0x3

    new-array v1, p0, [Ljava/lang/Thread;

    const/4 v3, 0x0

    move v4, v3

    :goto_0
    if-ge v4, p0, :cond_0

    new-instance v5, Ljava/lang/Thread;

    const-string v6, "x510"

    invoke-direct {v5, v2, v6}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    aput-object v5, v1, v4

    invoke-virtual {v5}, Ljava/lang/Thread;->start()V

    add-int/lit8 v4, v4, 0x1

    goto :goto_0

    :cond_0
    invoke-interface {v2}, Ljava/lang/Runnable;->run()V

    move v2, v3

    :goto_1
    if-ge v2, p0, :cond_1

    aget-object v4, v1, v2

    invoke-virtual {v4}, Ljava/lang/Thread;->join()V

    add-int/lit8 v2, v2, 0x1

    goto :goto_1

    :cond_1
    aget-object p0, v14, v3

    if-nez p0, :cond_2

    invoke-virtual {v12}, Ljava/util/concurrent/atomic/AtomicLong;->get()J

    move-result-wide v1

    invoke-virtual {v13}, Ljava/util/concurrent/atomic/AtomicInteger;->get()I

    move-result p0

    int-to-long v4, p0

    const/4 p0, 0x2

    new-array p0, p0, [J

    aput-wide v1, p0, v3

    aput-wide v4, p0, v0

    return-object p0

    :cond_2
    new-instance p0, Ljava/lang/Exception;

    aget-object v0, v14, v3

    invoke-direct {p0, v0}, Ljava/lang/Exception;-><init>(Ljava/lang/Throwable;)V

    throw p0
.end method

.method private static lifted(Ljava/lang/Object;[D)Z
    .locals 5

    const/4 v0, 0x0

    if-eqz p1, :cond_0

    instance-of v1, p0, Ljava/lang/Long;

    if-eqz v1, :cond_0

    check-cast p0, Ljava/lang/Long;

    invoke-virtual {p0}, Ljava/lang/Long;->longValue()J

    move-result-wide v1

    long-to-double v1, v1

    aget-wide v3, p1, v0

    sub-double/2addr v1, v3

    invoke-static {v1, v2}, Ljava/lang/Math;->abs(D)D

    move-result-wide v1

    aget-wide p0, p1, v0

    const-wide v3, 0x3f947ae147ae147bL    # 0.02

    mul-double/2addr p0, v3

    cmpg-double p0, v1, p0

    if-gez p0, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    return v0
.end method

.method static light(Ljava/nio/ByteBuffer;IILX96Big508$Shot;[Landroid/util/Pair;)Ljava/lang/String;
    .locals 39
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "(",
            "Ljava/nio/ByteBuffer;",
            "II",
            "LX96Big508$Shot;",
            "[",
            "Landroid/util/Pair<",
            "**>;)",
            "Ljava/lang/String;"
        }
    .end annotation

    move-object/from16 v0, p0

    move/from16 v1, p2

    move-object/from16 v2, p3

    move-object/from16 v3, p4

    const v4, 0x9c40

    new-array v5, v4, [I

    const/4 v6, 0x0

    move v7, v6

    :goto_0
    const v8, 0xffff

    const/4 v9, 0x2

    if-ge v7, v4, :cond_0

    int-to-long v10, v7

    const-wide/16 v12, 0x6fd

    mul-long/2addr v12, v10

    const-wide/16 v14, 0xb

    add-long/2addr v12, v14

    int-to-long v14, v1

    rem-long/2addr v12, v14

    long-to-int v12, v12

    mul-int v12, v12, p1

    const-wide/16 v13, 0xa6f

    mul-long/2addr v10, v13

    const-wide/16 v13, 0x25

    add-long/2addr v10, v13

    const-wide/16 v13, 0x3fc0

    rem-long/2addr v10, v13

    long-to-int v10, v10

    mul-int/2addr v10, v9

    add-int/2addr v12, v10

    invoke-virtual {v0, v12}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v9

    and-int/2addr v8, v9

    aput v8, v5, v7

    add-int/lit8 v7, v7, 0x1

    goto :goto_0

    :cond_0
    invoke-static {v5}, Ljava/util/Arrays;->sort([I)V

    new-array v4, v9, [I

    const/4 v7, 0x1

    const/16 v10, 0x5dc

    aput v10, v4, v7

    const/16 v11, 0x8

    aput v11, v4, v6

    sget-object v12, Ljava/lang/Double;->TYPE:Ljava/lang/Class;

    invoke-static {v12, v4}, Ljava/lang/reflect/Array;->newInstance(Ljava/lang/Class;[I)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, [[D

    new-array v12, v9, [I

    aput v10, v12, v7

    const/4 v13, 0x4

    aput v13, v12, v6

    sget-object v14, Ljava/lang/Double;->TYPE:Ljava/lang/Class;

    invoke-static {v14, v12}, Ljava/lang/reflect/Array;->newInstance(Ljava/lang/Class;[I)Ljava/lang/Object;

    move-result-object v12

    check-cast v12, [[D

    new-array v14, v10, [D

    new-array v15, v11, [I

    move/from16 v16, v8

    new-instance v8, Ljava/lang/StringBuilder;

    const/16 v17, 0x28

    move/from16 v18, v9

    aget v9, v5, v17

    const v17, 0x9c17

    aget v5, v5, v17

    move/from16 v17, v13

    new-instance v13, Ljava/lang/StringBuilder;

    move/from16 v19, v6

    const-string v6, "darkest "

    invoke-direct {v13, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v13, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v6, ", brightest "

    invoke-virtual {v13, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v5, ", noise"

    invoke-virtual {v13, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    invoke-direct {v8, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    const-wide v5, 0x408df80000000000L    # 959.0

    const-wide/16 v20, 0x0

    if-eqz v3, :cond_1

    array-length v9, v3

    if-le v9, v7, :cond_1

    aget-object v9, v3, v7

    if-eqz v9, :cond_1

    iget-object v9, v9, Landroid/util/Pair;->first:Ljava/lang/Object;

    check-cast v9, Ljava/lang/Double;

    invoke-virtual {v9}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v22

    mul-double v22, v22, v5

    goto :goto_1

    :cond_1
    move-wide/from16 v22, v20

    :goto_1
    cmpl-double v9, v22, v20

    if-lez v9, :cond_2

    aget-object v3, v3, v7

    iget-object v3, v3, Landroid/util/Pair;->second:Ljava/lang/Object;

    check-cast v3, Ljava/lang/Double;

    invoke-virtual {v3}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v20

    mul-double v20, v20, v5

    mul-double v20, v20, v5

    :cond_2
    move/from16 v3, v19

    move v5, v3

    :goto_2
    if-ge v3, v10, :cond_7

    move v13, v7

    const/16 p4, 0x3

    int-to-long v6, v3

    const-wide/16 v24, 0x29bf

    mul-long v24, v24, v6

    const-wide/16 v26, 0x3fa0

    move/from16 v29, v13

    move-object/from16 v28, v14

    rem-long v13, v24, v26

    long-to-int v13, v13

    or-int/lit8 v13, v13, 0x1

    const-wide/16 v24, 0x1bf7

    mul-long v6, v6, v24

    add-int/lit8 v14, v1, -0x20

    int-to-long v10, v14

    rem-long/2addr v6, v10

    long-to-int v6, v6

    and-int/lit8 v6, v6, -0x2

    const-wide/16 v10, 0x0

    move v14, v3

    move-object/from16 v27, v4

    move v1, v6

    move/from16 v26, v1

    move-wide v3, v10

    move-wide v6, v3

    move-object/from16 v30, v12

    move/from16 v31, v13

    move-wide v12, v6

    :goto_3
    move/from16 v32, v9

    add-int/lit8 v9, v26, 0x18

    if-ge v1, v9, :cond_4

    move/from16 v33, v1

    move/from16 v9, v31

    :goto_4
    add-int/lit8 v1, v31, 0x18

    if-ge v9, v1, :cond_3

    mul-int v1, v33, p1

    mul-int/lit8 v34, v9, 0x2

    add-int v1, v1, v34

    invoke-virtual {v0, v1}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v35

    move/from16 v36, v1

    and-int v1, v35, v16

    move-wide/from16 v37, v3

    add-int/lit8 v3, v36, 0x4

    invoke-virtual {v0, v3}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v3

    and-int v3, v3, v16

    move/from16 v35, v3

    int-to-long v3, v1

    add-long/2addr v10, v3

    sub-int v1, v1, v35

    invoke-static {v1}, Ljava/lang/Math;->abs(I)I

    move-result v1

    int-to-long v3, v1

    add-long v3, v37, v3

    add-int/lit8 v1, v36, -0x2

    invoke-virtual {v0, v1}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v1

    and-int v1, v1, v16

    move-wide/from16 v35, v3

    int-to-long v3, v1

    add-long/2addr v6, v3

    add-int/lit8 v1, v33, 0x1

    mul-int v1, v1, p1

    add-int v1, v1, v34

    invoke-virtual {v0, v1}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v1

    and-int v1, v1, v16

    int-to-long v3, v1

    add-long/2addr v12, v3

    add-int/lit8 v9, v9, 0x2

    move-wide/from16 v3, v35

    goto :goto_4

    :cond_3
    move-wide/from16 v37, v3

    add-int/lit8 v1, v33, 0x2

    move/from16 v9, v32

    goto :goto_3

    :cond_4
    long-to-double v9, v10

    const-wide/high16 v33, 0x4062000000000000L    # 144.0

    div-double v9, v9, v33

    const-wide/high16 v35, 0x4050000000000000L    # 64.0

    sub-double v9, v9, v35

    long-to-double v3, v3

    div-double v3, v3, v33

    const-wide v37, 0x3ff20c49ba5e353fL    # 1.128

    div-double v3, v3, v37

    aget-object v1, v30, v19

    long-to-double v6, v6

    div-double v6, v6, v33

    sub-double v6, v6, v35

    aput-wide v6, v1, v14

    aget-object v1, v30, v29

    aget-object v6, v30, p4

    aput-wide v9, v6, v14

    aput-wide v9, v1, v14

    aget-object v1, v30, v18

    long-to-double v6, v12

    div-double v6, v6, v33

    sub-double v6, v6, v35

    aput-wide v6, v1, v14

    const-wide/high16 v6, 0x4010000000000000L    # 4.0

    cmpg-double v1, v9, v6

    if-ltz v1, :cond_6

    const-wide v11, 0x408c200000000000L    # 900.0

    cmpl-double v1, v9, v11

    if-ltz v1, :cond_5

    goto :goto_5

    :cond_5
    div-double v6, v9, v6

    invoke-static {v6, v7}, Ljava/lang/Math;->log(D)D

    move-result-wide v6

    const-wide/high16 v11, 0x4000000000000000L    # 2.0

    invoke-static {v11, v12}, Ljava/lang/Math;->log(D)D

    move-result-wide v11

    div-double/2addr v6, v11

    double-to-int v1, v6

    aget-object v6, v27, v1

    aget v7, v15, v1

    add-int/lit8 v11, v7, 0x1

    aput v11, v15, v1

    aput-wide v3, v6, v7

    if-lez v32, :cond_6

    add-int/lit8 v1, v5, 0x1

    mul-double/2addr v3, v3

    mul-double v9, v9, v22

    add-double v9, v9, v20

    div-double/2addr v3, v9

    aput-wide v3, v28, v5

    move v5, v1

    :cond_6
    :goto_5
    add-int/lit8 v3, v14, 0x1

    move/from16 v1, p2

    move-object/from16 v4, v27

    move-object/from16 v14, v28

    move/from16 v7, v29

    move-object/from16 v12, v30

    move/from16 v9, v32

    const/16 v10, 0x5dc

    const/16 v11, 0x8

    goto/16 :goto_2

    :cond_7
    move-object/from16 v27, v4

    move/from16 v29, v7

    move-object/from16 v30, v12

    move-object/from16 v28, v14

    const/16 p4, 0x3

    move v1, v11

    move/from16 v0, v19

    :goto_6
    if-ge v0, v1, :cond_9

    aget v3, v15, v0

    const/4 v4, 0x7

    if-le v3, v4, :cond_8

    aget-object v4, v27, v0

    move/from16 v6, v19

    invoke-static {v4, v6, v3}, Ljava/util/Arrays;->sort([DII)V

    sget-object v3, Ljava/util/Locale;->US:Ljava/util/Locale;

    shl-int v4, v17, v0

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    shl-int v6, v1, v0

    invoke-static {v6}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v6

    aget-object v7, v27, v0

    aget v9, v15, v0

    div-int/lit8 v9, v9, 0x4

    aget-wide v9, v7, v9

    invoke-static {v9, v10}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v7

    filled-new-array {v4, v6, v7}, [Ljava/lang/Object;

    move-result-object v4

    const-string v6, " %d-%d: %.2f"

    invoke-static {v3, v6, v4}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    invoke-virtual {v8, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :cond_8
    add-int/lit8 v0, v0, 0x1

    const/16 v19, 0x0

    goto :goto_6

    :cond_9
    const/16 v0, 0x64

    if-le v5, v0, :cond_a

    move-object/from16 v0, v28

    const/4 v6, 0x0

    invoke-static {v0, v6, v5}, Ljava/util/Arrays;->sort([DII)V

    div-int/lit8 v5, v5, 0x4

    aget-wide v3, v0, v5

    const-wide/high16 v6, 0x3ff8000000000000L    # 1.5

    mul-double/2addr v3, v6

    const-wide v6, 0x3ff3333333333333L    # 1.2

    invoke-static {v6, v7, v3, v4}, Ljava/lang/Math;->min(DD)D

    move-result-wide v3

    const-wide/high16 v6, 0x3fd0000000000000L    # 0.25

    invoke-static {v6, v7, v3, v4}, Ljava/lang/Math;->max(DD)D

    move-result-wide v3

    double-to-float v1, v3

    iput v1, v2, LX96Big508$Shot;->loud:F

    sget-object v1, Ljava/util/Locale;->US:Ljava/util/Locale;

    aget-wide v3, v0, v5

    invoke-static {v3, v4}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    iget v3, v2, LX96Big508$Shot;->loud:F

    invoke-static {v3}, Ljava/lang/Float;->valueOf(F)Ljava/lang/Float;

    move-result-object v3

    filled-new-array {v0, v3}, [Ljava/lang/Object;

    move-result-object v0

    const-string v3, "; that is %.2f of what the camera says, GCam is told %.2f of it"

    invoke-static {v1, v3, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    :cond_a
    aget-object v0, v30, p4

    invoke-static {v0}, Ljava/util/Arrays;->sort([D)V

    move/from16 v0, p4

    new-array v1, v0, [D

    const/4 v3, 0x0

    const/16 v4, 0x5dc

    const/4 v6, 0x0

    :goto_7
    if-ge v6, v4, :cond_c

    aget-object v5, v30, v29

    aget-wide v9, v5, v6

    aget-object v5, v30, v0

    const/16 v7, 0x4b

    aget-wide v11, v5, v7

    cmpg-double v5, v9, v11

    if-gtz v5, :cond_b

    add-int/lit8 v3, v3, 0x1

    const/4 v5, 0x0

    :goto_8
    if-ge v5, v0, :cond_b

    aget-wide v9, v1, v5

    aget-object v7, v30, v5

    aget-wide v11, v7, v6

    iget-wide v13, v2, LX96Big508$Shot;->light:D

    mul-double/2addr v11, v13

    add-double/2addr v9, v11

    aput-wide v9, v1, v5

    add-int/lit8 v5, v5, 0x1

    goto :goto_8

    :cond_b
    add-int/lit8 v6, v6, 0x1

    goto :goto_7

    :cond_c
    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    const/16 v19, 0x0

    aget-wide v4, v1, v19

    int-to-double v2, v3

    div-double/2addr v4, v2

    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v9

    aget-wide v4, v1, v29

    div-double/2addr v4, v2

    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v10

    aget-wide v4, v1, v18

    div-double/2addr v4, v2

    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v11

    aget-wide v4, v1, v29

    div-double/2addr v4, v2

    sget-wide v6, LX96Big508;->red:D

    div-double/2addr v4, v6

    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v12

    aget-wide v4, v1, v29

    div-double/2addr v4, v2

    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v13

    aget-wide v4, v1, v29

    div-double/2addr v4, v2

    sget-wide v1, LX96Big508;->blue:D

    div-double/2addr v4, v1

    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v14

    filled-new-array/range {v9 .. v14}, [Ljava/lang/Object;

    move-result-object v1

    const-string v2, "; darkest places over black: R %.2f G %.2f B %.2f, grey would be %.2f %.2f %.2f"

    invoke-static {v0, v2, v1}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method

.method private static list(LX96Big508$Shot;)Ljava/util/List;
    .locals 13
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "(",
            "LX96Big508$Shot;",
            ")",
            "Ljava/util/List<",
            "Landroid/hardware/camera2/CaptureRequest;",
            ">;"
        }
    .end annotation

    iget-object v0, p0, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    iget-object v1, p0, LX96Big508$Shot;->cam:Ljava/lang/String;

    invoke-static {v1}, LX96Big508;->small(Ljava/lang/String;)Landroid/view/Surface;

    move-result-object v1

    const/4 v2, 0x0

    if-nez v1, :cond_0

    iput v2, p0, LX96Big508$Shot;->both:I

    :cond_0
    iget v3, p0, LX96Big508$Shot;->both:I

    if-lez v3, :cond_1

    invoke-virtual {v0, v1}, Landroid/hardware/camera2/CaptureRequest$Builder;->addTarget(Landroid/view/Surface;)V

    :cond_1
    new-instance v1, Ljava/util/ArrayList;

    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v3

    const-string v4, "X96SHORT149"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    iget-wide v4, p0, LX96Big508$Shot;->et:J

    long-to-double v4, v4

    iget-wide v6, p0, LX96Big508$Shot;->light:D

    mul-double/2addr v4, v6

    invoke-static {v4, v5}, Ljava/lang/Math;->round(D)J

    move-result-wide v4

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v4

    iget v5, p0, LX96Big508$Shot;->iso:I

    invoke-static {v5}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v6

    move v8, v2

    :goto_0
    iget v9, p0, LX96Big508$Shot;->want:I

    if-ge v8, v9, :cond_6

    if-nez v8, :cond_2

    iget v9, p0, LX96Big508$Shot;->want:I

    const/4 v10, 0x1

    if-le v9, v10, :cond_2

    instance-of v9, v3, Landroid/hardware/camera2/CaptureRequest;

    if-eqz v9, :cond_2

    goto :goto_1

    :cond_2
    move v10, v2

    :goto_1
    sget-object v9, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    if-eqz v10, :cond_3

    move-object v11, v3

    check-cast v11, Landroid/hardware/camera2/CaptureRequest;

    sget-object v12, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v11, v12}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v11

    check-cast v11, Ljava/lang/Long;

    goto :goto_2

    :cond_3
    move-object v11, v4

    :goto_2
    invoke-virtual {v0, v9, v11}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v9, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    if-eqz v10, :cond_4

    move-object v10, v3

    check-cast v10, Landroid/hardware/camera2/CaptureRequest;

    sget-object v11, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v10, v11}, Landroid/hardware/camera2/CaptureRequest;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v10

    check-cast v10, Ljava/lang/Integer;

    goto :goto_3

    :cond_4
    move-object v10, v5

    :goto_3
    invoke-virtual {v0, v9, v10}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-boolean v9, LX96Big508;->raw:Z

    if-nez v9, :cond_5

    const-string v9, "vivo.control.requestId"

    invoke-static {v6, v7}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v10

    invoke-static {v0, v9, v10}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v9, "vivo.control.frameFlag"

    invoke-static {v6, v7}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v10

    invoke-static {v0, v9, v10}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-wide/16 v9, 0x5

    add-long/2addr v9, v6

    invoke-static {v9, v10}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v9

    const-string v10, "vivo.control.globalCaptureId"

    invoke-static {v0, v10, v9}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    :cond_5
    invoke-virtual {v0}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v9

    invoke-interface {v1, v9}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    add-int/lit8 v8, v8, 0x1

    const-wide/16 v9, 0x3e8

    add-long/2addr v6, v9

    goto :goto_0

    :cond_6
    return-object v1
.end method

.method static look(Ljava/lang/Object;)V
    .locals 10

    const-string v0, "the viewfinder comes with "

    :try_start_0
    instance-of v1, p0, Lprw;

    if-eqz v1, :cond_3

    invoke-static {}, LX96Big508;->on()Z

    move-result v1

    if-eqz v1, :cond_3

    sget-object v1, LX96Big508;->shot:LX96Big508$Shot;

    if-eqz v1, :cond_0

    goto/16 :goto_0

    :cond_0
    check-cast p0, Lprw;

    invoke-interface {p0}, Lprw;->c()I

    move-result v1

    and-int/lit8 v4, v1, -0x8

    invoke-interface {p0}, Lprw;->b()I

    move-result v5

    invoke-interface {p0}, Lprw;->a()I

    move-result v1

    const/16 v2, 0x20

    if-ne v1, v2, :cond_3

    const/16 v1, 0x3e8

    if-lt v4, v1, :cond_3

    const/16 v1, 0x1068

    if-le v4, v1, :cond_1

    goto/16 :goto_0

    :cond_1
    invoke-interface {p0}, Lprw;->g()Ljava/util/List;

    move-result-object p0

    const/4 v1, 0x0

    invoke-interface {p0, v1}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object p0

    check-cast p0, Lprv;

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v1

    const-string v2, "X96WB382"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    sget-wide v2, LX96Big508;->red:D

    sget-wide v6, LX96Big508;->blue:D

    instance-of v8, v1, Landroid/hardware/camera2/params/RggbChannelVector;

    if-eqz v8, :cond_2

    check-cast v1, Landroid/hardware/camera2/params/RggbChannelVector;

    invoke-virtual {v1}, Landroid/hardware/camera2/params/RggbChannelVector;->getRed()F

    move-result v2

    invoke-virtual {v1}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v3

    div-float/2addr v2, v3

    float-to-double v2, v2

    invoke-virtual {v1}, Landroid/hardware/camera2/params/RggbChannelVector;->getBlue()F

    move-result v6

    invoke-virtual {v1}, Landroid/hardware/camera2/params/RggbChannelVector;->getGreenEven()F

    move-result v1

    div-float/2addr v6, v1

    float-to-double v6, v6

    :cond_2
    move-wide v8, v6

    move-wide v6, v2

    invoke-interface {p0}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v1

    invoke-virtual {v1}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v1

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v2

    invoke-virtual {v1, v2}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v1

    invoke-virtual {v1}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v1

    invoke-interface {p0}, Lprv;->getRowStride()I

    move-result v2

    div-int/lit8 v2, v2, 0x2

    div-int/lit8 v3, v4, 0x8

    invoke-static {v1, v2, v4, v5, v3}, LX96Big508;->middle(Ljava/nio/ShortBuffer;IIII)D

    move-result-wide v1

    sput-wide v1, LX96Big508;->middle:D

    invoke-interface {p0}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v1

    invoke-virtual {v1}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v1

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v2

    invoke-virtual {v1, v2}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v1

    invoke-virtual {v1}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v2

    invoke-interface {p0}, Lprv;->getRowStride()I

    move-result p0

    div-int/lit8 v3, p0, 0x2

    invoke-static/range {v2 .. v9}, LX96Big508;->brightest(Ljava/nio/ShortBuffer;IIIDD)D

    move-result-wide v1

    sput-wide v1, LX96Big508;->star:D

    sput-wide v6, LX96Big508;->red:D

    sput-wide v8, LX96Big508;->blue:D

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v1

    sput-wide v1, LX96Big508;->starLight:J

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    sput-wide v1, LX96Big508;->starAt:J

    sget-boolean p0, LX96Big508;->raw:Z

    if-eqz p0, :cond_3

    sget p0, LX96Big508;->scale:I

    const/16 v1, 0x3ff

    if-le p0, v1, :cond_3

    sget p0, LX96Big508;->scale:I

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " steps"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->unraw(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    move-object p0, v0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "viewfinder not read: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->once(Ljava/lang/String;)V

    :cond_3
    :goto_0
    return-void
.end method

.method private static loose()V
    .locals 1

    const/4 v0, 0x0

    invoke-static {v0}, LX96Big508;->patience(I)V

    return-void
.end method

.method private static mem(Ljava/lang/String;)J
    .locals 3

    :try_start_0
    new-instance v0, Ljava/io/BufferedReader;

    new-instance v1, Ljava/io/FileReader;

    const-string v2, "/proc/meminfo"

    invoke-direct {v1, v2}, Ljava/io/FileReader;-><init>(Ljava/lang/String;)V

    invoke-direct {v0, v1}, Ljava/io/BufferedReader;-><init>(Ljava/io/Reader;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_2

    :cond_0
    :try_start_1
    invoke-virtual {v0}, Ljava/io/BufferedReader;->readLine()Ljava/lang/String;

    move-result-object v1

    if-eqz v1, :cond_1

    invoke-virtual {v1, p0}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_0

    const-string p0, "[^0-9]"

    const-string v2, ""

    invoke-virtual {v1, p0, v2}, Ljava/lang/String;->replaceAll(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J

    move-result-wide v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    const/16 p0, 0xa

    shr-long/2addr v1, p0

    :try_start_2
    invoke-virtual {v0}, Ljava/io/BufferedReader;->close()V

    return-wide v1

    :cond_1
    invoke-virtual {v0}, Ljava/io/BufferedReader;->close()V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_2

    goto :goto_1

    :catchall_0
    move-exception p0

    :try_start_3
    invoke-virtual {v0}, Ljava/io/BufferedReader;->close()V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    goto :goto_0

    :catchall_1
    move-exception v0

    :try_start_4
    invoke-virtual {p0, v0}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_0
    throw p0
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_2

    :catchall_2
    :goto_1
    const-wide/16 v0, -0x1

    return-wide v0
.end method

.method private static memory(LX96Big508$Shot;)V
    .locals 7

    const-string v0, "MemAvailable:"

    invoke-static {v0}, LX96Big508;->mem(Ljava/lang/String;)J

    move-result-wide v0

    iget-wide v2, p0, LX96Big508$Shot;->mem:J

    sub-long v2, v0, v2

    invoke-static {v2, v3}, Ljava/lang/Math;->abs(J)J

    move-result-wide v2

    const-wide/16 v4, 0x96

    cmp-long v2, v2, v4

    if-ltz v2, :cond_1

    iget v2, p0, LX96Big508$Shot;->lines:I

    const/16 v3, 0x258

    if-le v2, v3, :cond_0

    goto :goto_0

    :cond_0
    iput-wide v0, p0, LX96Big508$Shot;->mem:J

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v2

    iget-wide v4, p0, LX96Big508$Shot;->t0:J

    sub-long/2addr v2, v4

    const-string p0, "SwapFree:"

    invoke-static {p0}, LX96Big508;->mem(Ljava/lang/String;)J

    move-result-wide v4

    new-instance p0, Ljava/lang/StringBuilder;

    const-string v6, "memory after "

    invoke-direct {p0, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v2, " ms: "

    invoke-virtual {p0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v0, v1}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " MB free, swap "

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " MB free"

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_1
    :goto_0
    return-void
.end method

.method static menu(Ljava/lang/String;)Ljava/lang/String;
    .locals 1

    const-string v0, "x96_200mp508_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-eqz v0, :cond_0

    return-object p0

    :cond_0
    const-string p0, "200MP (35 and 85 mm), 50 MP on the others"

    return-object p0
.end method

.method static merge(Ljava/lang/Object;)V
    .locals 8

    const-string v0, "GCam: merge "

    :try_start_0
    invoke-static {}, LX96Big508;->on()Z

    move-result v1

    if-eqz v1, :cond_4

    instance-of v1, p0, Lcom/google/googlex/gcam/ShotParams;

    if-nez v1, :cond_0

    goto :goto_1

    :cond_0
    check-cast p0, Lcom/google/googlex/gcam/ShotParams;

    sget-object v1, LX96Big508;->RECIPE:[[I

    sget v2, LX96Big508;->way:I

    aget-object v1, v1, v2

    const/4 v2, 0x0

    aget v1, v1, v2

    iget-wide v3, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    invoke-static {v3, v4, p0, v1}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_merge_method_override_set(JLcom/google/googlex/gcam/ShotParams;I)V

    iget-wide v3, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    invoke-static {v3, v4, p0, v2}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_bento_enabled_set(JLcom/google/googlex/gcam/ShotParams;Z)V

    iget-wide v3, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    invoke-static {v3, v4, p0, v2}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_bento_force_apply_set(JLcom/google/googlex/gcam/ShotParams;Z)V

    invoke-static {p0}, LX96Big508;->bento(Lcom/google/googlex/gcam/ShotParams;)Z

    move-result v3

    if-eqz v3, :cond_1

    iget-wide v4, p0, Lcom/google/googlex/gcam/ShotParams;->a:J

    const-wide/16 v6, 0x1

    sub-long/2addr v4, v6

    invoke-static {v4, v5, p0, v2}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_bento_use_separable_merge_set(JLcom/google/googlex/gcam/ShotParams;Z)V

    :cond_1
    if-nez v3, :cond_2

    const-string p0, "off"

    goto :goto_0

    :cond_2
    invoke-static {p0}, LX96Big508;->bento(Lcom/google/googlex/gcam/ShotParams;)Z

    move-result p0

    if-eqz p0, :cond_3

    const-string p0, "STILL ON"

    goto :goto_0

    :cond_3
    const-string p0, "off, against the library"

    :goto_0
    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, ", dark frame (Bento) "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "merge: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_4
    :goto_1
    return-void
.end method

.method private static middle(Ljava/nio/ShortBuffer;IIII)D
    .locals 7

    div-int/lit8 p4, p4, 0x20

    and-int/lit8 p4, p4, -0x2

    const/4 v0, 0x2

    invoke-static {v0, p4}, Ljava/lang/Math;->max(II)I

    move-result p4

    mul-int/lit8 v0, p3, 0x3

    div-int/lit8 v0, v0, 0x8

    and-int/lit8 v0, v0, -0x2

    const-wide/16 v1, 0x0

    const/4 v3, 0x0

    :goto_0
    mul-int/lit8 v4, p3, 0x5

    div-int/lit8 v4, v4, 0x8

    if-ge v0, v4, :cond_1

    mul-int/lit8 v4, p2, 0x3

    div-int/lit8 v4, v4, 0x8

    or-int/lit8 v4, v4, 0x1

    :goto_1
    mul-int/lit8 v5, p2, 0x5

    div-int/lit8 v5, v5, 0x8

    if-ge v4, v5, :cond_0

    mul-int v5, v0, p1

    add-int/2addr v5, v4

    invoke-virtual {p0, v5}, Ljava/nio/ShortBuffer;->get(I)S

    move-result v5

    const v6, 0xffff

    and-int/2addr v5, v6

    int-to-long v5, v5

    add-long/2addr v1, v5

    add-int/2addr v4, p4

    add-int/lit8 v3, v3, 0x1

    goto :goto_1

    :cond_0
    add-int/2addr v0, p4

    goto :goto_0

    :cond_1
    long-to-double p0, v1

    int-to-double p2, v3

    div-double/2addr p0, p2

    const-wide/high16 p2, 0x4050000000000000L    # 64.0

    sub-double/2addr p0, p2

    return-wide p0
.end method

.method static mode()Z
    .locals 1

    sget v0, LX96Big508;->mode:I

    if-eqz v0, :cond_1

    if-lez v0, :cond_0

    const/4 v0, 0x1

    return v0

    :cond_0
    const/4 v0, 0x0

    return v0

    :cond_1
    invoke-static {}, LX96Big508;->decide()Z

    move-result v0

    return v0
.end method

.method static more(DJJIZ)D
    .locals 5

    const-wide/16 v0, 0x0

    cmpl-double v0, p0, v0

    const-wide/high16 v1, 0x3ff0000000000000L    # 1.0

    if-lez v0, :cond_4

    const-wide v3, 0x4003333333333333L    # 2.4

    cmpl-double v0, p0, v3

    if-gtz v0, :cond_4

    const-wide/16 v3, 0x0

    cmp-long v0, p2, v3

    if-lez v0, :cond_4

    cmp-long v0, p4, v3

    if-lez v0, :cond_4

    if-gtz p6, :cond_0

    goto :goto_2

    :cond_0
    const-wide v3, 0x3feccccccccccccdL    # 0.9

    long-to-double p2, p2

    mul-double/2addr p2, v3

    if-eqz p7, :cond_1

    const-wide v3, 0x3ff147ae147ae148L    # 1.08

    goto :goto_0

    :cond_1
    const-wide v3, 0x3fe999999999999aL    # 0.8

    :goto_0
    mul-double/2addr p0, v3

    div-double/2addr p2, p0

    long-to-double p0, p4

    int-to-double p4, p6

    mul-double/2addr p4, p0

    div-double/2addr p2, p4

    const-wide p4, 0x4146e36000000000L    # 3000000.0

    div-double/2addr p4, p0

    const-wide/high16 v3, 0x4010000000000000L    # 4.0

    invoke-static {v3, v4, p4, p5}, Ljava/lang/Math;->min(DD)D

    move-result-wide p4

    const-wide/high16 v3, 0x4000000000000000L    # 2.0

    invoke-static {v3, v4, p4, p5}, Ljava/lang/Math;->max(DD)D

    move-result-wide p4

    invoke-static {p2, p3, p4, p5}, Ljava/lang/Math;->min(DD)D

    move-result-wide p2

    if-eqz p7, :cond_2

    const-wide p4, 0x415312d000000000L    # 5000000.0

    goto :goto_1

    :cond_2
    const-wide p4, 0x4158cba800000000L    # 6500000.0

    :goto_1
    div-double/2addr p4, p0

    invoke-static {p2, p3, p4, p5}, Ljava/lang/Math;->min(DD)D

    move-result-wide p0

    const-wide/high16 p2, 0x3ff4000000000000L    # 1.25

    cmpg-double p2, p0, p2

    if-gez p2, :cond_3

    return-wide v1

    :cond_3
    return-wide p0

    :cond_4
    :goto_2
    return-wide v1
.end method

.method static name(Ljava/lang/String;)Ljava/lang/String;
    .locals 3

    invoke-static {}, LX96Big508;->on()Z

    move-result v0

    if-eqz v0, :cond_0

    sget-object p0, LX96Big508;->RECIPE:[[I

    sget v0, LX96Big508;->way:I

    aget-object p0, p0, v0

    const/4 v0, 0x0

    aget p0, p0, v0

    sget v0, LX96Big508;->count:I

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "\'_9.6-200MP-M"

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, "-"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, "F\'"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    :cond_0
    return-object p0
.end method

.method static next(Ljava/lang/Object;Lprw;)Lpng;
    .locals 12

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v0

    :goto_0
    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v2

    const-string v3, "X96GEN150"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    const/4 v3, 0x0

    if-ne v2, p0, :cond_8

    invoke-static {p0, p1}, Lacquire;->take150(Ljava/lang/Object;Lprw;)Lpng;

    move-result-object v2

    sget-object v4, LX96Big508;->shot:LX96Big508$Shot;

    const/4 v5, 0x1

    if-eqz v2, :cond_2

    if-eqz v4, :cond_1

    invoke-virtual {v4}, LX96Big508$Shot;->given()V

    iget p0, v4, LX96Big508$Shot;->given:I

    if-ne p0, v5, :cond_0

    const/4 p0, 0x3

    iput p0, v4, LX96Big508$Shot;->phase:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide p0

    iput-wide p0, v4, LX96Big508$Shot;->at:J

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object p0

    new-instance p1, LX96Big508$Open;

    invoke-direct {p1, v4}, LX96Big508$Open;-><init>(LX96Big508$Shot;)V

    invoke-virtual {p0, p1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    :cond_0
    invoke-static {}, LX96Big508;->now()J

    move-result-wide p0

    iput-wide p0, v4, LX96Big508$Shot;->last:J

    :cond_1
    return-object v2

    :cond_2
    const-wide/16 v6, 0xfa0

    if-nez v4, :cond_5

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v4

    sub-long/2addr v4, v0

    sget-object v2, LX96Big508;->dead:Ljava/lang/Object;

    if-eq p0, v2, :cond_4

    cmp-long v2, v4, v6

    if-lez v2, :cond_3

    goto :goto_1

    :cond_3
    const-wide/16 v2, 0x64

    cmp-long v2, v4, v2

    if-ltz v2, :cond_7

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v2

    const-string v3, "X96T"

    invoke-interface {v2, v3}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v2

    if-nez v2, :cond_7

    invoke-static {p0}, Lacquire;->start150(Ljava/lang/Object;)V

    goto :goto_2

    :cond_4
    :goto_1
    return-object v3

    :cond_5
    iget-object v2, v4, LX96Big508$Shot;->gen:Ljava/lang/Object;

    if-ne v2, p0, :cond_8

    sget-object v2, LX96Big508;->dead:Ljava/lang/Object;

    if-eq p0, v2, :cond_8

    iget-boolean v2, v4, LX96Big508$Shot;->full:Z

    if-eqz v2, :cond_6

    iget v2, v4, LX96Big508$Shot;->given:I

    iget v8, v4, LX96Big508$Shot;->good:I

    if-lt v2, v8, :cond_6

    goto :goto_3

    :cond_6
    iget v2, v4, LX96Big508$Shot;->good:I

    if-lez v2, :cond_7

    iget v2, v4, LX96Big508$Shot;->given:I

    iget v8, v4, LX96Big508$Shot;->good:I

    if-lt v2, v8, :cond_7

    invoke-virtual {v4}, LX96Big508$Shot;->tick()J

    move-result-wide v8

    iget-wide v10, v4, LX96Big508$Shot;->last:J

    sub-long/2addr v8, v10

    iget v2, v4, LX96Big508$Shot;->want:I

    iget v10, v4, LX96Big508$Shot;->good:I

    sub-int/2addr v2, v10

    int-to-long v10, v2

    mul-long/2addr v10, v6

    const-wide/16 v6, 0x1388

    add-long/2addr v10, v6

    cmp-long v2, v8, v10

    if-lez v2, :cond_7

    iput-boolean v5, v4, LX96Big508$Shot;->full:Z

    invoke-static {}, LX96Big508;->loose()V

    invoke-static {v4}, LX96Big508;->cue(LX96Big508$Shot;)V

    iget p0, v4, LX96Big508$Shot;->good:I

    iget p1, v4, LX96Big508$Shot;->want:I

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "goes on with "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " of "

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " frame(s)"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-object v3

    :cond_7
    :goto_2
    invoke-static {}, Lacquire;->pump224()V

    const-wide/16 v2, 0xa

    invoke-static {v2, v3}, Landroid/os/SystemClock;->sleep(J)V

    goto/16 :goto_0

    :cond_8
    :goto_3
    return-object v3
.end method

.method static noise(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 9

    instance-of v0, p0, [Landroid/util/Pair;

    const/4 v1, 0x0

    if-eqz v0, :cond_4

    invoke-static {}, LX96Big508;->on()Z

    move-result v0

    if-nez v0, :cond_0

    goto :goto_3

    :cond_0
    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    if-eqz v0, :cond_1

    iget v2, v0, LX96Big508$Shot;->loud:F

    const/4 v3, 0x0

    cmpl-float v2, v2, v3

    if-lez v2, :cond_1

    iget v0, v0, LX96Big508$Shot;->loud:F

    float-to-double v2, v0

    goto :goto_0

    :cond_1
    const-wide v2, 0x3feb333333333333L    # 0.85

    :goto_0
    check-cast p0, [Landroid/util/Pair;

    array-length v0, p0

    new-array v0, v0, [Landroid/util/Pair;

    const/4 v4, 0x0

    :goto_1
    array-length v5, p0

    if-ge v4, v5, :cond_3

    aget-object v5, p0, v4

    if-nez v5, :cond_2

    move-object v5, v1

    goto :goto_2

    :cond_2
    new-instance v5, Landroid/util/Pair;

    aget-object v6, p0, v4

    iget-object v6, v6, Landroid/util/Pair;->first:Ljava/lang/Object;

    check-cast v6, Ljava/lang/Double;

    invoke-virtual {v6}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v6

    mul-double/2addr v6, v2

    invoke-static {v6, v7}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v6

    aget-object v7, p0, v4

    iget-object v7, v7, Landroid/util/Pair;->second:Ljava/lang/Object;

    check-cast v7, Ljava/lang/Double;

    invoke-virtual {v7}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v7

    mul-double/2addr v7, v2

    invoke-static {v7, v8}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v7

    invoke-direct {v5, v6, v7}, Landroid/util/Pair;-><init>(Ljava/lang/Object;Ljava/lang/Object;)V

    :goto_2
    aput-object v5, v0, v4

    add-int/lit8 v4, v4, 0x1

    goto :goto_1

    :cond_3
    return-object v0

    :cond_4
    :goto_3
    return-object v1
.end method

.method static now()J
    .locals 2

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    return-wide v0
.end method

.method static on()Z
    .locals 2

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v0

    const-string v1, "X96_388_device"

    invoke-interface {v0, v1}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->cam(Ljava/lang/Object;)Z

    move-result v0

    return v0
.end method

.method private static once(Ljava/lang/String;)V
    .locals 2

    sget-object v0, LX96Big508;->told:Ljava/util/HashSet;

    monitor-enter v0

    :try_start_0
    invoke-virtual {v0, p0}, Ljava/util/HashSet;->add(Ljava/lang/Object;)Z

    move-result v1

    if-nez v1, :cond_0

    monitor-exit v0

    return-void

    :cond_0
    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-void

    :catchall_0
    move-exception p0

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method

.method static over(LX96Big508$Shot;Ljava/lang/String;)V
    .locals 9

    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    if-eq v0, p0, :cond_0

    goto/16 :goto_3

    :cond_0
    iget-object v0, p0, LX96Big508$Shot;->gen:Ljava/lang/Object;

    sput-object v0, LX96Big508;->dead:Ljava/lang/Object;

    const/4 v0, 0x0

    sput-object v0, LX96Big508;->shot:LX96Big508$Shot;

    iget v0, p0, LX96Big508$Shot;->phase:I

    const/4 v1, 0x3

    const/4 v2, 0x1

    const/4 v3, 0x0

    if-ne v0, v1, :cond_1

    move v0, v2

    goto :goto_0

    :cond_1
    move v0, v3

    :goto_0
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v4

    iget-wide v6, p0, LX96Big508$Shot;->t0:J

    sub-long/2addr v4, v6

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v6, "NO PHOTO: "

    invoke-direct {v1, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v6, " ("

    invoke-virtual {v1, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v4, " ms after the press)"

    invoke-virtual {v1, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v1}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->loose()V

    invoke-static {p0}, LX96Big508;->tidy(LX96Big508$Shot;)V

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v1

    invoke-interface {v1}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v4

    const-string v5, "open"

    const-string v6, ""

    invoke-interface {v4, v5, v6}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v4

    const-string v5, "x96_200merge0_on.txt"

    const-string v6, "bad"

    if-eqz v0, :cond_2

    invoke-interface {v1, v6, v3}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v7

    iget p0, p0, LX96Big508$Shot;->recipe:I

    invoke-static {v7, p0, v3}, LX96Big508;->tried(IIZ)I

    move-result p0

    invoke-static {v5}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v7

    invoke-static {p0, v7}, LX96Big508;->pick(IZ)I

    move-result v7

    invoke-interface {v4, v6, p0}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    if-ltz v7, :cond_6

    sput v7, LX96Big508;->recipe:I

    const-string p0, "recipe"

    invoke-interface {v4, p0, v7}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    sget-object p0, LX96Big508;->RECIPE:[[I

    aget-object p0, p0, v7

    aget v7, p0, v3

    aget p0, p0, v2

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ". The next photo: merge "

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v7}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, ", "

    invoke-virtual {v2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " frame(s)"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    goto :goto_2

    :cond_2
    sget-boolean v7, LX96Big508;->raw:Z

    if-eqz v7, :cond_4

    const-string p0, "raw"

    invoke-interface {v1, p0, v3}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v7

    add-int/2addr v7, v2

    invoke-interface {v4, p0, v7}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    const/4 p0, 0x2

    if-lt v7, p0, :cond_3

    sput-boolean v3, LX96Big508;->raw:Z

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ". From now on vivo puts the frames in order again (slower)"

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    :cond_3
    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object p0

    new-instance v2, LX96Big508$6;

    invoke-direct {v2}, LX96Big508$6;-><init>()V

    const-wide/16 v7, 0x3e8

    invoke-virtual {p0, v2, v7, v8}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    goto :goto_2

    :cond_4
    iget p0, p0, LX96Big508$Shot;->both:I

    if-lez p0, :cond_5

    goto :goto_1

    :cond_5
    move v2, v3

    :goto_1
    const-string p0, "keys"

    invoke-interface {v4, p0, v2}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    :cond_6
    :goto_2
    invoke-interface {v4}, Landroid/content/SharedPreferences$Editor;->commit()Z

    new-instance p0, Ljava/lang/StringBuilder;

    const-string v2, "200 MP: "

    invoke-direct {p0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->tell(Ljava/lang/String;)V

    if-eqz v0, :cond_7

    invoke-interface {v1, v6, v3}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result p0

    invoke-static {v5}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p1

    invoke-static {p0, p1}, LX96Big508;->pick(IZ)I

    move-result p0

    if-gez p0, :cond_7

    const-string p0, "every way to merge was tried"

    invoke-static {p0}, LX96Big508;->refused(Ljava/lang/String;)V

    :cond_7
    :goto_3
    return-void
.end method

.method static p()Ljava/util/Map;
    .locals 1
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()",
            "Ljava/util/Map<",
            "Ljava/lang/Object;",
            "Ljava/lang/Object;",
            ">;"
        }
    .end annotation

    invoke-static {}, Ljava/lang/System;->getProperties()Ljava/util/Properties;

    move-result-object v0

    return-object v0
.end method

.method private static patience(I)V
    .locals 4

    :try_start_0
    const-class v0, LX96Hold;

    const-string v1, "cur"

    invoke-static {v0, v1}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v0

    const/4 v1, 0x0

    invoke-virtual {v0, v1}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    if-eqz v0, :cond_0

    const-class v1, LX96Hold;

    const-string v2, "slow"

    invoke-static {v1, v2}, LX96Hold;->field(Ljava/lang/Class;Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v1

    int-to-long v2, p0

    invoke-virtual {v1, v0, v2, v3}, Ljava/lang/reflect/Field;->setLong(Ljava/lang/Object;J)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "viewfinder: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method static pick(IZ)I
    .locals 5

    const/4 v0, 0x0

    const/4 v1, 0x2

    const/4 v2, 0x3

    const/4 v3, 0x1

    if-eqz p1, :cond_0

    new-array p1, v2, [I

    aput v1, p1, v0

    aput v2, p1, v3

    aput v3, p1, v1

    goto :goto_0

    :cond_0
    new-array p1, v2, [I

    aput v3, p1, v0

    aput v1, p1, v3

    aput v2, p1, v1

    :goto_0
    array-length v1, p1

    :goto_1
    if-ge v0, v1, :cond_2

    aget v2, p1, v0

    shr-int v4, p0, v2

    and-int/2addr v4, v3

    if-nez v4, :cond_1

    return v2

    :cond_1
    add-int/lit8 v0, v0, 0x1

    goto :goto_1

    :cond_2
    const/4 p0, -0x1

    return p0
.end method

.method static plain(Ljava/nio/ByteBuffer;II)Ljava/lang/String;
    .locals 26

    move-object/from16 v0, p0

    const/4 v1, 0x4

    new-array v2, v1, [J

    const/4 v3, 0x3

    new-array v4, v3, [J

    const/4 v5, 0x2

    div-int/lit8 v6, p2, 0x2

    add-int/lit16 v6, v6, -0x200

    and-int/lit8 v6, v6, -0x8

    move v8, v6

    const/4 v9, 0x0

    :goto_0
    add-int/lit16 v10, v6, 0x400

    const/4 v11, 0x1

    if-ge v8, v10, :cond_3

    const/16 v10, 0x1de0

    :goto_1
    const/16 v12, 0x21e0

    if-ge v10, v12, :cond_2

    const/4 v12, 0x0

    :goto_2
    const v13, 0xffff

    if-ge v12, v1, :cond_0

    aget-wide v14, v2, v12

    shr-int/lit8 v16, v12, 0x1

    add-int v16, v8, v16

    mul-int v16, v16, p1

    and-int/lit8 v17, v12, 0x1

    add-int v17, v10, v17

    mul-int/lit8 v17, v17, 0x2

    add-int v1, v16, v17

    invoke-virtual {v0, v1}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v1

    and-int/2addr v1, v13

    move/from16 v16, v5

    move/from16 p2, v6

    int-to-long v5, v1

    add-long/2addr v14, v5

    aput-wide v14, v2, v12

    add-int/lit8 v12, v12, 0x1

    move/from16 v6, p2

    move/from16 v5, v16

    const/4 v1, 0x4

    goto :goto_2

    :cond_0
    move/from16 v16, v5

    move/from16 p2, v6

    rem-int/lit8 v1, v9, 0x4

    mul-int v5, v8, p1

    add-int/2addr v1, v10

    mul-int/lit8 v6, v1, 0x2

    add-int/2addr v6, v5

    invoke-virtual {v0, v6}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v6

    and-int/2addr v6, v13

    const/4 v12, 0x0

    :goto_3
    if-ge v12, v3, :cond_1

    aget-wide v14, v4, v12

    shl-int v17, v11, v12

    add-int v17, v1, v17

    mul-int/lit8 v17, v17, 0x2

    move/from16 v18, v3

    add-int v3, v5, v17

    invoke-virtual {v0, v3}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v3

    and-int/2addr v3, v13

    sub-int v3, v6, v3

    invoke-static {v3}, Ljava/lang/Math;->abs(I)I

    move-result v3

    move/from16 v19, v8

    const/16 v17, 0x0

    int-to-long v7, v3

    add-long/2addr v14, v7

    aput-wide v14, v4, v12

    add-int/lit8 v12, v12, 0x1

    move/from16 v3, v18

    move/from16 v8, v19

    goto :goto_3

    :cond_1
    move/from16 v18, v3

    move/from16 v19, v8

    const/16 v17, 0x0

    add-int/lit8 v10, v10, 0x10

    add-int/lit8 v9, v9, 0x1

    move/from16 v6, p2

    move/from16 v5, v16

    const/4 v1, 0x4

    goto :goto_1

    :cond_2
    move/from16 v18, v3

    move/from16 v16, v5

    move/from16 p2, v6

    move/from16 v19, v8

    const/16 v17, 0x0

    add-int/lit8 v8, v19, 0x10

    const/4 v1, 0x4

    goto/16 :goto_0

    :cond_3
    move/from16 v18, v3

    move/from16 v16, v5

    const/16 v17, 0x0

    sget-object v0, Ljava/util/Locale;->US:Ljava/util/Locale;

    aget-wide v5, v2, v17

    int-to-long v7, v9

    div-long/2addr v5, v7

    invoke-static {v5, v6}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v19

    aget-wide v5, v2, v11

    div-long/2addr v5, v7

    invoke-static {v5, v6}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v20

    aget-wide v5, v2, v16

    div-long/2addr v5, v7

    invoke-static {v5, v6}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v21

    aget-wide v1, v2, v18

    div-long/2addr v1, v7

    invoke-static {v1, v2}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v22

    aget-wide v1, v4, v17

    div-long/2addr v1, v7

    invoke-static {v1, v2}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v23

    aget-wide v1, v4, v11

    div-long/2addr v1, v7

    invoke-static {v1, v2}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v24

    aget-wide v1, v4, v16

    div-long/2addr v1, v7

    invoke-static {v1, v2}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v25

    filled-new-array/range {v19 .. v25}, [Ljava/lang/Object;

    move-result-object v1

    const-string v2, "200 MP, middle R %d G %d G %d B %d, beside 1: %d 2: %d 4: %d"

    invoke-static {v0, v2, v1}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method

.method private static press()V
    .locals 12

    const-string v0, "only "

    :try_start_0
    invoke-static {}, LX96Big508;->on()Z

    move-result v1

    if-nez v1, :cond_0

    goto/16 :goto_3

    :cond_0
    const-string v1, "MemAvailable:"

    invoke-static {v1}, LX96Big508;->mem(Ljava/lang/String;)J

    move-result-wide v4

    invoke-static {}, Lacquire;->vt468()J

    move-result-wide v1

    const-wide/32 v6, 0x59682f00

    cmp-long v1, v1, v6

    const/4 v8, 0x1

    const/4 v9, 0x0

    if-lez v1, :cond_1

    move v1, v8

    goto :goto_0

    :cond_1
    move v1, v9

    :goto_0
    sget-boolean v2, LX96Big508;->raw:Z

    if-nez v2, :cond_3

    if-nez v1, :cond_2

    const-string v2, "x96_200more_on.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_3

    :cond_2
    const-string v2, "x96_200frames511_off.txt"

    invoke-static {v2}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-nez v2, :cond_3

    move v7, v8

    goto :goto_1

    :cond_3
    move v7, v9

    :goto_1
    sget v2, LX96Big508;->recipe:I

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v3

    const-string v6, "bad"

    invoke-interface {v3, v6, v9}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v3

    const-string v6, "5"

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v10

    const-string v11, "X96_388_device"

    invoke-interface {v10, v11}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v10

    invoke-virtual {v6, v10}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v6

    invoke-static/range {v2 .. v7}, LX96Big508;->choose(IIJZZ)[I

    move-result-object v2

    sget-object v3, LX96Big508;->RECIPE:[[I

    aget v6, v2, v9

    aget-object v6, v3, v6

    aget v6, v6, v9

    sget v10, LX96Big508;->recipe:I

    aget-object v10, v3, v10

    aget v10, v10, v9

    if-eq v6, v10, :cond_4

    aget v6, v2, v9

    aget-object v3, v3, v6

    aget v3, v3, v9

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " MB free, this photo gets merge "

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_4
    aget v0, v2, v9

    sput v0, LX96Big508;->way:I

    aget v0, v2, v8

    sput v0, LX96Big508;->count:I

    sget v0, LX96Big508;->count:I

    sget-boolean v2, LX96Big508;->raw:Z

    if-eqz v2, :cond_5

    const-string v1, "raw, 3 at most"

    goto :goto_2

    :cond_5
    if-eqz v7, :cond_7

    if-eqz v1, :cond_6

    const-string v1, "dim light, as many as fit"

    goto :goto_2

    :cond_6
    const-string v1, "as many as fit, x96_200more_on.txt"

    goto :goto_2

    :cond_7
    if-eqz v1, :cond_8

    const-string v1, "3 at most, x96_200frames511_off.txt"

    goto :goto_2

    :cond_8
    const-string v1, "3 at most by day"

    :goto_2
    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " frame(s): "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " MB free, "

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, Lacquire;->tg()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "press: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :goto_3
    return-void
.end method

.method static reader(Ljava/lang/Object;)Landroid/media/ImageReader;
    .locals 7

    invoke-static {p0}, LX96Big508;->cam(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_0

    const/4 p0, 0x0

    return-object p0

    :cond_0
    const/4 v0, 0x0

    invoke-static {p0, v0}, LX96Big508;->high(Ljava/lang/Object;I)I

    move-result v2

    sget-object v1, LX96Big508;->RECIPE:[[I

    aget-object v0, v1, v0

    const/4 v1, 0x1

    aget v0, v0, v1

    add-int/lit8 v4, v0, 0x2

    const/16 v3, 0x20

    const-wide/32 v5, 0x1000000

    const/16 v1, 0x3fc0

    invoke-static/range {v1 .. v6}, Landroid/media/ImageReader;->newInstance(IIIIJ)Landroid/media/ImageReader;

    move-result-object v0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v3, "camera "

    invoke-direct {v1, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ": RAW16 stream 16320x"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " for "

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " pictures"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-object v0
.end method

.method static ready(Ljava/lang/Object;)V
    .locals 6

    const-string v0, "camera "

    :try_start_0
    invoke-static {}, LX96Big508;->on()Z

    move-result v1

    if-nez v1, :cond_0

    goto :goto_0

    :cond_0
    const-wide/16 v1, 0x0

    sput-wide v1, LX96Big508;->starAt:J

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v3

    const-string v4, "X96_388_device"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    invoke-static {v3}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ": session ready"

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v0

    new-instance v3, LX96Big508$1;

    invoke-direct {v3}, LX96Big508$1;-><init>()V

    const-wide/16 v4, 0x5dc

    invoke-virtual {v0, v3, v4, v5}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v0

    new-instance v3, LX96Big508$2;

    invoke-direct {v3, p0, v1, v2}, LX96Big508$2;-><init>(Ljava/lang/Object;J)V

    const-wide/16 v1, 0x1770

    invoke-virtual {v0, v3, v1, v2}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "ready: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    :goto_0
    return-void
.end method

.method private static refill([S[S[S[SIIII)I
    .locals 14

    move/from16 v0, p4

    add-int/lit8 v1, p7, -0x3f

    const/4 v2, 0x0

    move v3, v2

    move v4, v3

    :goto_0
    add-int/lit8 v5, v3, 0x1

    array-length v6, p0

    if-ge v5, v6, :cond_6

    aget-short v6, p0, v3

    add-int/lit8 v6, v6, -0x40

    aget-short v7, p0, v5

    add-int/lit8 v7, v7, -0x40

    aget-short v8, p1, v3

    add-int/lit8 v8, v8, -0x40

    aget-short v9, p1, v5

    add-int/lit8 v9, v9, -0x40

    invoke-static {v7, v8}, Ljava/lang/Math;->max(II)I

    move-result v10

    invoke-static {v10, v9}, Ljava/lang/Math;->max(II)I

    move-result v10

    if-gt v10, v1, :cond_0

    goto :goto_1

    :cond_0
    invoke-static {v7, v8}, Ljava/lang/Math;->max(II)I

    move-result v10

    add-int/lit8 v11, p7, -0xd

    if-lt v10, v11, :cond_1

    add-int/lit8 v4, v4, 0x1

    :cond_1
    mul-int v6, v6, p5

    shr-int/lit8 v10, v6, 0x8

    if-gt v9, v1, :cond_2

    mul-int v11, v9, p6

    shr-int/lit8 v11, v11, 0x8

    invoke-static {v10, v11}, Ljava/lang/Math;->max(II)I

    move-result v10

    :cond_2
    const/16 v11, 0x32

    if-le v7, v1, :cond_3

    sub-int v12, v10, v7

    invoke-static {v12, v2}, Ljava/lang/Math;->max(II)I

    move-result v12

    sub-int v13, v7, v1

    invoke-static {v13, v11}, Ljava/lang/Math;->min(II)I

    move-result v13

    mul-int/2addr v12, v13

    div-int/2addr v12, v11

    add-int/2addr v7, v12

    invoke-static {v7, v0}, LX96Big508;->less(II)S

    move-result v7

    aput-short v7, p2, v5

    :cond_3
    if-le v8, v1, :cond_4

    sub-int/2addr v10, v8

    invoke-static {v10, v2}, Ljava/lang/Math;->max(II)I

    move-result v7

    sub-int v10, v8, v1

    invoke-static {v10, v11}, Ljava/lang/Math;->min(II)I

    move-result v10

    mul-int/2addr v7, v10

    div-int/2addr v7, v11

    add-int/2addr v8, v7

    invoke-static {v8, v0}, LX96Big508;->less(II)S

    move-result v7

    aput-short v7, p3, v3

    :cond_4
    if-le v9, v1, :cond_5

    div-int v6, v6, p6

    sub-int/2addr v6, v9

    invoke-static {v6, v2}, Ljava/lang/Math;->max(II)I

    move-result v6

    sub-int v7, v9, v1

    invoke-static {v7, v11}, Ljava/lang/Math;->min(II)I

    move-result v7

    mul-int/2addr v6, v7

    div-int/2addr v6, v11

    add-int/2addr v9, v6

    invoke-static {v9, v0}, LX96Big508;->less(II)S

    move-result v6

    aput-short v6, p3, v5

    :cond_5
    :goto_1
    add-int/lit8 v3, v3, 0x2

    goto/16 :goto_0

    :cond_6
    return v4
.end method

.method private static declared-synchronized refused(Ljava/lang/String;)V
    .locals 3

    const-string v0, "off: "

    const-class v1, LX96Big508;

    monitor-enter v1

    :try_start_0
    sget v2, LX96Big508;->mode:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-gez v2, :cond_0

    monitor-exit v1

    return-void

    :cond_0
    const/4 v2, -0x1

    :try_start_1
    sput v2, LX96Big508;->mode:I

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", the app starts anew with the old ER"

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v0

    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    const-string v2, "why"

    invoke-interface {v0, v2, p0}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "open"

    const-string v2, ""

    invoke-interface {p0, v0, v2}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    invoke-interface {p0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    invoke-static {}, LX96Big508;->again()V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit v1

    return-void

    :catchall_0
    move-exception p0

    :try_start_2
    monitor-exit v1
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    throw p0
.end method

.method static report([B)Ljava/util/List;
    .locals 11
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "([B)",
            "Ljava/util/List<",
            "Ljava/lang/String;",
            ">;"
        }
    .end annotation

    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    new-instance v0, Ljava/io/ByteArrayOutputStream;

    invoke-direct {v0}, Ljava/io/ByteArrayOutputStream;-><init>()V

    new-instance v1, Ljava/util/ArrayList;

    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    const-string v2, "http://ns.adobe.com/xmp/extension/"

    const-string v3, "ISO-8859-1"

    invoke-virtual {v2, v3}, Ljava/lang/String;->getBytes(Ljava/lang/String;)[B

    move-result-object v2

    const/4 v4, 0x2

    :goto_0
    add-int/lit8 v5, v4, 0x4

    array-length v6, p0

    if-ge v5, v6, :cond_1

    aget-byte v6, p0, v4

    const/16 v7, 0xff

    and-int/2addr v6, v7

    if-ne v6, v7, :cond_1

    add-int/lit8 v6, v4, 0x1

    aget-byte v6, p0, v6

    and-int/lit16 v8, v6, 0xff

    const/16 v9, 0xda

    if-eq v8, v9, :cond_1

    add-int/lit8 v8, v4, 0x2

    aget-byte v9, p0, v8

    and-int/2addr v9, v7

    shl-int/lit8 v9, v9, 0x8

    add-int/lit8 v10, v4, 0x3

    aget-byte v10, p0, v10

    and-int/2addr v7, v10

    or-int/2addr v7, v9

    and-int/lit16 v6, v6, 0xff

    const/16 v9, 0xe1

    if-ne v6, v9, :cond_0

    const/16 v6, 0x4d

    if-le v7, v6, :cond_0

    add-int/2addr v8, v7

    array-length v6, p0

    if-gt v8, v6, :cond_0

    array-length v6, v2

    add-int/2addr v6, v5

    invoke-static {p0, v5, v6}, Ljava/util/Arrays;->copyOfRange([BII)[B

    move-result-object v5

    invoke-static {v5, v2}, Ljava/util/Arrays;->equals([B[B)Z

    move-result v5

    if-eqz v5, :cond_0

    add-int/lit8 v5, v4, 0x4f

    add-int/lit8 v6, v7, -0x4d

    invoke-virtual {v0, p0, v5, v6}, Ljava/io/ByteArrayOutputStream;->write([BII)V

    :cond_0
    add-int/lit8 v7, v7, 0x2

    add-int/2addr v4, v7

    goto :goto_0

    :cond_1
    invoke-virtual {v0, v3}, Ljava/io/ByteArrayOutputStream;->toString(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    const-string v2, "HdrPlusMakernote=\""

    invoke-virtual {p0, v2}, Ljava/lang/String;->indexOf(Ljava/lang/String;)I

    move-result v2

    if-gez v2, :cond_2

    const-string p0, "no report of GCam in the photo"

    invoke-interface {v1, p0}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    return-object v1

    :cond_2
    add-int/lit8 v2, v2, 0x12

    invoke-static {}, Ljava/util/Base64;->getMimeDecoder()Ljava/util/Base64$Decoder;

    move-result-object v4

    const/16 v5, 0x22

    invoke-virtual {p0, v5, v2}, Ljava/lang/String;->indexOf(II)I

    move-result v5

    invoke-virtual {p0, v2, v5}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object p0

    invoke-virtual {v4, p0}, Ljava/util/Base64$Decoder;->decode(Ljava/lang/String;)[B

    move-result-object p0

    array-length v2, p0

    add-int/lit8 v4, v2, -0x5

    add-int/lit8 v2, v2, 0x2

    and-int/lit8 v2, v2, -0x8

    invoke-static {v2}, Ljava/nio/ByteBuffer;->allocate(I)Ljava/nio/ByteBuffer;

    move-result-object v2

    sget-object v5, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    invoke-virtual {v2, v5}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v2

    const/4 v5, 0x5

    invoke-virtual {v2, p0, v5, v4}, Ljava/nio/ByteBuffer;->put([BII)Ljava/nio/ByteBuffer;

    const/4 p0, 0x0

    const-wide v5, 0x2515606b4a7791cdL

    move v7, p0

    :goto_1
    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->capacity()I

    move-result v8

    if-ge v7, v8, :cond_3

    const/16 v8, 0xc

    ushr-long v8, v5, v8

    xor-long/2addr v5, v8

    const/16 v8, 0x19

    shl-long v8, v5, v8

    xor-long/2addr v5, v8

    const/16 v8, 0x1b

    ushr-long v8, v5, v8

    xor-long/2addr v5, v8

    const-wide v8, 0x2545f4914f6cdd1dL

    mul-long/2addr v5, v8

    invoke-virtual {v2, v7}, Ljava/nio/ByteBuffer;->getLong(I)J

    move-result-wide v8

    xor-long/2addr v8, v5

    invoke-virtual {v2, v7, v8, v9}, Ljava/nio/ByteBuffer;->putLong(IJ)Ljava/nio/ByteBuffer;

    add-int/lit8 v7, v7, 0x8

    goto :goto_1

    :cond_3
    invoke-virtual {v0}, Ljava/io/ByteArrayOutputStream;->reset()V

    new-instance v5, Ljava/util/zip/GZIPInputStream;

    new-instance v6, Ljava/io/ByteArrayInputStream;

    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->array()[B

    move-result-object v2

    invoke-direct {v6, v2, p0, v4}, Ljava/io/ByteArrayInputStream;-><init>([BII)V

    invoke-direct {v5, v6}, Ljava/util/zip/GZIPInputStream;-><init>(Ljava/io/InputStream;)V

    const/16 v2, 0x2000

    :try_start_0
    new-array v2, v2, [B

    :goto_2
    invoke-virtual {v5, v2}, Ljava/io/InputStream;->read([B)I

    move-result v4

    if-lez v4, :cond_4

    invoke-virtual {v0, v2, p0, v4}, Ljava/io/ByteArrayOutputStream;->write([BII)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_2

    :cond_4
    invoke-virtual {v5}, Ljava/io/InputStream;->close()V

    invoke-virtual {v0, v3}, Ljava/io/ByteArrayOutputStream;->toString(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "GCam, ms:"

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    const-string v3, "\n"

    invoke-virtual {v0, v3}, Ljava/lang/String;->split(Ljava/lang/String;)[Ljava/lang/String;

    move-result-object v0

    array-length v3, v0

    move v4, p0

    :goto_3
    if-ge v4, v3, :cond_9

    aget-object v5, v0, v4

    invoke-virtual {v5}, Ljava/lang/String;->trim()Ljava/lang/String;

    move-result-object v5

    const-string v6, "  "

    invoke-virtual {v5, v6}, Ljava/lang/String;->lastIndexOf(Ljava/lang/String;)I

    move-result v6

    const-string v7, " ms"

    invoke-virtual {v5, v7}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z

    move-result v7

    if-eqz v7, :cond_5

    if-lez v6, :cond_5

    :try_start_1
    invoke-virtual {v5}, Ljava/lang/String;->length()I

    move-result v7

    add-int/lit8 v7, v7, -0x3

    invoke-virtual {v5, v6, v7}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object v7

    invoke-virtual {v7}, Ljava/lang/String;->trim()Ljava/lang/String;

    move-result-object v7

    invoke-static {v7}, Ljava/lang/Double;->parseDouble(Ljava/lang/String;)D

    move-result-wide v7

    const-wide/high16 v9, 0x4069000000000000L    # 200.0

    cmpl-double v9, v7, v9

    if-ltz v9, :cond_8

    const/16 v9, 0x20

    invoke-virtual {v2, v9}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    invoke-virtual {v5, p0, v6}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object v5

    invoke-virtual {v5}, Ljava/lang/String;->trim()Ljava/lang/String;

    move-result-object v5

    invoke-virtual {v2, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v9}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    invoke-static {v7, v8}, Ljava/lang/Math;->round(D)J

    move-result-wide v5

    invoke-virtual {v2, v5, v6}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const/16 v5, 0x3b

    invoke-virtual {v2, v5}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;
    :try_end_1
    .catch Ljava/lang/NumberFormatException; {:try_start_1 .. :try_end_1} :catch_0

    goto :goto_5

    :cond_5
    sget-object v6, LX96Big508;->ABOUT:[Ljava/lang/String;

    array-length v7, v6

    move v8, p0

    :goto_4
    if-ge v8, v7, :cond_8

    aget-object v9, v6, v8

    invoke-virtual {v5, v9}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v9

    if-eqz v9, :cond_7

    invoke-interface {v1}, Ljava/util/List;->size()I

    move-result v9

    const/16 v10, 0x28

    if-ge v9, v10, :cond_7

    invoke-virtual {v5}, Ljava/lang/String;->length()I

    move-result v6

    const/16 v7, 0xc8

    if-le v6, v7, :cond_6

    invoke-virtual {v5, p0, v7}, Ljava/lang/String;->substring(II)Ljava/lang/String;

    move-result-object v5

    :cond_6
    new-instance v6, Ljava/lang/StringBuilder;

    const-string v7, "GCam: "

    invoke-direct {v6, v7}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    invoke-interface {v1, v5}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    goto :goto_5

    :cond_7
    add-int/lit8 v8, v8, 0x1

    goto :goto_4

    :catch_0
    :cond_8
    :goto_5
    add-int/lit8 v4, v4, 0x1

    goto/16 :goto_3

    :cond_9
    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-interface {v1, p0, v0}, Ljava/util/List;->add(ILjava/lang/Object;)V

    return-object v1

    :catchall_0
    move-exception p0

    :try_start_2
    invoke-virtual {v5}, Ljava/io/InputStream;->close()V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    goto :goto_6

    :catchall_1
    move-exception v0

    invoke-virtual {p0, v0}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_6
    throw p0
.end method

.method static rgb(JIIIIII)Z
    .locals 26

    move/from16 v1, p2

    move/from16 v2, p3

    move/from16 v3, p4

    move/from16 v4, p5

    move/from16 v5, p6

    move/from16 v6, p7

    const-string v7, "shadow curve: "

    const-string v0, " "

    sget-object v8, LX96Big508;->shot:LX96Big508$Shot;

    const/4 v9, 0x3

    const/4 v10, 0x1

    if-eqz v8, :cond_1

    iget v11, v8, LX96Big508$Shot;->phase:I

    if-ne v11, v9, :cond_1

    iput-boolean v10, v8, LX96Big508$Shot;->made:Z

    iput v1, v8, LX96Big508$Shot;->w:I

    iput v2, v8, LX96Big508$Shot;->h:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v11

    iget-wide v13, v8, LX96Big508$Shot;->t0:J

    sub-long/2addr v11, v13

    new-instance v13, Ljava/lang/StringBuilder;

    const-string v14, "GCam\'s picture: "

    invoke-direct {v13, v14}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v13, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v14, "x"

    invoke-virtual {v13, v14}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v14, " after "

    invoke-virtual {v13, v14}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13, v11, v12}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v11, " ms"

    invoke-virtual {v13, v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v13}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v11

    invoke-static {v11}, LX96Big508;->say(Ljava/lang/String;)V

    iget v11, v8, LX96Big508$Shot;->given:I

    iget v12, v8, LX96Big508$Shot;->good:I

    if-lt v11, v12, :cond_0

    iget v11, v8, LX96Big508$Shot;->back:I

    iget v12, v8, LX96Big508$Shot;->given:I

    if-ge v11, v12, :cond_1

    :cond_0
    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v11

    new-instance v12, LX96Big508$7;

    invoke-direct {v12, v8}, LX96Big508$7;-><init>(LX96Big508$Shot;)V

    invoke-virtual {v11, v12}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    :cond_1
    int-to-long v11, v1

    int-to-long v13, v2

    mul-long/2addr v11, v13

    const-wide/32 v13, 0x5f5e100

    cmp-long v8, v11, v13

    const/4 v11, 0x0

    if-gez v8, :cond_2

    return v11

    :cond_2
    :try_start_0
    invoke-static/range {p2 .. p3}, Ljava/lang/Math;->max(II)I

    move-result v8

    invoke-static/range {p2 .. p3}, Ljava/lang/Math;->min(II)I

    move-result v12

    const/16 v13, 0x3fc0

    if-ne v8, v13, :cond_4

    const/16 v8, 0x2fe0

    if-eq v12, v8, :cond_3

    const/16 v8, 0x3000

    if-ne v12, v8, :cond_4

    :cond_3
    if-ne v3, v9, :cond_4

    if-ne v5, v10, :cond_4

    if-ne v6, v9, :cond_4

    mul-int/lit8 v8, v1, 0x3

    if-ne v4, v8, :cond_4

    invoke-static {}, Lacquire;->he200()Z

    move-result v8

    if-nez v8, :cond_4

    move v8, v10

    goto :goto_0

    :cond_4
    move v8, v11

    :goto_0
    if-eqz v8, :cond_6

    move v9, v11

    :goto_1
    const/4 v13, 0x4

    if-ge v11, v13, :cond_5

    mul-int/lit8 v9, v9, 0xa

    int-to-long v13, v11

    const-wide/16 v15, 0x5fa0

    mul-long/2addr v13, v15

    div-int/lit8 v15, v12, 0x2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    move/from16 v16, v10

    move/from16 v17, v11

    int-to-long v10, v15

    mul-long/2addr v13, v10

    add-long v18, p0, v13

    :try_start_1
    div-int/lit8 v21, v12, 0x2

    const/16 v24, 0x1

    const/16 v25, 0x3

    const/16 v20, 0x1fe0

    const/16 v22, 0x3

    const/16 v23, 0x5fa0

    invoke-static/range {v18 .. v25}, LX96Lift154;->apply(JIIIIII)I

    move-result v10

    add-int/2addr v9, v10

    add-int/lit8 v11, v17, 0x1

    move/from16 v10, v16

    goto :goto_1

    :cond_5
    move v11, v9

    :cond_6
    move/from16 v16, v10

    if-eqz v8, :cond_7

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0, v11}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    goto :goto_2

    :cond_7
    invoke-static {}, Lacquire;->he200()Z

    move-result v8

    if-eqz v8, :cond_8

    const-string v0, "none, as in every HDR+ Enhanced photo"

    goto :goto_2

    :cond_8
    new-instance v8, Ljava/lang/StringBuilder;

    invoke-direct {v8}, Ljava/lang/StringBuilder;-><init>()V

    const-string v9, "not for "

    invoke-virtual {v8, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    :goto_2
    new-instance v8, Ljava/lang/StringBuilder;

    invoke-direct {v8}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v8, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    goto :goto_4

    :catchall_0
    move-exception v0

    goto :goto_3

    :catchall_1
    move-exception v0

    move/from16 v16, v10

    :goto_3
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v8, Ljava/lang/StringBuilder;

    invoke-direct {v8, v7}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :goto_4
    invoke-static/range {p0 .. p7}, LX96Big511;->go(JIIIIII)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    return v16
.end method

.method static rim(Ljava/nio/ByteBuffer;II)I
    .locals 22

    const/4 v0, 0x2

    new-array v1, v0, [I

    const/4 v2, 0x1

    const/16 v3, 0x10

    aput v3, v1, v2

    const/4 v4, 0x0

    const/16 v5, 0x20

    aput v5, v1, v4

    sget-object v6, Ljava/lang/Double;->TYPE:Ljava/lang/Class;

    invoke-static {v6, v1}, Ljava/lang/reflect/Array;->newInstance(Ljava/lang/Class;[I)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, [[D

    move v6, v4

    move v7, v6

    :goto_0
    if-ge v6, v3, :cond_6

    new-array v8, v5, [D

    new-array v9, v0, [D

    move v10, v4

    :goto_1
    const/16 v11, 0x3c

    if-ge v10, v11, :cond_1

    int-to-long v11, v6

    const-wide/16 v13, 0x3c

    mul-long/2addr v11, v13

    int-to-long v13, v10

    add-long/2addr v11, v13

    move/from16 v13, p2

    int-to-long v14, v13

    mul-long/2addr v11, v14

    const-wide/16 v14, 0x3c0

    div-long/2addr v11, v14

    long-to-int v11, v11

    and-int/lit8 v11, v11, -0x2

    move v12, v4

    :goto_2
    if-ge v12, v5, :cond_0

    aget-wide v14, v8, v12

    mul-int v16, v11, p1

    move/from16 v17, v2

    add-int/lit16 v2, v12, 0x3fa0

    mul-int/2addr v2, v0

    add-int v2, v16, v2

    move/from16 v16, v4

    move-object/from16 v4, p0

    invoke-virtual {v4, v2}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v2

    const v18, 0xffff

    and-int v2, v2, v18

    add-int/lit8 v2, v2, -0x40

    move/from16 v18, v0

    move-object/from16 v19, v1

    int-to-double v0, v2

    add-double/2addr v14, v0

    aput-wide v14, v8, v12

    add-int/lit8 v12, v12, 0x1

    move/from16 v4, v16

    move/from16 v2, v17

    move/from16 v0, v18

    move-object/from16 v1, v19

    goto :goto_2

    :cond_0
    move/from16 v18, v0

    move-object/from16 v19, v1

    move/from16 v17, v2

    move/from16 v16, v4

    move-object/from16 v4, p0

    add-int/lit8 v10, v10, 0x1

    move/from16 v4, v16

    goto :goto_1

    :cond_1
    move/from16 v13, p2

    move/from16 v18, v0

    move-object/from16 v19, v1

    move/from16 v17, v2

    move/from16 v16, v4

    move-object/from16 v4, p0

    move/from16 v0, v16

    :goto_3
    if-ge v0, v3, :cond_2

    and-int/lit8 v1, v0, 0x1

    aget-wide v10, v9, v1

    aget-wide v14, v8, v0

    const-wide/high16 v20, 0x4020000000000000L    # 8.0

    div-double v14, v14, v20

    add-double/2addr v10, v14

    aput-wide v10, v9, v1

    add-int/lit8 v0, v0, 0x1

    goto :goto_3

    :cond_2
    aget-wide v0, v9, v16

    const-wide v10, 0x4066800000000000L    # 180.0

    cmpg-double v0, v0, v10

    if-ltz v0, :cond_5

    aget-wide v0, v9, v17

    cmpg-double v0, v0, v10

    if-gez v0, :cond_3

    goto :goto_5

    :cond_3
    move/from16 v0, v16

    :goto_4
    if-ge v0, v5, :cond_4

    aget-object v1, v19, v0

    aget-wide v10, v8, v0

    and-int/lit8 v2, v0, 0x1

    aget-wide v14, v9, v2

    div-double/2addr v10, v14

    aput-wide v10, v1, v7

    add-int/lit8 v0, v0, 0x1

    goto :goto_4

    :cond_4
    add-int/lit8 v7, v7, 0x1

    :cond_5
    :goto_5
    add-int/lit8 v6, v6, 0x1

    move/from16 v4, v16

    move/from16 v2, v17

    move/from16 v0, v18

    move-object/from16 v1, v19

    goto/16 :goto_0

    :cond_6
    move/from16 v18, v0

    move-object/from16 v19, v1

    move/from16 v17, v2

    move/from16 v16, v4

    const/4 v0, 0x3

    if-ge v7, v0, :cond_7

    return v16

    :cond_7
    move/from16 v0, v16

    :goto_6
    const/16 v1, 0xa

    if-ge v0, v1, :cond_9

    rsub-int/lit8 v2, v0, 0x1f

    aget-object v2, v19, v2

    invoke-static {v2, v7}, Ljava/util/Arrays;->copyOf([DI)[D

    move-result-object v2

    invoke-static {v2}, Ljava/util/Arrays;->sort([D)V

    div-int/lit8 v3, v7, 0x2

    aget-wide v2, v2, v3

    const-wide v4, 0x3fee147ae147ae14L    # 0.94

    cmpl-double v2, v2, v4

    if-lez v2, :cond_8

    goto :goto_7

    :cond_8
    add-int/lit8 v0, v0, 0x1

    goto :goto_6

    :cond_9
    :goto_7
    move/from16 v2, v18

    if-lt v0, v2, :cond_b

    if-ne v0, v1, :cond_a

    goto :goto_8

    :cond_a
    add-int/lit8 v0, v0, 0x1

    and-int/lit8 v0, v0, -0x2

    return v0

    :cond_b
    :goto_8
    return v16
.end method

.method private static room(LX96Big508$Shot;)D
    .locals 18

    move-object/from16 v0, p0

    const/4 v1, 0x0

    sput-object v1, LX96Big508;->lit:[D

    iget v8, v0, LX96Big508$Shot;->iso:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    sget-wide v3, LX96Big508;->starAt:J

    sub-long/2addr v1, v3

    sget-wide v4, LX96Big508;->starLight:J

    move-wide v6, v1

    sget-wide v2, LX96Big508;->star:D

    const-string v1, "x96_200light510_off.txt"

    invoke-static {v1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v9

    const/4 v11, 0x0

    if-nez v9, :cond_1

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v9

    const-string v12, "dim"

    invoke-interface {v9, v12, v11}, Landroid/content/SharedPreferences;->getBoolean(Ljava/lang/String;Z)Z

    move-result v9

    if-eqz v9, :cond_0

    goto :goto_0

    :cond_0
    move v9, v11

    goto :goto_1

    :cond_1
    :goto_0
    const/4 v9, 0x1

    :goto_1
    const-wide/high16 v12, 0x3ff0000000000000L    # 1.0

    const-wide/16 v14, 0xbb8

    if-nez v9, :cond_5

    cmp-long v16, v6, v14

    if-gtz v16, :cond_5

    const/16 v16, 0x1

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v10

    move/from16 v17, v11

    const-string v11, "X96MANUALNS"

    invoke-interface {v10, v11}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v10

    if-eqz v10, :cond_2

    goto :goto_3

    :cond_2
    iget-wide v6, v0, LX96Big508$Shot;->et:J

    const-string v9, "5"

    iget-object v10, v0, LX96Big508$Shot;->cam:Ljava/lang/String;

    invoke-virtual {v9, v10}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v9

    invoke-static/range {v2 .. v9}, LX96Big508;->more(DJJIZ)D

    move-result-wide v6

    cmpl-double v9, v6, v12

    if-lez v9, :cond_3

    iget-wide v10, v0, LX96Big508$Shot;->et:J

    long-to-double v10, v10

    mul-double/2addr v10, v6

    invoke-static {v10, v11}, Ljava/lang/Math;->round(D)J

    move-result-wide v10

    long-to-double v10, v10

    const/4 v12, 0x2

    new-array v12, v12, [D

    aput-wide v10, v12, v17

    aput-wide v6, v12, v16

    sput-object v12, LX96Big508;->lit:[D

    :cond_3
    sget-object v10, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v2, v3}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v2

    long-to-double v3, v4

    const-wide v11, 0x4187d78400000000L    # 5.0E7

    div-double/2addr v3, v11

    invoke-static {v3, v4}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v3

    iget-wide v4, v0, LX96Big508$Shot;->et:J

    long-to-double v4, v4

    div-double/2addr v4, v11

    int-to-double v11, v8

    mul-double/2addr v4, v11

    invoke-static {v4, v5}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v0

    if-lez v9, :cond_4

    sget-object v4, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {v6, v7}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v5

    filled-new-array {v5}, [Ljava/lang/Object;

    move-result-object v5

    const-string v8, "the frames get %.2f x that"

    invoke-static {v4, v8, v5}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v4

    goto :goto_2

    :cond_4
    const-string v4, "no more"

    :goto_2
    filled-new-array {v2, v3, v0, v4, v1}, [Ljava/lang/Object;

    move-result-object v0

    const-string v1, "light: the brightest thousandth of the viewfinder is at %.2f of what a pixel holds, with %.2f ms at ISO 50; GCam plans %.2f ms: %s; off: %s"

    invoke-static {v10, v1, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    return-wide v6

    :cond_5
    :goto_3
    if-eqz v9, :cond_6

    const-string v0, "more is switched off"

    goto :goto_4

    :cond_6
    cmp-long v0, v6, v14

    if-lez v0, :cond_7

    const-string v0, "viewfinder not looked at"

    goto :goto_4

    :cond_7
    const-string v0, "set by hand"

    :goto_4
    const-string v1, "light: as planned, "

    invoke-virtual {v1, v0}, Ljava/lang/String;->concat(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    return-wide v12
.end method

.method private static row([S[SII)I
    .locals 11

    const v0, -0x61c8864f

    mul-int/2addr p3, v0

    const v0, 0x3c6ef372

    add-int/2addr p3, v0

    shr-int/lit8 v0, p3, 0x10

    const v1, 0x2c1b3c6d

    mul-int/2addr v1, p3

    shr-int/lit8 v1, v1, 0x10

    const/4 v2, 0x0

    move v3, v2

    :goto_0
    add-int/lit8 v4, v2, 0x1

    array-length v5, p0

    if-ge v4, v5, :cond_0

    aget-short v5, p0, v2

    const v6, 0xffff

    and-int/2addr v5, v6

    const/16 v7, 0x3ff

    invoke-static {v5, v7}, Ljava/lang/Math;->min(II)I

    move-result v5

    aget-short v8, p0, v4

    and-int/2addr v6, v8

    invoke-static {v6, v7}, Ljava/lang/Math;->min(II)I

    move-result v6

    invoke-static {v5, v6}, Ljava/lang/Math;->max(II)I

    move-result v7

    invoke-static {v3, v7}, Ljava/lang/Math;->max(II)I

    move-result v3

    const v7, 0x19660d

    mul-int/2addr p3, v7

    const v8, 0x3c6ef35f

    add-int/2addr p3, v8

    add-int/lit8 v5, v5, -0x40

    mul-int/2addr v5, p2

    add-int/2addr v5, v0

    const v0, 0x8000

    add-int v9, v5, v0

    shr-int/lit8 v10, p3, 0x11

    add-int/2addr v9, v10

    shr-int/lit8 v9, v9, 0x10

    shl-int/lit8 v10, v9, 0x10

    sub-int/2addr v5, v10

    add-int/lit8 v9, v9, 0x40

    int-to-short v9, v9

    aput-short v9, p1, v2

    mul-int/2addr p3, v7

    add-int/2addr p3, v8

    add-int/lit8 v6, v6, -0x40

    mul-int/2addr v6, p2

    add-int/2addr v6, v1

    add-int/2addr v0, v6

    shr-int/lit8 v1, p3, 0x11

    add-int/2addr v0, v1

    shr-int/lit8 v0, v0, 0x10

    shl-int/lit8 v1, v0, 0x10

    sub-int v1, v6, v1

    add-int/lit8 v0, v0, 0x40

    int-to-short v0, v0

    aput-short v0, p1, v4

    add-int/lit8 v2, v2, 0x2

    move v0, v5

    goto :goto_0

    :cond_0
    return v3
.end method

.method static said(Landroid/hardware/camera2/CaptureResult;Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;
    .locals 7
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "(",
            "Landroid/hardware/camera2/CaptureResult;",
            "Landroid/hardware/camera2/CaptureResult$Key<",
            "*>;)",
            "Ljava/lang/Object;"
        }
    .end annotation

    invoke-virtual {p0, p1}, Landroid/hardware/camera2/CaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    if-eqz p0, :cond_6

    invoke-static {}, LX96Big508;->on()Z

    move-result v0

    if-nez v0, :cond_0

    goto/16 :goto_2

    :cond_0
    sget-object v0, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_GAINS:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    const/4 v1, 0x0

    if-nez v0, :cond_5

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->COLOR_CORRECTION_TRANSFORM:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-nez v0, :cond_5

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->STATISTICS_LENS_SHADING_CORRECTION_MAP:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_1

    goto :goto_1

    :cond_1
    sget-object v0, Landroid/hardware/camera2/CaptureResult;->CONTROL_POST_RAW_SENSITIVITY_BOOST:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_2

    move-object p1, p0

    check-cast p1, Ljava/lang/Integer;

    invoke-virtual {p1}, Ljava/lang/Integer;->intValue()I

    move-result p1

    const/16 v0, 0x64

    if-ge p1, v0, :cond_6

    return-object v1

    :cond_2
    sget-object v0, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_3

    sget-object p1, LX96Big508;->lit:[D

    invoke-static {p0, p1}, LX96Big508;->lifted(Ljava/lang/Object;[D)Z

    move-result v0

    if-eqz v0, :cond_6

    check-cast p0, Ljava/lang/Long;

    invoke-virtual {p0}, Ljava/lang/Long;->longValue()J

    move-result-wide v0

    long-to-double v0, v0

    const/4 p0, 0x1

    aget-wide p0, p1, p0

    div-double/2addr v0, p0

    invoke-static {v0, v1}, Ljava/lang/Math;->round(D)J

    move-result-wide p0

    invoke-static {p0, p1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object p0

    return-object p0

    :cond_3
    sget-object v0, Landroid/hardware/camera2/CaptureResult;->SENSOR_NOISE_PROFILE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p1, v0}, Ljava/lang/Object;->equals(Ljava/lang/Object;)Z

    move-result p1

    if-eqz p1, :cond_6

    move-object p1, p0

    check-cast p1, [Ljava/lang/Object;

    array-length v0, p1

    const/4 v2, 0x0

    :goto_0
    if-ge v2, v0, :cond_6

    aget-object v3, p1, v2

    check-cast v3, Landroid/util/Pair;

    iget-object v3, v3, Landroid/util/Pair;->first:Ljava/lang/Object;

    check-cast v3, Ljava/lang/Double;

    invoke-virtual {v3}, Ljava/lang/Double;->doubleValue()D

    move-result-wide v3

    const-wide/16 v5, 0x0

    cmpl-double v3, v3, v5

    if-gtz v3, :cond_4

    return-object v1

    :cond_4
    add-int/lit8 v2, v2, 0x1

    goto :goto_0

    :cond_5
    :goto_1
    return-object v1

    :cond_6
    :goto_2
    return-object p0
.end method

.method private static same([BI[BI)Z
    .locals 4

    const/4 v0, 0x0

    move v1, v0

    :goto_0
    const/16 v2, 0x100

    if-ge v1, v2, :cond_1

    add-int v2, p1, v1

    aget-byte v2, p0, v2

    add-int v3, p3, v1

    aget-byte v3, p2, v3

    if-eq v2, v3, :cond_0

    return v0

    :cond_0
    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_1
    const/4 p0, 0x1

    return p0
.end method

.method static say(Ljava/lang/String;)V
    .locals 2

    const-string v0, "X96_513 "

    :try_start_0
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    return-void
.end method

.method static seamless(Landroid/hardware/camera2/TotalCaptureResult;)Ljava/lang/String;
    .locals 3

    :try_start_0
    new-instance v0, Landroid/hardware/camera2/CaptureResult$Key;

    const-string v1, "vcf.parameter.seamlessMode"

    const-class v2, Ljava/lang/Integer;

    invoke-direct {v0, v1, v2}, Landroid/hardware/camera2/CaptureResult$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {p0, v0}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object p0

    :catchall_0
    const-string p0, "?"

    return-object p0
.end method

.method public static seen(Ljava/lang/Object;)V
    .locals 2

    :try_start_0
    check-cast p0, Landroid/media/ImageReader;

    invoke-virtual {p0}, Landroid/media/ImageReader;->getImageFormat()I

    move-result v0

    const/16 v1, 0x20

    if-ne v0, v1, :cond_1

    invoke-virtual {p0}, Landroid/media/ImageReader;->getWidth()I

    move-result v0

    const/16 v1, 0xff0

    if-ne v0, v1, :cond_1

    invoke-virtual {p0}, Landroid/media/ImageReader;->getHeight()I

    move-result v0

    const/16 v1, 0xbf8

    if-ne v0, v1, :cond_0

    sput-object p0, LX96Big508;->small35:Landroid/media/ImageReader;

    return-void

    :cond_0
    invoke-virtual {p0}, Landroid/media/ImageReader;->getHeight()I

    move-result v0

    const/16 v1, 0xc00

    if-ne v0, v1, :cond_1

    sput-object p0, LX96Big508;->small85:Landroid/media/ImageReader;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    :cond_1
    return-void
.end method

.method static set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V
    .locals 2

    :try_start_0
    new-instance v0, Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {p2}, Ljava/lang/Object;->getClass()Ljava/lang/Class;

    move-result-object v1

    invoke-direct {v0, p1, v1}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {p0, v0, p2}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p2, Ljava/lang/StringBuilder;

    const-string v0, "key "

    invoke-direct {p2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ": "

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->once(Ljava/lang/String;)V

    return-void
.end method

.method static slow(J)J
    .locals 2

    invoke-static {}, LX96Big508;->on()Z

    move-result v0

    if-eqz v0, :cond_0

    const-wide/32 v0, 0xea60

    add-long/2addr p0, v0

    :cond_0
    return-wide p0
.end method

.method private static small(Ljava/lang/String;)Landroid/view/Surface;
    .locals 1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    sget-object p0, LX96Big508;->small35:Landroid/media/ImageReader;

    goto :goto_0

    :cond_0
    sget-object p0, LX96Big508;->small85:Landroid/media/ImageReader;

    :goto_0
    const/4 v0, 0x0

    if-nez p0, :cond_1

    return-object v0

    :cond_1
    :try_start_0
    invoke-virtual {p0}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object p0

    :catchall_0
    return-object v0
.end method

.method static steady(JIDZ)J
    .locals 6

    long-to-double v0, p0

    int-to-double v2, p2

    mul-double/2addr v2, v0

    const-wide/high16 v4, 0x4049000000000000L    # 50.0

    div-double/2addr v2, v4

    if-eqz p5, :cond_0

    const-wide v4, 0x417312d000000000L    # 2.0E7

    goto :goto_0

    :cond_0
    const-wide v4, 0x417c9c3800000000L    # 3.0E7

    :goto_0
    invoke-static {v2, v3, v4, v5}, Ljava/lang/Math;->min(DD)D

    move-result-wide v2

    const-wide v4, 0x3fef5c28f5c28f5cL    # 0.98

    mul-double/2addr v4, p3

    cmpl-double p2, v2, v4

    if-ltz p2, :cond_1

    div-double/2addr v2, p3

    const-wide v4, 0x3f947ae147ae147bL    # 0.02

    add-double/2addr v2, v4

    invoke-static {v2, v3}, Ljava/lang/Math;->floor(D)D

    move-result-wide v2

    mul-double/2addr v2, p3

    :cond_1
    const-wide/high16 p2, 0x3ff4000000000000L    # 1.25

    mul-double/2addr v0, p2

    cmpl-double p2, v2, v0

    if-ltz p2, :cond_2

    invoke-static {v2, v3}, Ljava/lang/Math;->round(D)J

    move-result-wide p0

    :cond_2
    return-wide p0
.end method

.method static still(Ljava/lang/Object;)Z
    .locals 8

    invoke-static {}, LX96Big508;->on()Z

    move-result v0

    const/4 v1, 0x0

    invoke-static {v1}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    if-nez v0, :cond_0

    return v1

    :cond_0
    check-cast p0, Landroid/hardware/camera2/CaptureRequest$Builder;

    sget-boolean v0, LX96Big508;->raw:Z

    const/4 v3, 0x1

    if-eqz v0, :cond_2

    sget-object v0, LX96Big508;->VIVO:[Ljava/lang/String;

    array-length v2, v0

    move v4, v1

    :goto_0
    if-ge v4, v2, :cond_1

    aget-object v5, v0, v4

    new-instance v6, Landroid/hardware/camera2/CaptureRequest$Key;

    const-class v7, Ljava/lang/Integer;

    invoke-direct {v6, v5, v7}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    const/4 v5, 0x0

    invoke-virtual {p0, v6, v5}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    add-int/lit8 v4, v4, 0x1

    goto :goto_0

    :cond_1
    const-string v0, "vivo.control.forceSensorMode"

    filled-new-array {v1}, [I

    move-result-object v1

    invoke-static {p0, v0, v1}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    sput-object p0, LX96Big508;->built:Landroid/hardware/camera2/CaptureRequest$Builder;

    return v3

    :cond_2
    sget-object v0, LX96Big508;->KEY:[Ljava/lang/String;

    aget-object v0, v0, v1

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    invoke-static {p0, v0, v1}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v0, "vivo.control.camera_scenery_pro"

    invoke-static {v3}, Ljava/lang/Byte;->valueOf(B)Ljava/lang/Byte;

    move-result-object v1

    invoke-static {p0, v0, v1}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v0, "vivo.control.onlyDng"

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    invoke-static {p0, v0, v1}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v0, "vivo.control.isCapture"

    invoke-static {p0, v0, v2}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v0, "vivo.control.sensorMode"

    invoke-static {p0, v0, v2}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v0, "vivo.control.isUpscale"

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    invoke-static {p0, v0, v1}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v0, "vivo.control.isPAPNeeded"

    invoke-static {v3}, Ljava/lang/Byte;->valueOf(B)Ljava/lang/Byte;

    move-result-object v1

    invoke-static {p0, v0, v1}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    sput-object p0, LX96Big508;->built:Landroid/hardware/camera2/CaptureRequest$Builder;

    return v3
.end method

.method static tell(Ljava/lang/String;)V
    .locals 2

    :try_start_0
    new-instance v0, Landroid/os/Handler;

    invoke-static {}, Landroid/os/Looper;->getMainLooper()Landroid/os/Looper;

    move-result-object v1

    invoke-direct {v0, v1}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    new-instance v1, LX96Big508$10;

    invoke-direct {v1, p0}, LX96Big508$10;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    return-void
.end method

.method private static tidy(LX96Big508$Shot;)V
    .locals 5

    const-string v0, "MemAvailable:"

    :try_start_0
    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v1

    const-string v2, "X96Q"

    invoke-interface {v1, v2}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v1

    instance-of v2, v1, Ljava/util/Queue;

    if-eqz v2, :cond_0

    iget-object v2, p0, LX96Big508$Shot;->gen:Ljava/lang/Object;

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v3

    const-string v4, "X96GEN150"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    if-ne v2, v3, :cond_0

    :goto_0
    move-object v2, v1

    check-cast v2, Ljava/util/Queue;

    invoke-interface {v2}, Ljava/util/Queue;->poll()Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Lpng;

    if-eqz v2, :cond_0

    invoke-virtual {v2}, Lpng;->close()V

    const-string v2, "a frame GCam did not take is closed"

    invoke-static {v2}, LX96Big508;->say(Ljava/lang/String;)V

    goto :goto_0

    :cond_0
    iget-object v1, p0, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    if-eqz v1, :cond_1

    invoke-static {v0}, LX96Big508;->mem(Ljava/lang/String;)J

    move-result-wide v1

    iget-object p0, p0, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    invoke-virtual {p0}, Landroid/media/ImageReader;->discardFreeBuffers()V

    invoke-static {v0}, LX96Big508;->mem(Ljava/lang/String;)J

    move-result-wide v3

    new-instance p0, Ljava/lang/StringBuilder;

    invoke-direct {p0}, Ljava/lang/StringBuilder;-><init>()V

    const-string v0, "memory of the frames given back: "

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " -> "

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v3, v4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " MB free"

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "give back: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_1
    return-void
.end method

.method static tile(Ljava/lang/String;)Ljava/lang/String;
    .locals 3

    :try_start_0
    const-string v0, "ER"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_0

    const-string v0, "x96_200mp508_off.txt"

    invoke-static {v0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v0

    if-nez v0, :cond_0

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v0

    const-string v1, "why"

    const-string v2, ""

    invoke-interface {v0, v1, v2}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v0}, Ljava/lang/String;->length()I

    move-result v0

    if-nez v0, :cond_0

    const-string p0, "200MP"
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    :cond_0
    return-object p0
.end method

.method static tried(IIZ)I
    .locals 1

    const/4 v0, 0x1

    shl-int/2addr v0, p1

    or-int/2addr p0, v0

    if-eqz p2, :cond_0

    const/4 p2, 0x2

    if-ne p1, p2, :cond_0

    or-int/lit8 p0, p0, 0x3

    :cond_0
    return p0
.end method

.method private static declared-synchronized unraw(Ljava/lang/String;)V
    .locals 3

    const-string v0, "no raw frames: "

    const-class v1, LX96Big508;

    monitor-enter v1

    :try_start_0
    sget-boolean v2, LX96Big508;->raw:Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-nez v2, :cond_0

    monitor-exit v1

    return-void

    :cond_0
    const/4 v2, 0x0

    :try_start_1
    sput-boolean v2, LX96Big508;->raw:Z

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object p0

    invoke-interface {p0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    const-string v0, "raw"

    const/4 v2, 0x2

    invoke-interface {p0, v0, v2}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    invoke-interface {p0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    invoke-static {}, LX96Big508;->again()V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    monitor-exit v1

    return-void

    :catchall_0
    move-exception p0

    :try_start_2
    monitor-exit v1
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    throw p0
.end method

.method static view(Ljava/lang/Object;Ljava/lang/Object;)Z
    .locals 7

    invoke-static {p0}, LX96Big508;->cam(Ljava/lang/Object;)Z

    move-result v0

    const/4 v1, 0x0

    if-nez v0, :cond_0

    return v1

    :cond_0
    sget-boolean v0, LX96Big508;->raw:Z

    const-string v2, "camera "

    const/4 v3, 0x1

    if-eqz v0, :cond_1

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    invoke-direct {p1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ": no vivo keys on GCam\'s requests, for raw frames"

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->once(Ljava/lang/String;)V

    return v3

    :cond_1
    :goto_0
    sget-object v0, LX96Big508;->KEY:[Ljava/lang/String;

    array-length v4, v0

    if-ge v1, v4, :cond_2

    :try_start_0
    move-object v4, p1

    check-cast v4, Lpic;

    new-instance v5, Landroid/hardware/camera2/CaptureRequest$Key;

    aget-object v0, v0, v1

    const-class v6, Ljava/lang/Integer;

    invoke-direct {v5, v0, v6}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    sget-object v0, LX96Big508;->VAL:[I

    aget v0, v0, v1

    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v0

    invoke-virtual {v4, v5, v0}, Lpic;->q(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    goto :goto_1

    :catchall_0
    move-exception v0

    sget-object v4, LX96Big508;->KEY:[Ljava/lang/String;

    aget-object v4, v4, v1

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v6, "key "

    invoke-direct {v5, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v4, ": "

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->once(Ljava/lang/String;)V

    :goto_1
    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_2
    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    invoke-direct {p1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ": GCam\'s requests carry the 200 MP keys"

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->once(Ljava/lang/String;)V

    return v3
.end method

.method private static watch(LX96Big508$Shot;)V
    .locals 10
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    sget-object v0, LX96Big508;->shot:LX96Big508$Shot;

    if-eq v0, p0, :cond_0

    goto :goto_0

    :cond_0
    iget v0, p0, LX96Big508$Shot;->phase:I

    const/4 v1, 0x3

    if-eq v0, v1, :cond_1

    invoke-static {p0}, LX96Big508;->gone(LX96Big508$Shot;)Z

    move-result v0

    if-eqz v0, :cond_1

    :goto_0
    return-void

    :cond_1
    iget v0, p0, LX96Big508$Shot;->lines:I

    const/4 v2, 0x1

    add-int/2addr v0, v2

    iput v0, p0, LX96Big508$Shot;->lines:I

    invoke-static {p0}, LX96Big508;->memory(LX96Big508$Shot;)V

    invoke-virtual {p0}, LX96Big508$Shot;->tick()J

    move-result-wide v3

    iget v0, p0, LX96Big508$Shot;->phase:I

    const/4 v5, 0x2

    if-ne v0, v5, :cond_9

    iget v0, p0, LX96Big508$Shot;->good:I

    if-nez v0, :cond_9

    iget v0, p0, LX96Big508$Shot;->bad:I

    iget-object v6, p0, LX96Big508$Shot;->l:Ljava/util/List;

    invoke-interface {v6}, Ljava/util/List;->size()I

    move-result v6

    if-ge v0, v6, :cond_3

    iget-wide v6, p0, LX96Big508$Shot;->at:J

    sub-long v6, v3, v6

    sget-boolean v0, LX96Big508;->raw:Z

    if-eqz v0, :cond_2

    const/16 v0, 0x1388

    goto :goto_1

    :cond_2
    const/16 v0, 0x2ee0

    :goto_1
    int-to-long v8, v0

    cmp-long v0, v6, v8

    if-lez v0, :cond_9

    :cond_3
    iget v0, p0, LX96Big508$Shot;->bad:I

    if-lez v0, :cond_4

    const-string v0, "the camera sent small pictures"

    goto :goto_2

    :cond_4
    iget-wide v6, p0, LX96Big508$Shot;->at:J

    sub-long v6, v3, v6

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v8, "no picture from the camera for "

    invoke-direct {v0, v8}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v6, v7}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v6, " ms"

    invoke-virtual {v0, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    :goto_2
    iget-boolean v6, p0, LX96Big508$Shot;->twice:Z

    if-nez v6, :cond_8

    sget-boolean v6, LX96Big508;->raw:Z

    if-eqz v6, :cond_5

    goto :goto_5

    :cond_5
    iput-boolean v2, p0, LX96Big508$Shot;->twice:Z

    iget v6, p0, LX96Big508$Shot;->both:I

    if-lez v6, :cond_6

    const-string v6, "with the 200 MP stream only"

    goto :goto_3

    :cond_6
    const-string v6, "with both RAW streams"

    :goto_3
    new-instance v7, Ljava/lang/StringBuilder;

    invoke-direct {v7}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", once more "

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    const/4 v0, 0x0

    iput v0, p0, LX96Big508$Shot;->bad:I

    iput-boolean v0, p0, LX96Big508$Shot;->cued:Z

    const-string v0, "200 MP: once more, please hold still"

    invoke-static {v0}, LX96Big508;->tell(Ljava/lang/String;)V

    iget v0, p0, LX96Big508$Shot;->both:I

    if-lez v0, :cond_7

    invoke-static {p0}, LX96Big508;->alone(LX96Big508$Shot;)V

    goto :goto_4

    :cond_7
    iput v2, p0, LX96Big508$Shot;->both:I

    invoke-static {p0}, LX96Big508;->list(LX96Big508$Shot;)Ljava/util/List;

    move-result-object v0

    iput-object v0, p0, LX96Big508$Shot;->l:Ljava/util/List;

    :goto_4
    invoke-static {p0}, LX96Big508;->choose(LX96Big508$Shot;)V

    goto :goto_6

    :cond_8
    :goto_5
    invoke-static {p0, v0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void

    :cond_9
    :goto_6
    iget v0, p0, LX96Big508$Shot;->phase:I

    if-ne v0, v1, :cond_a

    iget-wide v6, p0, LX96Big508$Shot;->at:J

    sub-long v6, v3, v6

    const-wide/32 v8, 0x15f90

    cmp-long v0, v6, v8

    if-lez v0, :cond_a

    const-string v0, "GCam made no photo of it"

    invoke-static {p0, v0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void

    :cond_a
    iget v0, p0, LX96Big508$Shot;->phase:I

    if-ne v0, v1, :cond_b

    iget-boolean v0, p0, LX96Big508$Shot;->full:Z

    if-eqz v0, :cond_b

    iget-boolean v0, p0, LX96Big508$Shot;->made:Z

    if-nez v0, :cond_b

    iget v0, p0, LX96Big508$Shot;->given:I

    iget v1, p0, LX96Big508$Shot;->good:I

    if-lt v0, v1, :cond_b

    iget v0, p0, LX96Big508$Shot;->back:I

    iget v1, p0, LX96Big508$Shot;->given:I

    if-lt v0, v1, :cond_b

    iget-wide v0, p0, LX96Big508$Shot;->last:J

    sub-long/2addr v3, v0

    const-wide/16 v0, 0x61a8

    cmp-long v0, v3, v0

    if-lez v0, :cond_b

    const-string v0, "GCam gave the frames back and made no photo of them"

    invoke-static {p0, v0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void

    :cond_b
    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v0

    new-instance v1, LX96Big508$Step;

    invoke-direct {v1, p0, v5}, LX96Big508$Step;-><init>(LX96Big508$Shot;I)V

    const-wide/16 v2, 0xc8

    invoke-virtual {v0, v1, v2, v3}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    return-void
.end method

.method static whole(Ljava/lang/Object;Lpro;)Ljava/lang/Object;
    .locals 2

    :try_start_0
    invoke-static {}, LX96Big508;->on()Z

    move-result v0

    if-eqz v0, :cond_1

    invoke-interface {p1}, Lpro;->j()Lpic;

    move-result-object p1

    iget-object p1, p1, Lpic;->a:Ljava/lang/Object;

    instance-of v0, p1, Landroid/hardware/camera2/TotalCaptureResult;

    if-eqz v0, :cond_0

    const-string v0, "colours and lens shading of the 200 MP frames: from the viewfinder"

    invoke-static {v0}, LX96Big508;->once(Ljava/lang/String;)V

    return-object p1

    :cond_0
    const-string p1, "no result of the viewfinder for the 200 MP frames"

    invoke-static {p1}, LX96Big508;->once(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object p0

    :catchall_0
    move-exception p1

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "viewfinder\'s result: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, LX96Big508;->once(Ljava/lang/String;)V

    :cond_1
    return-object p0
.end method

.method static wide(Ljava/lang/Object;I)I
    .locals 0

    invoke-static {p0}, LX96Big508;->cam(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    const/16 p0, 0x3fc0

    return p0

    :cond_0
    return p1
.end method

.method static wrap(Ljava/lang/Object;)Ljava/lang/Object;
    .locals 4

    instance-of v0, p0, Lpng;

    if-eqz v0, :cond_1

    check-cast p0, Lpng;

    invoke-virtual {p0}, Lpng;->c()I

    move-result v0

    const/16 v1, 0x3fc0

    if-ne v0, v1, :cond_1

    invoke-static {}, LX96Big508;->mode()Z

    move-result v0

    if-nez v0, :cond_0

    goto :goto_0

    :cond_0
    invoke-virtual {p0}, Lpng;->g()Ljava/util/List;

    move-result-object v0

    const/4 v2, 0x0

    invoke-interface {v0, v2}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lprv;

    new-instance v2, LX96Big508$Frame;

    invoke-interface {v0}, Lprv;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v3

    invoke-direct {v2, p0, v3}, LX96Big508$Frame;-><init>(Lpng;Ljava/nio/ByteBuffer;)V

    iput v1, v2, LX96Big508$Frame;->geomW306:I

    invoke-virtual {p0}, Lpng;->b()I

    move-result p0

    iput p0, v2, LX96Big508$Frame;->geomH306:I

    invoke-interface {v0}, Lprv;->getRowStride()I

    move-result p0

    iput p0, v2, LX96Big508$Frame;->geomStride306:I

    sget-object p0, LX96Big508;->shot:LX96Big508$Shot;

    iput-object p0, v2, LX96Big508$Frame;->x:LX96Big508$Shot;

    iget p0, v2, LX96Big508$Frame;->geomH306:I

    iget v0, v2, LX96Big508$Frame;->geomStride306:I

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v3, "frame to GCam: 16320x"

    invoke-direct {v1, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, ", row "

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " bytes"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-object v2

    :cond_1
    :goto_0
    const/4 p0, 0x0

    return-object p0
.end method

.method static write(Ljava/io/OutputStream;[B)V
    .locals 7
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    sget-object v0, LX96Big508;->rest:Ljava/lang/ThreadLocal;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v1

    check-cast v1, [Ljava/lang/Object;

    invoke-virtual {v0}, Ljava/lang/ThreadLocal;->remove()V

    if-nez v1, :cond_0

    invoke-virtual {p0, p1}, Ljava/io/OutputStream;->write([B)V

    return-void

    :cond_0
    const/4 v0, 0x0

    aget-object v2, v1, v0

    check-cast v2, [B

    const/4 v3, 0x1

    aget-object v1, v1, v3

    check-cast v1, Ljava/lang/Integer;

    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v1

    array-length v3, p1

    :goto_0
    const/16 v4, 0x100

    if-lt v3, v4, :cond_1

    add-int/lit16 v5, v3, -0x100

    add-int/lit16 v6, v1, -0x100

    invoke-static {p1, v5, v2, v6}, LX96Big508;->same([BI[BI)Z

    move-result v5

    if-nez v5, :cond_1

    add-int/lit8 v3, v3, -0x1

    goto :goto_0

    :cond_1
    if-lt v3, v4, :cond_3

    invoke-virtual {p0, p1, v0, v3}, Ljava/io/OutputStream;->write([BII)V

    array-length v0, v2

    sub-int/2addr v0, v1

    invoke-virtual {p0, v2, v1, v0}, Ljava/io/OutputStream;->write([BII)V

    array-length v0, p1

    if-ge v3, v0, :cond_2

    array-length v0, p1

    sub-int/2addr v0, v3

    invoke-virtual {p0, p1, v3, v0}, Ljava/io/OutputStream;->write([BII)V

    :cond_2
    array-length p0, v2

    shr-int/lit8 p0, p0, 0x14

    add-int/lit16 v3, v3, -0x1000

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "JPEG of "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " MB saved, head "

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " bytes"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    :try_start_0
    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object p0

    new-instance v0, LX96Big508$9;

    invoke-direct {v0, p1}, LX96Big508$9;-><init>([B)V

    invoke-virtual {p0, v0}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance p1, Ljava/lang/StringBuilder;

    const-string v0, "report: "

    invoke-direct {p1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-void

    :cond_3
    new-instance p0, Ljava/io/IOException;

    const-string p1, "200 MP: the picture is not where it should be"

    invoke-direct {p0, p1}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    throw p0
.end method

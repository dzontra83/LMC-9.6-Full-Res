.class final LX96Raw512;
.super Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;
.source "X96Raw512.java"

# interfaces
.implements Landroid/media/ImageReader$OnImageAvailableListener;
.implements Ljava/util/concurrent/Executor;


# static fields
.field private static final ALL:I = 0x1adb0

.field private static final BURST:I = 0x3

.field static final DONE:Ljava/lang/String; = "probe512"

.field private static final ID:[Ljava/lang/String;

.field static final MODE:Ljava/lang/String; = "vivo.control.forceSensorMode"

.field static final ON:Ljava/lang/String; = "x96_200probe_on.txt"

.field private static final SPARE:[Ljava/lang/String;

.field private static final VALUE:[I

.field private static final VIVO:[Ljava/lang/String;

.field private static final W:I = 0x3fc0

.field private static final WAIT:I = 0x32c8

.field static final WAYS:[Ljava/lang/String;


# instance fields
.field volatile alone:Z

.field private final device:Landroid/hardware/camera2/CameraDevice;

.field private file:Ljava/io/File;

.field private focus:Ljava/lang/Float;

.field private got:J

.field private left:I

.field private mine:Landroid/hardware/camera2/CameraCaptureSession;

.field private n:I

.field private nth:I

.field private pic:Landroid/media/Image;

.field private raw:Z

.field private result:Landroid/hardware/camera2/TotalCaptureResult;

.field private sent:J

.field private final t0:J

.field private final text:Ljava/lang/StringBuilder;

.field private final x:LX96Big508$Shot;

.field private zip:Ljava/util/zip/ZipOutputStream;


# direct methods
.method static bridge synthetic -$$Nest$fgetn(LX96Raw512;)I
    .locals 0

    iget p0, p0, LX96Raw512;->n:I

    return p0
.end method

.method static bridge synthetic -$$Nest$fputmine(LX96Raw512;Landroid/hardware/camera2/CameraCaptureSession;)V
    .locals 0

    iput-object p1, p0, LX96Raw512;->mine:Landroid/hardware/camera2/CameraCaptureSession;

    return-void
.end method

.method static bridge synthetic -$$Nest$mnext(LX96Raw512;)V
    .locals 0

    invoke-direct {p0}, LX96Raw512;->next()V

    return-void
.end method

.method static bridge synthetic -$$Nest$mnote(LX96Raw512;Ljava/lang/String;)V
    .locals 0

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$mstills(LX96Raw512;)V
    .locals 0

    invoke-direct {p0}, LX96Raw512;->stills()V

    return-void
.end method

.method static bridge synthetic -$$Nest$mtake(LX96Raw512;Landroid/media/Image;)V
    .locals 0

    invoke-direct {p0, p1}, LX96Raw512;->take(Landroid/media/Image;)V

    return-void
.end method

.method static constructor <clinit>()V
    .locals 8

    const-string v5, "own+mode"

    const-string v6, "own+keys"

    const-string v0, "now"

    const-string v1, "small+mode"

    const-string v2, "bare+mode"

    const-string v3, "ai+mode"

    const-string v4, "own"

    filled-new-array/range {v0 .. v6}, [Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Raw512;->WAYS:[Ljava/lang/String;

    const-string v5, "vivo.control.isUpscale"

    const-string v6, "vivo.control.isPAPNeeded"

    const-string v1, "vivo.control.camera_scenery_pro"

    const-string v2, "vivo.control.onlyDng"

    const-string v3, "vivo.control.isCapture"

    const-string v4, "vivo.control.sensorMode"

    filled-new-array/range {v1 .. v6}, [Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Raw512;->SPARE:[Ljava/lang/String;

    const-string v6, "vivo.control.is_pro_mode"

    const-string v7, "com.vivo.current_ui_module"

    const-string v1, "vivo.control.ultra_highresolution"

    const-string v2, "vivo.control.is_ProRaw_on"

    const-string v3, "vivo.control.echo.mode"

    const-string v4, "vivo.control.scenery.subfunction"

    const-string v5, "vivo.control.session.uiSwitch_state"

    filled-new-array/range {v1 .. v7}, [Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Raw512;->VIVO:[Ljava/lang/String;

    const/4 v0, 0x7

    new-array v0, v0, [I

    fill-array-data v0, :array_0

    sput-object v0, LX96Raw512;->VALUE:[I

    const-string v0, "vivo.control.frameFlag"

    const-string v1, "vivo.control.globalCaptureId"

    const-string v2, "vivo.control.requestId"

    filled-new-array {v2, v0, v1}, [Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Raw512;->ID:[Ljava/lang/String;

    return-void

    nop

    :array_0
    .array-data 4
        0x1
        0x2
        0x2
        0x5
        0x2
        0x1
        0x4a
    .end array-data
.end method

.method constructor <init>(LX96Big508$Shot;)V
    .locals 6

    invoke-direct {p0}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;-><init>()V

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    iput-object v0, p0, LX96Raw512;->text:Ljava/lang/StringBuilder;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v0

    iput-wide v0, p0, LX96Raw512;->t0:J

    iput-object p1, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v0, p1, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v0}, Landroid/hardware/camera2/CameraCaptureSession;->getDevice()Landroid/hardware/camera2/CameraDevice;

    move-result-object v0

    iput-object v0, p0, LX96Raw512;->device:Landroid/hardware/camera2/CameraDevice;

    iget-object v0, p1, LX96Big508$Shot;->cam:Ljava/lang/String;

    sget-object v1, LX96Raw512;->WAYS:[Ljava/lang/String;

    invoke-static {v1}, Ljava/util/Arrays;->toString([Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    iget-wide v2, p1, LX96Big508$Shot;->et:J

    long-to-double v2, v2

    iget-wide v4, p1, LX96Big508$Shot;->light:D

    mul-double/2addr v2, v4

    invoke-static {v2, v3}, Ljava/lang/Math;->round(D)J

    move-result-wide v2

    iget p1, p1, LX96Big508$Shot;->iso:I

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v5, "second test of the 200 MP camera "

    invoke-direct {v4, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, " in place of a photo: "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ns ISO "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, "; x96_200probe_on.txt"

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    const-string p0, "200 MP test 2, up to 40 s: hold still on something with fine texture, stay in the app"

    invoke-static {p0}, LX96Big508;->tell(Ljava/lang/String;)V

    return-void
.end method

.method static beside(Ljava/nio/ByteBuffer;II)[D
    .locals 17

    move-object/from16 v0, p0

    const/16 v1, 0x8

    new-array v2, v1, [D

    const/4 v4, 0x0

    :goto_0
    const/16 v5, 0x1770

    if-ge v4, v5, :cond_1

    int-to-long v5, v4

    const-wide/16 v7, 0x1eef

    mul-long/2addr v7, v5

    const-wide/16 v9, 0x1fe0

    rem-long/2addr v7, v9

    long-to-int v7, v7

    add-int/lit16 v7, v7, 0xff0

    div-int/lit8 v8, p2, 0x4

    const-wide/16 v9, 0x1777

    mul-long/2addr v5, v9

    div-int/lit8 v9, p2, 0x2

    int-to-long v9, v9

    rem-long/2addr v5, v9

    long-to-int v5, v5

    add-int/2addr v8, v5

    mul-int v5, v8, p1

    mul-int/lit8 v6, v7, 0x2

    add-int v9, v5, v6

    invoke-virtual {v0, v9}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v9

    const v10, 0xffff

    and-int/2addr v9, v10

    const/4 v11, 0x0

    :goto_1
    const/4 v12, 0x4

    if-ge v11, v12, :cond_0

    aget-wide v12, v2, v11

    const/4 v14, 0x1

    shl-int/2addr v14, v11

    add-int v15, v7, v14

    mul-int/lit8 v15, v15, 0x2

    add-int/2addr v15, v5

    invoke-virtual {v0, v15}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v15

    and-int/2addr v15, v10

    sub-int v15, v9, v15

    invoke-static {v15}, Ljava/lang/Math;->abs(I)I

    move-result v15

    move/from16 v16, v4

    int-to-double v3, v15

    add-double/2addr v12, v3

    aput-wide v12, v2, v11

    add-int/lit8 v3, v11, 0x4

    aget-wide v12, v2, v3

    add-int/2addr v14, v8

    mul-int v14, v14, p1

    add-int/2addr v14, v6

    invoke-virtual {v0, v14}, Ljava/nio/ByteBuffer;->getShort(I)S

    move-result v4

    and-int/2addr v4, v10

    sub-int v4, v9, v4

    invoke-static {v4}, Ljava/lang/Math;->abs(I)I

    move-result v4

    int-to-double v14, v4

    add-double/2addr v12, v14

    aput-wide v12, v2, v3

    add-int/lit8 v11, v11, 0x1

    move/from16 v4, v16

    goto :goto_1

    :cond_0
    move/from16 v16, v4

    add-int/lit8 v4, v16, 0x1

    goto :goto_0

    :cond_1
    const/4 v3, 0x0

    :goto_2
    if-ge v3, v1, :cond_2

    aget-wide v6, v2, v3

    int-to-double v8, v5

    div-double/2addr v6, v8

    aput-wide v6, v2, v3

    add-int/lit8 v3, v3, 0x1

    goto :goto_2

    :cond_2
    return-object v2
.end method

.method private static bit(Ljava/lang/String;)I
    .locals 1

    const-string v0, "3"

    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-eqz p0, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    const/4 p0, 0x2

    return p0
.end method

.method static cell([D)I
    .locals 13

    const/4 v0, 0x0

    aget-wide v0, p0, v0

    const/4 v2, 0x4

    aget-wide v3, p0, v2

    add-double/2addr v0, v3

    const/4 v3, 0x1

    aget-wide v4, p0, v3

    const/4 v6, 0x5

    aget-wide v6, p0, v6

    add-double/2addr v4, v6

    const/4 v6, 0x2

    aget-wide v7, p0, v6

    const/4 v9, 0x6

    aget-wide v9, p0, v9

    add-double/2addr v7, v9

    const/4 v9, 0x3

    aget-wide v9, p0, v9

    const/4 v11, 0x7

    aget-wide v11, p0, v11

    add-double/2addr v9, v11

    const-wide/high16 v11, 0x3ff8000000000000L    # 1.5

    mul-double/2addr v9, v11

    cmpl-double p0, v7, v9

    if-lez p0, :cond_0

    cmpl-double p0, v7, v4

    if-lez p0, :cond_0

    return v2

    :cond_0
    mul-double/2addr v7, v11

    cmpl-double p0, v4, v7

    if-lez p0, :cond_1

    cmpl-double p0, v4, v0

    if-lez p0, :cond_1

    return v6

    :cond_1
    return v3
.end method

.method private end(Ljava/lang/String;)V
    .locals 2

    iget-object p0, p0, LX96Raw512;->x:LX96Big508$Shot;

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "200 MP test 2 "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p0, p1}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void
.end method

.method private file()V
    .locals 6
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    iget-object v0, p0, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    if-eqz v0, :cond_0

    return-void

    :cond_0
    new-instance v0, Ljava/io/File;

    const-string v1, "Download"

    invoke-static {v1}, Landroid/os/Environment;->getExternalStoragePublicDirectory(Ljava/lang/String;)Ljava/io/File;

    move-result-object v1

    iget-object v2, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v2, v2, LX96Big508$Shot;->cam:Ljava/lang/String;

    const-string v3, "3"

    invoke-virtual {v3, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-eqz v2, :cond_1

    const-string v2, "35mm"

    goto :goto_0

    :cond_1
    const-string v2, "85mm"

    :goto_0
    sget-object v3, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J

    move-result-wide v4

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v4

    filled-new-array {v4}, [Ljava/lang/Object;

    move-result-object v4

    const-string v5, "_%1$tH%1$tM%1$tS.zip"

    invoke-static {v3, v5, v4}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v5, "X96_200MP_probe2_"

    invoke-direct {v4, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-direct {v0, v1, v2}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    iput-object v0, p0, LX96Raw512;->file:Ljava/io/File;

    new-instance v0, Ljava/util/zip/ZipOutputStream;

    new-instance v1, Ljava/io/BufferedOutputStream;

    new-instance v2, Ljava/io/FileOutputStream;

    iget-object v3, p0, LX96Raw512;->file:Ljava/io/File;

    invoke-direct {v2, v3}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V

    const/high16 v3, 0x40000

    invoke-direct {v1, v2, v3}, Ljava/io/BufferedOutputStream;-><init>(Ljava/io/OutputStream;I)V

    invoke-direct {v0, v1}, Ljava/util/zip/ZipOutputStream;-><init>(Ljava/io/OutputStream;)V

    iput-object v0, p0, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    const/4 p0, 0x1

    invoke-virtual {v0, p0}, Ljava/util/zip/ZipOutputStream;->setLevel(I)V

    return-void
.end method

.method private static ids(Landroid/hardware/camera2/CaptureRequest$Builder;)V
    .locals 5

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v0

    sget-object v2, LX96Raw512;->ID:[Ljava/lang/String;

    const/4 v3, 0x0

    aget-object v3, v2, v3

    invoke-static {v0, v1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v4

    invoke-static {p0, v3, v4}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const/4 v3, 0x1

    aget-object v3, v2, v3

    invoke-static {v0, v1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v4

    invoke-static {p0, v3, v4}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const/4 v3, 0x2

    aget-object v2, v2, v3

    const-wide/16 v3, 0x5

    add-long/2addr v0, v3

    invoke-static {v0, v1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v0

    invoke-static {p0, v2, v0}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    return-void
.end method

.method private light(Landroid/hardware/camera2/CaptureRequest$Builder;)V
    .locals 5

    sget-object v0, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    iget-object v1, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-wide v1, v1, LX96Big508$Shot;->et:J

    long-to-double v1, v1

    iget-object v3, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-wide v3, v3, LX96Big508$Shot;->light:D

    mul-double/2addr v1, v3

    invoke-static {v1, v2}, Ljava/lang/Math;->round(D)J

    move-result-wide v1

    invoke-static {v1, v2}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v1

    invoke-virtual {p1, v0, v1}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v0, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    iget-object p0, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget p0, p0, LX96Big508$Shot;->iso:I

    invoke-static {p0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object p0

    invoke-virtual {p1, v0, p0}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    return-void
.end method

.method private mode(Landroid/hardware/camera2/CaptureRequest$Builder;)V
    .locals 3

    iget p0, p0, LX96Raw512;->n:I

    const/4 v0, 0x6

    const/4 v1, 0x0

    if-ne p0, v0, :cond_0

    move p0, v1

    :goto_0
    const/4 v0, 0x5

    if-ge p0, v0, :cond_0

    sget-object v0, LX96Raw512;->VIVO:[Ljava/lang/String;

    aget-object v0, v0, p0

    sget-object v2, LX96Raw512;->VALUE:[I

    aget v2, v2, p0

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    invoke-static {p1, v0, v2}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    add-int/lit8 p0, p0, 0x1

    goto :goto_0

    :cond_0
    const-string p0, "vivo.control.forceSensorMode"

    filled-new-array {v1}, [I

    move-result-object v0

    invoke-static {p1, p0, v0}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    return-void
.end method

.method private next()V
    .locals 5

    const-wide/16 v0, 0x0

    iput-wide v0, p0, LX96Raw512;->sent:J

    iput-wide v0, p0, LX96Raw512;->got:J

    iget-boolean v0, p0, LX96Raw512;->raw:Z

    if-nez v0, :cond_3

    iget v1, p0, LX96Raw512;->n:I

    add-int/lit8 v1, v1, 0x1

    iput v1, p0, LX96Raw512;->n:I

    sget-object v2, LX96Raw512;->WAYS:[Ljava/lang/String;

    array-length v2, v2

    if-lt v1, v2, :cond_0

    goto :goto_1

    :cond_0
    const/4 v0, 0x4

    if-ge v1, v0, :cond_1

    :try_start_0
    iget-object v1, p0, LX96Raw512;->x:LX96Big508$Shot;

    invoke-static {v1}, LX96Big508;->choose(LX96Big508$Shot;)V

    return-void

    :cond_1
    invoke-direct {p0}, LX96Raw512;->open()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v1

    sget-object v2, LX96Raw512;->WAYS:[Ljava/lang/String;

    iget v3, p0, LX96Raw512;->n:I

    aget-object v2, v2, v3

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, ": "

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-direct {p0, v2}, LX96Raw512;->note(Ljava/lang/String;)V

    iget v2, p0, LX96Raw512;->n:I

    if-ge v2, v0, :cond_2

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, LX96Raw512;->end(Ljava/lang/String;)V

    goto :goto_0

    :cond_2
    invoke-direct {p0}, LX96Raw512;->next()V

    :goto_0
    return-void

    :cond_3
    :goto_1
    if-eqz v0, :cond_4

    const-string v0, "done, RAW CELLS FOUND: "

    goto :goto_2

    :cond_4
    const-string v0, "done, no raw cells: "

    :goto_2
    invoke-direct {p0}, LX96Raw512;->zipped()Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ". The next press takes a photo again"

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, LX96Raw512;->end(Ljava/lang/String;)V

    return-void
.end method

.method private note(Ljava/lang/String;)V
    .locals 5

    iget-object v0, p0, LX96Raw512;->text:Ljava/lang/StringBuilder;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iget-wide v3, p0, LX96Raw512;->t0:J

    sub-long/2addr v1, v3

    invoke-virtual {v0, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p0, " ms "

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const/16 p0, 0xa

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    new-instance p0, Ljava/lang/StringBuilder;

    const-string v0, "test: "

    invoke-direct {p0, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return-void
.end method

.method private open()V
    .locals 7
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    iget-boolean v0, p0, LX96Raw512;->alone:Z

    const/4 v1, 0x1

    if-nez v0, :cond_0

    iput-boolean v1, p0, LX96Raw512;->alone:Z

    iget-object v0, p0, LX96Raw512;->x:LX96Big508$Shot;

    invoke-static {v0}, LX96Big508;->quit(LX96Big508$Shot;)V

    iget-object v0, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v0, v0, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v2

    invoke-virtual {v0, p0, v2}, Landroid/media/ImageReader;->setOnImageAvailableListener(Landroid/media/ImageReader$OnImageAvailableListener;Landroid/os/Handler;)V

    :cond_0
    const/4 v0, 0x0

    iput-object v0, p0, LX96Raw512;->mine:Landroid/hardware/camera2/CameraCaptureSession;

    iget v2, p0, LX96Raw512;->n:I

    add-int/lit8 v3, v2, 0x1

    sget-object v4, LX96Raw512;->WAYS:[Ljava/lang/String;

    aget-object v2, v4, v2

    invoke-static {}, Lacquire;->gate()Ljava/lang/Object;

    move-result-object v4

    invoke-static {v4}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v4

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v6, "way "

    invoke-direct {v5, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, ", "

    invoke-virtual {v5, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, ": key 40 says "

    invoke-virtual {v5, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-direct {p0, v2}, LX96Raw512;->note(Ljava/lang/String;)V

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v2

    const-string v3, "X96WD324"

    invoke-interface {v2, v3, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    new-instance v2, Ljava/util/ArrayList;

    invoke-direct {v2}, Ljava/util/ArrayList;-><init>()V

    new-instance v3, Landroid/hardware/camera2/params/OutputConfiguration;

    iget-object v4, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v4, v4, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    invoke-virtual {v4}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object v4

    invoke-direct {v3, v4}, Landroid/hardware/camera2/params/OutputConfiguration;-><init>(Landroid/view/Surface;)V

    invoke-interface {v2, v3}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v3

    const-string v4, "X96Y413"

    invoke-interface {v3, v4}, Ljava/util/Map;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, Landroid/media/ImageReader;

    if-eqz v3, :cond_1

    new-instance v4, Landroid/hardware/camera2/params/OutputConfiguration;

    invoke-virtual {v3}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object v3

    invoke-direct {v4, v3}, Landroid/hardware/camera2/params/OutputConfiguration;-><init>(Landroid/view/Surface;)V

    invoke-interface {v2, v4}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    :cond_1
    iget v3, p0, LX96Raw512;->n:I

    new-instance v4, Landroid/hardware/camera2/params/SessionConfiguration;

    new-instance v5, LX96Raw512$1;

    invoke-direct {v5, p0, v3}, LX96Raw512$1;-><init>(LX96Raw512;I)V

    const/4 v3, 0x0

    invoke-direct {v4, v3, v2, p0, v5}, Landroid/hardware/camera2/params/SessionConfiguration;-><init>(ILjava/util/List;Ljava/util/concurrent/Executor;Landroid/hardware/camera2/CameraCaptureSession$StateCallback;)V

    iget v2, p0, LX96Raw512;->n:I

    const/4 v5, 0x4

    if-le v2, v5, :cond_2

    iget-object v2, p0, LX96Raw512;->device:Landroid/hardware/camera2/CameraDevice;

    invoke-virtual {v2, v1}, Landroid/hardware/camera2/CameraDevice;->createCaptureRequest(I)Landroid/hardware/camera2/CaptureRequest$Builder;

    move-result-object v1

    invoke-direct {p0, v1}, LX96Raw512;->mode(Landroid/hardware/camera2/CaptureRequest$Builder;)V

    invoke-virtual {v1}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v1

    invoke-virtual {v4, v1}, Landroid/hardware/camera2/params/SessionConfiguration;->setSessionParameters(Landroid/hardware/camera2/CaptureRequest;)V

    :cond_2
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iput-wide v1, p0, LX96Raw512;->sent:J

    iput v3, p0, LX96Raw512;->left:I

    iput-object v0, p0, LX96Raw512;->result:Landroid/hardware/camera2/TotalCaptureResult;

    iget-object p0, p0, LX96Raw512;->device:Landroid/hardware/camera2/CameraDevice;

    invoke-virtual {p0, v4}, Landroid/hardware/camera2/CameraDevice;->createCaptureSession(Landroid/hardware/camera2/params/SessionConfiguration;)V

    return-void
.end method

.method private piece(Ljava/lang/String;Ljava/nio/ByteBuffer;IIII)V
    .locals 4
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    mul-int/lit8 v0, p6, 0x2

    new-array v0, v0, [B

    iget-object v1, p0, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    new-instance v2, Ljava/util/zip/ZipEntry;

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, "_x"

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, p4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, "_y"

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, p5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, "_"

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, p6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, "x"

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, p6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p1, ".raw"

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {v2, p1}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v2}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V

    move p1, p5

    :goto_0
    add-int v1, p5, p6

    if-ge p1, v1, :cond_0

    mul-int v1, p1, p3

    mul-int/lit8 v2, p4, 0x2

    add-int/2addr v1, v2

    invoke-virtual {p2, v1}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {p2, v0}, Ljava/nio/ByteBuffer;->get([B)Ljava/nio/ByteBuffer;

    iget-object v1, p0, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {v1, v0}, Ljava/util/zip/ZipOutputStream;->write([B)V

    add-int/lit8 p1, p1, 0x1

    goto :goto_0

    :cond_0
    const/4 p1, 0x0

    invoke-virtual {p2, p1}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    iget-object p0, p0, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {p0}, Ljava/util/zip/ZipOutputStream;->closeEntry()V

    return-void
.end method

.method static places(Ljava/nio/ByteBuffer;II)[B
    .locals 19

    move/from16 v0, p2

    add-int/lit16 v1, v0, 0xff

    div-int/lit16 v1, v1, 0x100

    mul-int/lit16 v2, v1, 0x4000

    invoke-static {v2}, Ljava/nio/ByteBuffer;->allocate(I)Ljava/nio/ByteBuffer;

    move-result-object v2

    sget-object v3, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    invoke-virtual {v2, v3}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v2

    const/16 v3, 0x3fc0

    new-array v4, v3, [S

    invoke-virtual/range {p0 .. p0}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v5

    sget-object v6, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    invoke-virtual {v5, v6}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v5

    invoke-virtual {v5}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v5

    const/16 v6, 0x1000

    new-array v6, v6, [I

    const/4 v7, 0x0

    move v8, v7

    :goto_0
    if-ge v8, v1, :cond_4

    invoke-static {v6, v7}, Ljava/util/Arrays;->fill([II)V

    mul-int/lit16 v9, v8, 0x100

    add-int/lit16 v10, v9, 0x100

    invoke-static {v0, v10}, Ljava/lang/Math;->min(II)I

    move-result v10

    move v11, v9

    :goto_1
    const/16 v12, 0x40

    if-ge v11, v10, :cond_1

    div-int/lit8 v13, p1, 0x2

    mul-int/2addr v13, v11

    invoke-virtual {v5, v13}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v5, v4}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    and-int/lit8 v13, v11, 0x7

    mul-int/lit8 v13, v13, 0x8

    move v14, v7

    :goto_2
    if-ge v14, v3, :cond_0

    shr-int/lit8 v15, v14, 0x8

    mul-int/2addr v15, v12

    add-int/2addr v15, v13

    and-int/lit8 v16, v14, 0x7

    add-int v15, v15, v16

    aget v16, v6, v15

    aget-short v17, v4, v14

    const v18, 0xffff

    and-int v17, v17, v18

    add-int v16, v16, v17

    aput v16, v6, v15

    add-int/lit8 v14, v14, 0x1

    goto :goto_2

    :cond_0
    add-int/lit8 v11, v11, 0x1

    goto :goto_1

    :cond_1
    move v11, v7

    :goto_3
    if-ge v11, v12, :cond_3

    mul-int/lit16 v13, v11, 0x100

    add-int/lit16 v14, v13, 0x100

    invoke-static {v3, v14}, Ljava/lang/Math;->min(II)I

    move-result v14

    sub-int/2addr v14, v13

    sub-int v13, v10, v9

    mul-int/2addr v14, v13

    int-to-float v13, v14

    const/high16 v14, 0x42800000    # 64.0f

    div-float/2addr v14, v13

    move v13, v7

    :goto_4
    if-ge v13, v12, :cond_2

    mul-int/lit8 v15, v11, 0x40

    add-int/2addr v15, v13

    aget v15, v6, v15

    int-to-float v15, v15

    mul-float/2addr v15, v14

    invoke-virtual {v2, v15}, Ljava/nio/ByteBuffer;->putFloat(F)Ljava/nio/ByteBuffer;

    add-int/lit8 v13, v13, 0x1

    goto :goto_4

    :cond_2
    add-int/lit8 v11, v11, 0x1

    goto :goto_3

    :cond_3
    add-int/lit8 v8, v8, 0x1

    goto :goto_0

    :cond_4
    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->array()[B

    move-result-object v0

    return-object v0
.end method

.method private said(Ljava/lang/String;)V
    .locals 6

    iget v0, p0, LX96Raw512;->n:I

    add-int/lit8 v1, v0, 0x1

    sget-object v2, LX96Raw512;->WAYS:[Ljava/lang/String;

    array-length v3, v2

    aget-object v0, v2, v0

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v5, "way "

    invoke-direct {v4, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, " of "

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, ", "

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ": "

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    iget p0, p0, LX96Raw512;->n:I

    add-int/lit8 p0, p0, 0x1

    array-length p1, v2

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v2, "200 MP test: step "

    invoke-direct {v0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->tell(Ljava/lang/String;)V

    return-void
.end method

.method private stills()V
    .locals 8
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    iget-object v0, p0, LX96Raw512;->device:Landroid/hardware/camera2/CameraDevice;

    const/4 v1, 0x2

    invoke-virtual {v0, v1}, Landroid/hardware/camera2/CameraDevice;->createCaptureRequest(I)Landroid/hardware/camera2/CaptureRequest$Builder;

    move-result-object v0

    iget-object v1, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v1, v1, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    invoke-virtual {v1}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object v1

    invoke-virtual {v0, v1}, Landroid/hardware/camera2/CaptureRequest$Builder;->addTarget(Landroid/view/Surface;)V

    invoke-direct {p0, v0}, LX96Raw512;->mode(Landroid/hardware/camera2/CaptureRequest$Builder;)V

    iget v1, p0, LX96Raw512;->n:I

    const/4 v2, 0x1

    const/4 v3, 0x6

    if-ne v1, v3, :cond_0

    sget-object v1, LX96Raw512;->VIVO:[Ljava/lang/String;

    const/4 v4, 0x5

    aget-object v4, v1, v4

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    invoke-static {v0, v4, v5}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    aget-object v1, v1, v3

    const/16 v4, 0x4a

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v4

    invoke-static {v0, v1, v4}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    :cond_0
    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AE_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    const/4 v4, 0x0

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    invoke-virtual {v0, v1, v5}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    invoke-direct {p0, v0}, LX96Raw512;->light(Landroid/hardware/camera2/CaptureRequest$Builder;)V

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->SENSOR_FRAME_DURATION:Landroid/hardware/camera2/CaptureRequest$Key;

    const-wide/32 v5, 0x883d3b7

    invoke-static {v5, v6}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    invoke-virtual {v0, v1, v5}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    iget-object v1, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v1, v1, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    sget-object v5, Landroid/hardware/camera2/CaptureRequest;->LENS_OPTICAL_STABILIZATION_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-virtual {v1, v5}, Landroid/hardware/camera2/CaptureRequest$Builder;->get(Landroid/hardware/camera2/CaptureRequest$Key;)Ljava/lang/Object;

    move-result-object v1

    check-cast v1, Ljava/lang/Integer;

    sget-object v5, Landroid/hardware/camera2/CaptureRequest;->LENS_OPTICAL_STABILIZATION_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    if-nez v1, :cond_1

    goto :goto_0

    :cond_1
    invoke-virtual {v1}, Ljava/lang/Integer;->intValue()I

    move-result v2

    :goto_0
    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v1

    invoke-virtual {v0, v5, v1}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    iget-object v1, p0, LX96Raw512;->focus:Ljava/lang/Float;

    if-eqz v1, :cond_2

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->CONTROL_AF_MODE:Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-static {v4}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    invoke-virtual {v0, v1, v2}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v1, Landroid/hardware/camera2/CaptureRequest;->LENS_FOCUS_DISTANCE:Landroid/hardware/camera2/CaptureRequest$Key;

    iget-object v2, p0, LX96Raw512;->focus:Ljava/lang/Float;

    invoke-virtual {v0, v1, v2}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    :cond_2
    new-instance v1, Ljava/util/ArrayList;

    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    move v2, v4

    :goto_1
    const/4 v5, 0x3

    if-ge v2, v5, :cond_4

    iget v5, p0, LX96Raw512;->n:I

    if-ne v5, v3, :cond_3

    invoke-static {v0}, LX96Raw512;->ids(Landroid/hardware/camera2/CaptureRequest$Builder;)V

    :cond_3
    invoke-virtual {v0}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v5

    invoke-interface {v1, v5}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    add-int/lit8 v2, v2, 0x1

    goto :goto_1

    :cond_4
    sget-object v0, LX96Raw512;->WAYS:[Ljava/lang/String;

    iget v2, p0, LX96Raw512;->n:I

    aget-object v0, v0, v2

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v2

    iget-wide v6, p0, LX96Raw512;->sent:J

    sub-long/2addr v2, v6

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ": session stands after "

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v2, v3}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, LX96Raw512;->note(Ljava/lang/String;)V

    iput v5, p0, LX96Raw512;->left:I

    iput v4, p0, LX96Raw512;->nth:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v2

    iput-wide v2, p0, LX96Raw512;->sent:J

    iget-object v0, p0, LX96Raw512;->mine:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v2

    invoke-virtual {v0, v1, p0, v2}, Landroid/hardware/camera2/CameraCaptureSession;->captureBurst(Ljava/util/List;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    iget-object v0, p0, LX96Raw512;->focus:Ljava/lang/Float;

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "sent, focus "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, LX96Raw512;->said(Ljava/lang/String;)V

    return-void
.end method

.method private store()V
    .locals 28

    move-object/from16 v1, p0

    const-string v8, ": "

    const-string v0, "CELLS OF "

    const-string v2, ", "

    iget-object v9, v1, LX96Raw512;->pic:Landroid/media/Image;

    const/4 v3, 0x0

    iput-object v3, v1, LX96Raw512;->pic:Landroid/media/Image;

    iget-object v3, v1, LX96Raw512;->result:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v10

    iget v4, v1, LX96Raw512;->n:I

    add-int/lit8 v5, v4, 0x1

    sget-object v6, LX96Raw512;->WAYS:[Ljava/lang/String;

    aget-object v4, v6, v4

    iget v6, v1, LX96Raw512;->nth:I

    add-int/lit8 v7, v6, 0x1

    iput v7, v1, LX96Raw512;->nth:I

    const-string v12, "_"

    if-lez v6, :cond_0

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v12}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, v7}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v6

    goto :goto_0

    :cond_0
    const-string v6, ""

    :goto_0
    new-instance v7, Ljava/lang/StringBuilder;

    invoke-direct {v7}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v7, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v4

    iget v5, v1, LX96Raw512;->left:I

    const/4 v12, 0x1

    sub-int/2addr v5, v12

    iput v5, v1, LX96Raw512;->left:I

    :try_start_0
    invoke-virtual {v9}, Landroid/media/Image;->getPlanes()[Landroid/media/Image$Plane;

    move-result-object v5

    const/4 v13, 0x0

    aget-object v5, v5, v13

    invoke-virtual {v5}, Landroid/media/Image$Plane;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v6

    invoke-virtual {v6}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v6

    sget-object v7, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    invoke-virtual {v6, v7}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    invoke-virtual {v5}, Landroid/media/Image$Plane;->getRowStride()I

    move-result v5

    invoke-virtual {v9}, Landroid/media/Image;->getHeight()I

    move-result v14

    invoke-virtual {v9}, Landroid/media/Image;->getWidth()I

    move-result v7

    move/from16 v16, v13

    iget-wide v12, v1, LX96Raw512;->got:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_2

    move-object/from16 v17, v9

    move-wide/from16 v18, v10

    :try_start_1
    iget-wide v9, v1, LX96Raw512;->sent:J

    sub-long/2addr v12, v9

    invoke-virtual/range {v17 .. v17}, Landroid/media/Image;->getTimestamp()J

    move-result-wide v9

    if-nez v3, :cond_1

    const-string v2, ", no result"

    move-object/from16 v21, v0

    move/from16 v22, v5

    goto :goto_1

    :cond_1
    sget-object v11, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v3, v11}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v11

    invoke-static {v11}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v11

    sget-object v15, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v3, v15}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v15

    invoke-static {v15}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v15

    move-object/from16 v21, v0

    invoke-static {v3}, LX96Big508;->seamless(Landroid/hardware/camera2/TotalCaptureResult;)Ljava/lang/String;

    move-result-object v0

    move/from16 v22, v5

    sget-object v5, Landroid/hardware/camera2/CaptureResult;->SENSOR_DYNAMIC_BLACK_LEVEL:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v3, v5}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v3

    check-cast v3, [F

    invoke-static {v3}, Ljava/util/Arrays;->toString([F)Ljava/lang/String;

    move-result-object v3

    new-instance v5, Ljava/lang/StringBuilder;

    invoke-direct {v5, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, " ns ISO "

    invoke-virtual {v5, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v15}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, ", sensor mode "

    invoke-virtual {v5, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", black "

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    :goto_1
    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v7}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, "x"

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v14}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v3, " after "

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v12, v13}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v3, " ms, taken at "

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v9, v10}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, LX96Raw512;->note(Ljava/lang/String;)V

    invoke-virtual/range {v17 .. v17}, Landroid/media/Image;->getWidth()I

    move-result v0

    const/16 v2, 0x3fc0

    if-ne v0, v2, :cond_a

    const/16 v0, 0x1068

    const/16 v2, 0xc80

    move/from16 v3, v22

    invoke-static {v6, v3, v14, v0, v2}, LX96Big508;->any(Ljava/nio/ByteBuffer;IIII)Z

    move-result v0

    if-nez v0, :cond_2

    move-object v2, v4

    move v4, v3

    move-object v3, v6

    move/from16 v6, v16

    goto/16 :goto_6

    :cond_2
    invoke-static {v6, v3, v14}, LX96Raw512;->beside(Ljava/nio/ByteBuffer;II)[D

    move-result-object v0

    invoke-static {v0}, LX96Raw512;->cell([D)I

    move-result v9

    const/4 v15, 0x1

    if-le v9, v15, :cond_3

    iput-boolean v15, v1, LX96Raw512;->raw:Z

    :cond_3
    if-ne v9, v15, :cond_4

    const-string v2, "colours in order (plain RGGB)"

    goto :goto_2

    :cond_4
    new-instance v2, Ljava/lang/StringBuilder;

    move-object/from16 v5, v21

    invoke-direct {v2, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v5, " x "

    invoke-virtual {v2, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v5, ", as they come from the sensor"

    invoke-virtual {v2, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    :goto_2
    sget-object v5, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v7, "; beside 1: %.1f 2: %.1f 4: %.1f 8: %.1f, below %.1f %.1f %.1f %.1f; "

    aget-wide v10, v0, v16

    invoke-static {v10, v11}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v20

    const/4 v15, 0x1

    aget-wide v10, v0, v15

    invoke-static {v10, v11}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v21

    const/4 v10, 0x2

    aget-wide v10, v0, v10

    invoke-static {v10, v11}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v22

    const/4 v10, 0x3

    aget-wide v10, v0, v10

    invoke-static {v10, v11}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v23

    const/4 v10, 0x4

    aget-wide v11, v0, v10

    invoke-static {v11, v12}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v24

    const/4 v11, 0x5

    aget-wide v11, v0, v11

    invoke-static {v11, v12}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v25

    const/4 v11, 0x6

    aget-wide v11, v0, v11

    invoke-static {v11, v12}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v26

    const/4 v11, 0x7

    aget-wide v11, v0, v11

    invoke-static {v11, v12}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v27

    filled-new-array/range {v20 .. v27}, [Ljava/lang/Object;

    move-result-object v0

    invoke-static {v5, v7, v0}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v6, v3, v14}, LX96Big508;->plain(Ljava/nio/ByteBuffer;II)Ljava/lang/String;

    move-result-object v5

    new-instance v7, Ljava/lang/StringBuilder;

    invoke-direct {v7}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v7, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, LX96Raw512;->note(Ljava/lang/String;)V

    invoke-direct {v1}, LX96Raw512;->file()V

    div-int/lit8 v0, v14, 0x2
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    add-int/lit16 v0, v0, -0x400

    and-int/lit8 v0, v0, -0x8

    const/16 v7, 0x800

    const/16 v5, 0x1be0    # 1.0E-41f

    move-object v2, v4

    move v4, v3

    move-object v3, v6

    move v6, v0

    :try_start_2
    invoke-direct/range {v1 .. v7}, LX96Raw512;->piece(Ljava/lang/String;Ljava/nio/ByteBuffer;IIII)V

    iget v0, v1, LX96Raw512;->n:I

    const/4 v15, 0x1

    if-eqz v0, :cond_6

    if-le v9, v15, :cond_5

    iget v0, v1, LX96Raw512;->nth:I

    if-ne v0, v15, :cond_5

    goto :goto_3

    :cond_5
    move/from16 v12, v16

    goto :goto_4

    :cond_6
    :goto_3
    move v12, v15

    :goto_4
    const/16 v0, 0x3bc0

    const/16 v5, 0x1de0

    move/from16 v6, v16

    filled-new-array {v6, v5, v0}, [I

    move-result-object v0

    div-int/lit8 v5, v14, 0x2

    add-int/lit16 v5, v5, -0x200

    and-int/lit8 v5, v5, -0x8

    add-int/lit16 v6, v14, -0x400

    and-int/lit8 v6, v6, -0x8

    const/4 v7, 0x0

    filled-new-array {v7, v5, v6}, [I

    move-result-object v9

    const/4 v13, 0x0

    :goto_5
    const/16 v5, 0x9

    if-ge v13, v5, :cond_8

    if-eq v13, v10, :cond_7

    if-eqz v12, :cond_7

    rem-int/lit8 v5, v13, 0x3

    aget v5, v0, v5

    div-int/lit8 v6, v13, 0x3

    aget v6, v9, v6

    const/16 v7, 0x400

    invoke-direct/range {v1 .. v7}, LX96Raw512;->piece(Ljava/lang/String;Ljava/nio/ByteBuffer;IIII)V

    :cond_7
    add-int/lit8 v13, v13, 0x1

    goto :goto_5

    :cond_8
    if-eqz v12, :cond_9

    invoke-static {v3, v4, v14}, LX96Raw512;->places(Ljava/nio/ByteBuffer;II)[B

    move-result-object v0

    iget-object v3, v1, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    new-instance v4, Ljava/util/zip/ZipEntry;

    array-length v5, v0

    div-int/lit16 v5, v5, 0x4000

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v6, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v7, "_places_64x"

    invoke-virtual {v6, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v5, "x64.f32"

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    invoke-direct {v4, v5}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v4}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V

    iget-object v3, v1, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {v3, v0}, Ljava/util/zip/ZipOutputStream;->write([B)V

    iget-object v0, v1, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {v0}, Ljava/util/zip/ZipOutputStream;->closeEntry()V

    :cond_9
    iget-object v0, v1, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {v0}, Ljava/util/zip/ZipOutputStream;->flush()V

    goto :goto_8

    :cond_a
    move-object v2, v4

    move-object v3, v6

    move/from16 v4, v22

    const/4 v6, 0x0

    :goto_6
    invoke-static {v3, v4, v14, v6, v6}, LX96Big508;->any(Ljava/nio/ByteBuffer;IIII)Z

    move-result v0

    if-eqz v0, :cond_b

    const-string v0, "12 MP in the corner"

    goto :goto_7

    :cond_b
    const-string v0, "empty"

    :goto_7
    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, LX96Raw512;->note(Ljava/lang/String;)V

    :goto_8
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v3

    sub-long v3, v3, v18

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v5, ": kept in "

    invoke-virtual {v0, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v3, v4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v3, " ms"

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, LX96Raw512;->note(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    goto :goto_a

    :catchall_0
    move-exception v0

    goto :goto_9

    :catchall_1
    move-exception v0

    move-object v2, v4

    goto :goto_9

    :catchall_2
    move-exception v0

    move-object v2, v4

    move-object/from16 v17, v9

    :goto_9
    :try_start_3
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, LX96Raw512;->note(Ljava/lang/String;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_3

    :goto_a
    invoke-virtual/range {v17 .. v17}, Landroid/media/Image;->close()V

    iget v0, v1, LX96Raw512;->left:I

    if-gtz v0, :cond_c

    invoke-direct {v1}, LX96Raw512;->next()V

    :cond_c
    return-void

    :catchall_3
    move-exception v0

    invoke-virtual/range {v17 .. v17}, Landroid/media/Image;->close()V

    throw v0
.end method

.method private take(Landroid/media/Image;)V
    .locals 4

    iget-wide v0, p0, LX96Raw512;->sent:J

    const-wide/16 v2, 0x0

    cmp-long v0, v0, v2

    if-eqz v0, :cond_3

    iget v0, p0, LX96Raw512;->left:I

    if-lez v0, :cond_3

    iget-object v0, p0, LX96Raw512;->pic:Landroid/media/Image;

    if-nez v0, :cond_3

    iget-object v0, p0, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    if-nez v0, :cond_0

    iget-object v0, p0, LX96Raw512;->file:Ljava/io/File;

    if-eqz v0, :cond_0

    goto :goto_1

    :cond_0
    iput-object p1, p0, LX96Raw512;->pic:Landroid/media/Image;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v0

    iput-wide v0, p0, LX96Raw512;->got:J

    iget-object p1, p0, LX96Raw512;->result:Landroid/hardware/camera2/TotalCaptureResult;

    if-nez p1, :cond_2

    iget-boolean p1, p0, LX96Raw512;->alone:Z

    if-eqz p1, :cond_1

    goto :goto_0

    :cond_1
    return-void

    :cond_2
    :goto_0
    invoke-direct {p0}, LX96Raw512;->store()V

    return-void

    :cond_3
    :goto_1
    invoke-virtual {p1}, Landroid/media/Image;->close()V

    const-string p1, "a picture nobody waits for"

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    return-void
.end method

.method static wanted(Ljava/lang/String;)Z
    .locals 5

    const-string v0, "probe512"

    const/4 v1, 0x0

    :try_start_0
    invoke-static {}, LX96Big508;->keep()Landroid/content/SharedPreferences;

    move-result-object v2

    invoke-interface {v2, v0, v1}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v3

    const-string v4, "x96_200probe_on.txt"

    invoke-static {v4}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v4

    if-nez v4, :cond_1

    if-eqz v3, :cond_0

    invoke-interface {v2}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    invoke-interface {p0, v0, v1}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    invoke-interface {p0}, Landroid/content/SharedPreferences$Editor;->commit()Z

    :cond_0
    return v1

    :cond_1
    invoke-static {p0}, LX96Raw512;->bit(Ljava/lang/String;)I

    move-result v4

    and-int/2addr v4, v3

    if-eqz v4, :cond_2

    return v1

    :cond_2
    invoke-interface {v2}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v2

    invoke-static {p0}, LX96Raw512;->bit(Ljava/lang/String;)I

    move-result p0

    or-int/2addr p0, v3

    invoke-interface {v2, v0, p0}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object p0

    invoke-interface {p0}, Landroid/content/SharedPreferences$Editor;->commit()Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    const/4 p0, 0x1

    return p0

    :catchall_0
    move-exception p0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v2, "test: "

    invoke-direct {v0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->say(Ljava/lang/String;)V

    return v1
.end method

.method private zipped()Ljava/lang/String;
    .locals 4

    invoke-virtual {p0}, LX96Raw512;->shut()V

    iget-object v0, p0, LX96Raw512;->file:Ljava/io/File;

    if-nez v0, :cond_0

    const-string p0, "nothing came"

    return-object p0

    :cond_0
    invoke-virtual {v0}, Ljava/io/File;->getName()Ljava/lang/String;

    move-result-object v0

    iget-object p0, p0, LX96Raw512;->file:Ljava/io/File;

    invoke-virtual {p0}, Ljava/io/File;->length()J

    move-result-wide v1

    const/16 p0, 0x14

    shr-long/2addr v1, p0

    new-instance p0, Ljava/lang/StringBuilder;

    const-string v3, "Download/"

    invoke-direct {p0, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", "

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0, v1, v2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " MB"

    invoke-virtual {p0, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method


# virtual methods
.method came(Landroid/media/Image;)V
    .locals 2

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v0

    new-instance v1, LX96Raw512$2;

    invoke-direct {v1, p0, p1}, LX96Raw512$2;-><init>(LX96Raw512;Landroid/media/Image;)V

    invoke-virtual {v0, v1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    return-void
.end method

.method decide(I)I
    .locals 0

    iget p0, p0, LX96Raw512;->n:I

    if-lez p0, :cond_0

    const/16 p0, 0x640

    return p0

    :cond_0
    return p1
.end method

.method public execute(Ljava/lang/Runnable;)V
    .locals 0

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object p0

    invoke-virtual {p0, p1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    return-void
.end method

.method look(J)V
    .locals 8

    iget-boolean v0, p0, LX96Raw512;->alone:Z

    if-eqz v0, :cond_0

    invoke-static {}, LX96Big508;->p()Ljava/util/Map;

    move-result-object v0

    const-string v1, "X96WD324"

    invoke-interface {v0, v1, v1}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    :cond_0
    iget-wide v0, p0, LX96Raw512;->t0:J

    sub-long v0, p1, v0

    const-wide/32 v2, 0x1adb0

    cmp-long v0, v0, v2

    if-lez v0, :cond_1

    invoke-direct {p0}, LX96Raw512;->zipped()Ljava/lang/String;

    move-result-object p1

    new-instance p2, Ljava/lang/StringBuilder;

    const-string v0, "stopped after 110 s, "

    invoke-direct {p2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Raw512;->end(Ljava/lang/String;)V

    return-void

    :cond_1
    iget-wide v0, p0, LX96Raw512;->sent:J

    const-wide/16 v2, 0x0

    cmp-long v4, v0, v2

    if-lez v4, :cond_2

    iget-object v4, p0, LX96Raw512;->pic:Landroid/media/Image;

    if-eqz v4, :cond_2

    iget-wide v4, p0, LX96Raw512;->got:J

    sub-long v4, p1, v4

    const-wide/16 v6, 0x5dc

    cmp-long v4, v4, v6

    if-lez v4, :cond_2

    invoke-direct {p0}, LX96Raw512;->store()V

    return-void

    :cond_2
    cmp-long v2, v0, v2

    if-lez v2, :cond_4

    iget-object v2, p0, LX96Raw512;->pic:Landroid/media/Image;

    if-nez v2, :cond_4

    iget-wide v2, p0, LX96Raw512;->got:J

    invoke-static {v0, v1, v2, v3}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v0

    sub-long v0, p1, v0

    iget-boolean v2, p0, LX96Raw512;->alone:Z

    if-eqz v2, :cond_3

    const/16 v2, 0x1b58

    goto :goto_0

    :cond_3
    const/16 v2, 0x32c8

    :goto_0
    int-to-long v2, v2

    cmp-long v0, v0, v2

    if-lez v0, :cond_4

    iget-wide v0, p0, LX96Raw512;->sent:J

    iget-wide v2, p0, LX96Raw512;->got:J

    invoke-static {v0, v1, v2, v3}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v0

    sub-long/2addr p1, v0

    const-wide/16 v0, 0x3e8

    div-long/2addr p1, v0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "nothing came for "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p1, p2}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string p1, " s"

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    invoke-direct {p0}, LX96Raw512;->next()V

    :cond_4
    return-void
.end method

.method public onCaptureBufferLost(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/view/Surface;J)V
    .locals 0

    iget-wide p1, p0, LX96Raw512;->sent:J

    const-wide/16 p4, 0x0

    cmp-long p1, p1, p4

    if-eqz p1, :cond_1

    iget-object p1, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object p1, p1, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    if-eqz p1, :cond_0

    iget-object p1, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object p1, p1, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    invoke-virtual {p1}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object p1

    if-eq p3, p1, :cond_0

    goto :goto_0

    :cond_0
    const-string p1, "the camera lost the picture"

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    iget p1, p0, LX96Raw512;->left:I

    add-int/lit8 p1, p1, -0x1

    iput p1, p0, LX96Raw512;->left:I

    if-gtz p1, :cond_1

    invoke-direct {p0}, LX96Raw512;->next()V

    :cond_1
    :goto_0
    return-void
.end method

.method public onCaptureCompleted(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V
    .locals 5

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->LENS_FOCUS_DISTANCE:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p3, v0}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Ljava/lang/Float;

    if-eqz v0, :cond_0

    iget-boolean v1, p0, LX96Raw512;->alone:Z

    if-nez v1, :cond_0

    iput-object v0, p0, LX96Raw512;->focus:Ljava/lang/Float;

    :cond_0
    iget-wide v0, p0, LX96Raw512;->sent:J

    const-wide/16 v2, 0x0

    cmp-long v0, v0, v2

    if-eqz v0, :cond_1

    iget-object v0, p0, LX96Raw512;->result:Landroid/hardware/camera2/TotalCaptureResult;

    if-nez v0, :cond_1

    iput-object p3, p0, LX96Raw512;->result:Landroid/hardware/camera2/TotalCaptureResult;

    :cond_1
    iget-boolean v0, p0, LX96Raw512;->alone:Z

    if-nez v0, :cond_2

    iget-object v0, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v0, v0, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    invoke-virtual {v0, p1, p2, p3}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;->onCaptureCompleted(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V

    goto :goto_0

    :cond_2
    sget-object p1, LX96Raw512;->WAYS:[Ljava/lang/String;

    iget p2, p0, LX96Raw512;->n:I

    aget-object p1, p1, p2

    sget-object p2, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p3, p2}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p2

    invoke-static {p2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p2

    sget-object v0, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p3, v0}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    invoke-static {p3}, LX96Big508;->seamless(Landroid/hardware/camera2/TotalCaptureResult;)Ljava/lang/String;

    move-result-object v1

    sget-object v4, Landroid/hardware/camera2/CaptureResult;->SENSOR_TIMESTAMP:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {p3, v4}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object p3

    invoke-static {p3}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p3

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ": result, "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, " ns ISO "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ", sensor mode "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, ", taken at "

    invoke-virtual {v4, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    :goto_0
    iget-wide p1, p0, LX96Raw512;->sent:J

    cmp-long p1, p1, v2

    if-eqz p1, :cond_3

    iget-object p1, p0, LX96Raw512;->pic:Landroid/media/Image;

    if-eqz p1, :cond_3

    invoke-direct {p0}, LX96Raw512;->store()V

    :cond_3
    return-void
.end method

.method public onCaptureFailed(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CaptureFailure;)V
    .locals 2

    iget-wide p1, p0, LX96Raw512;->sent:J

    const-wide/16 v0, 0x0

    cmp-long p1, p1, v0

    if-nez p1, :cond_0

    goto :goto_0

    :cond_0
    invoke-virtual {p3}, Landroid/hardware/camera2/CaptureFailure;->getReason()I

    move-result p1

    new-instance p2, Ljava/lang/StringBuilder;

    const-string p3, "the camera failed, reason "

    invoke-direct {p2, p3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    iget p1, p0, LX96Raw512;->left:I

    add-int/lit8 p1, p1, -0x1

    iput p1, p0, LX96Raw512;->left:I

    if-gtz p1, :cond_1

    invoke-direct {p0}, LX96Raw512;->next()V

    :cond_1
    :goto_0
    return-void
.end method

.method public onImageAvailable(Landroid/media/ImageReader;)V
    .locals 2

    :try_start_0
    invoke-virtual {p1}, Landroid/media/ImageReader;->acquireNextImage()Landroid/media/Image;

    move-result-object p1

    if-eqz p1, :cond_0

    invoke-direct {p0, p1}, LX96Raw512;->take(Landroid/media/Image;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception p1

    invoke-static {p1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p1

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "picture: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Raw512;->note(Ljava/lang/String;)V

    :cond_0
    return-void
.end method

.method send()V
    .locals 13
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    const-class v0, [I

    iget-object v1, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v1, v1, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    iget v2, p0, LX96Raw512;->n:I

    const/4 v3, 0x3

    const/4 v4, 0x0

    const/4 v5, 0x0

    const/4 v6, 0x2

    if-eq v2, v6, :cond_0

    if-ne v2, v3, :cond_2

    :cond_0
    sget-object v2, LX96Raw512;->VIVO:[Ljava/lang/String;

    array-length v7, v2

    move v8, v5

    :goto_0
    if-ge v8, v7, :cond_1

    aget-object v9, v2, v8

    new-instance v10, Landroid/hardware/camera2/CaptureRequest$Key;

    const-class v11, Ljava/lang/Integer;

    invoke-direct {v10, v9, v11}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v1, v10, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    add-int/lit8 v8, v8, 0x1

    goto :goto_0

    :cond_1
    sget-object v2, LX96Raw512;->SPARE:[Ljava/lang/String;

    array-length v7, v2

    move v8, v5

    :goto_1
    if-ge v8, v7, :cond_2

    aget-object v9, v2, v8

    new-instance v10, Landroid/hardware/camera2/CaptureRequest$Key;

    const-class v11, Ljava/lang/Integer;

    invoke-direct {v10, v9, v11}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v1, v10, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    add-int/lit8 v8, v8, 0x1

    goto :goto_1

    :cond_2
    iget v2, p0, LX96Raw512;->n:I

    const-string v7, "vivo.control.ai_highresolution"

    const/4 v8, 0x1

    if-ne v2, v3, :cond_3

    invoke-static {v8}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    invoke-static {v1, v7, v2}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    sget-object v2, LX96Raw512;->VIVO:[Ljava/lang/String;

    aget-object v9, v2, v5

    invoke-static {v5}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v10

    invoke-static {v1, v9, v10}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    aget-object v9, v2, v8

    invoke-static {v6}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v10

    invoke-static {v1, v9, v10}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    aget-object v2, v2, v3

    const/4 v3, 0x5

    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v3

    invoke-static {v1, v2, v3}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    :cond_3
    iget v2, p0, LX96Raw512;->n:I

    const-string v3, "vivo.control.forceSensorMode"

    if-lez v2, :cond_4

    filled-new-array {v5}, [I

    move-result-object v2

    invoke-static {v1, v3, v2}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    :cond_4
    invoke-direct {p0, v1}, LX96Raw512;->light(Landroid/hardware/camera2/CaptureRequest$Builder;)V

    iget v2, p0, LX96Raw512;->n:I

    if-eq v2, v6, :cond_5

    invoke-static {v1}, LX96Raw512;->ids(Landroid/hardware/camera2/CaptureRequest$Builder;)V

    goto :goto_3

    :cond_5
    sget-object v2, LX96Raw512;->ID:[Ljava/lang/String;

    array-length v6, v2

    move v9, v5

    :goto_2
    if-ge v9, v6, :cond_6

    aget-object v10, v2, v9

    new-instance v11, Landroid/hardware/camera2/CaptureRequest$Key;

    const-class v12, Ljava/lang/Long;

    invoke-direct {v11, v10, v12}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v1, v11, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    add-int/lit8 v9, v9, 0x1

    goto :goto_2

    :cond_6
    :goto_3
    :try_start_0
    iput-object v4, p0, LX96Raw512;->result:Landroid/hardware/camera2/TotalCaptureResult;

    iput v8, p0, LX96Raw512;->left:I

    iput v5, p0, LX96Raw512;->nth:I

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v8

    iput-wide v8, p0, LX96Raw512;->sent:J

    iget-object v2, p0, LX96Raw512;->x:LX96Big508$Shot;

    iget-object v2, v2, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v1}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v6

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v8

    invoke-virtual {v2, v6, p0, v8}, Landroid/hardware/camera2/CameraCaptureSession;->capture(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    const-string v2, "sent"

    invoke-direct {p0, v2}, LX96Raw512;->said(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :goto_4
    sget-object p0, LX96Raw512;->VIVO:[Ljava/lang/String;

    array-length v2, p0

    if-ge v5, v2, :cond_7

    aget-object p0, p0, v5

    sget-object v2, LX96Raw512;->VALUE:[I

    aget v2, v2, v5

    invoke-static {v2}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v2

    invoke-static {v1, p0, v2}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    add-int/lit8 v5, v5, 0x1

    goto :goto_4

    :cond_7
    new-instance p0, Landroid/hardware/camera2/CaptureRequest$Key;

    const-class v2, Ljava/lang/Integer;

    invoke-direct {p0, v7, v2}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v1, p0, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    invoke-static {v1}, LX96Big508;->still(Ljava/lang/Object;)Z

    new-instance p0, Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-direct {p0, v3, v0}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v1, p0, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    return-void

    :catchall_0
    move-exception p0

    :goto_5
    sget-object v2, LX96Raw512;->VIVO:[Ljava/lang/String;

    array-length v6, v2

    if-ge v5, v6, :cond_8

    aget-object v2, v2, v5

    sget-object v6, LX96Raw512;->VALUE:[I

    aget v6, v6, v5

    invoke-static {v6}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v6

    invoke-static {v1, v2, v6}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    add-int/lit8 v5, v5, 0x1

    goto :goto_5

    :cond_8
    new-instance v2, Landroid/hardware/camera2/CaptureRequest$Key;

    const-class v5, Ljava/lang/Integer;

    invoke-direct {v2, v7, v5}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v1, v2, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    invoke-static {v1}, LX96Big508;->still(Ljava/lang/Object;)Z

    new-instance v2, Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-direct {v2, v3, v0}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v1, v2, v4}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    throw p0
.end method

.method declared-synchronized shut()V
    .locals 5

    const-string v0, "test: "

    monitor-enter p0

    :try_start_0
    iget-object v1, p0, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    const/4 v2, 0x0

    iput-object v2, p0, LX96Raw512;->zip:Ljava/util/zip/ZipOutputStream;

    const-wide/16 v3, 0x0

    iput-wide v3, p0, LX96Raw512;->sent:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    if-eqz v1, :cond_0

    :try_start_1
    new-instance v3, Ljava/util/zip/ZipEntry;

    const-string v4, "info.txt"

    invoke-direct {v3, v4}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v3}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V

    iget-object v3, p0, LX96Raw512;->text:Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    const-string v4, "UTF-8"

    invoke-virtual {v3, v4}, Ljava/lang/String;->getBytes(Ljava/lang/String;)[B

    move-result-object v3

    invoke-virtual {v1, v3}, Ljava/util/zip/ZipOutputStream;->write([B)V

    invoke-virtual {v1}, Ljava/util/zip/ZipOutputStream;->closeEntry()V

    invoke-virtual {v1}, Ljava/util/zip/ZipOutputStream;->close()V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    goto :goto_0

    :catchall_0
    move-exception v1

    :try_start_2
    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Big508;->say(Ljava/lang/String;)V

    :cond_0
    :goto_0
    iget-object v0, p0, LX96Raw512;->pic:Landroid/media/Image;

    if-eqz v0, :cond_1

    invoke-virtual {v0}, Landroid/media/Image;->close()V

    iput-object v2, p0, LX96Raw512;->pic:Landroid/media/Image;
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    :cond_1
    monitor-exit p0

    return-void

    :catchall_1
    move-exception v0

    :try_start_3
    monitor-exit p0
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_1

    throw v0
.end method

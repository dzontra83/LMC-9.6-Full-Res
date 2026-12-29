.class final LX96Raw511;
.super Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;
.source "X96Raw511.java"


# static fields
.field private static final ALL:I = 0x1adb0

.field static final MODE:Ljava/lang/String; = "vivo.control.forceSensorMode"

.field static final ON:Ljava/lang/String; = "x96_200probe_on.txt"

.field private static final SPARE:[Ljava/lang/String;

.field private static final W:I = 0x3fc0

.field private static final WAIT:I = 0x32c8

.field private static done:I


# instance fields
.field private file:Ljava/io/File;

.field private got:J

.field private n:I

.field private pic:Landroid/media/Image;

.field private result:Landroid/hardware/camera2/TotalCaptureResult;

.field private sent:J

.field private final t0:J

.field private final text:Ljava/lang/StringBuilder;

.field private final ways:Ljava/util/List;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/List<",
            "Ljava/lang/String;",
            ">;"
        }
    .end annotation
.end field

.field private final x:LX96Big508$Shot;

.field private zip:Ljava/util/zip/ZipOutputStream;


# direct methods
.method static bridge synthetic -$$Nest$fgetfile(LX96Raw511;)Ljava/io/File;
    .locals 0

    iget-object p0, p0, LX96Raw511;->file:Ljava/io/File;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetpic(LX96Raw511;)Landroid/media/Image;
    .locals 0

    iget-object p0, p0, LX96Raw511;->pic:Landroid/media/Image;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetresult(LX96Raw511;)Landroid/hardware/camera2/TotalCaptureResult;
    .locals 0

    iget-object p0, p0, LX96Raw511;->result:Landroid/hardware/camera2/TotalCaptureResult;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetsent(LX96Raw511;)J
    .locals 2

    iget-wide v0, p0, LX96Raw511;->sent:J

    return-wide v0
.end method

.method static bridge synthetic -$$Nest$fgetzip(LX96Raw511;)Ljava/util/zip/ZipOutputStream;
    .locals 0

    iget-object p0, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fputgot(LX96Raw511;J)V
    .locals 0

    iput-wide p1, p0, LX96Raw511;->got:J

    return-void
.end method

.method static bridge synthetic -$$Nest$fputpic(LX96Raw511;Landroid/media/Image;)V
    .locals 0

    iput-object p1, p0, LX96Raw511;->pic:Landroid/media/Image;

    return-void
.end method

.method static bridge synthetic -$$Nest$mstore(LX96Raw511;)V
    .locals 0

    invoke-direct {p0}, LX96Raw511;->store()V

    return-void
.end method

.method static constructor <clinit>()V
    .locals 6

    const-string v4, "vivo.control.isUpscale"

    const-string v5, "vivo.control.isPAPNeeded"

    const-string v0, "vivo.control.camera_scenery_pro"

    const-string v1, "vivo.control.onlyDng"

    const-string v2, "vivo.control.isCapture"

    const-string v3, "vivo.control.sensorMode"

    filled-new-array/range {v0 .. v5}, [Ljava/lang/String;

    move-result-object v0

    sput-object v0, LX96Raw511;->SPARE:[Ljava/lang/String;

    return-void
.end method

.method constructor <init>(LX96Big508$Shot;)V
    .locals 7

    invoke-direct {p0}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;-><init>()V

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    iput-object v0, p0, LX96Raw511;->ways:Ljava/util/List;

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    iput-object v1, p0, LX96Raw511;->text:Ljava/lang/StringBuilder;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iput-wide v1, p0, LX96Raw511;->t0:J

    iput-object p1, p0, LX96Raw511;->x:LX96Big508$Shot;

    sget v1, LX96Raw511;->done:I

    iget-object v2, p1, LX96Big508$Shot;->cam:Ljava/lang/String;

    invoke-static {v2}, LX96Raw511;->bit(Ljava/lang/String;)I

    move-result v2

    or-int/2addr v1, v2

    sput v1, LX96Raw511;->done:I

    const-string v1, "now"

    invoke-interface {v0, v1}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    const-string v1, "few"

    invoke-interface {v0, v1}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    invoke-direct {p0}, LX96Raw511;->modes()[I

    move-result-object v0

    array-length v1, v0

    const/4 v2, 0x0

    :goto_0
    if-ge v2, v1, :cond_0

    aget v3, v0, v2

    iget-object v4, p0, LX96Raw511;->ways:Ljava/util/List;

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v6, "mode"

    invoke-direct {v5, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-interface {v4, v3}, Ljava/util/List;->add(Ljava/lang/Object;)Z

    add-int/lit8 v2, v2, 0x1

    goto :goto_0

    :cond_0
    iget-object v0, p1, LX96Big508$Shot;->cam:Ljava/lang/String;

    iget-object v1, p0, LX96Raw511;->ways:Ljava/util/List;

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    iget-wide v2, p1, LX96Big508$Shot;->et:J

    long-to-double v2, v2

    iget-wide v4, p1, LX96Big508$Shot;->light:D

    mul-double/2addr v2, v4

    invoke-static {v2, v3}, Ljava/lang/Math;->round(D)J

    move-result-wide v2

    iget p1, p1, LX96Big508$Shot;->iso:I

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v5, "test of the 200 MP camera "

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

    invoke-direct {p0, p1}, LX96Raw511;->note(Ljava/lang/String;)V

    iget-object p0, p0, LX96Raw511;->ways:Ljava/util/List;

    invoke-interface {p0}, Ljava/util/List;->size()I

    move-result p0

    mul-int/lit8 p0, p0, 0x8

    new-instance p1, Ljava/lang/StringBuilder;

    const-string v0, "200 MP test, about "

    invoke-direct {p1, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " s: hold still on something with fine texture, stay in the app"

    invoke-virtual {p1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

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

.method private copy(Ljava/io/File;)V
    .locals 7
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    const-string v0, "modes_"

    const/high16 v1, 0x10000

    new-array v1, v1, [B

    new-instance v2, Ljava/io/FileInputStream;

    invoke-direct {v2, p1}, Ljava/io/FileInputStream;-><init>(Ljava/io/File;)V

    :try_start_0
    invoke-virtual {v2, v1}, Ljava/io/FileInputStream;->read([B)I

    move-result v3
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-gtz v3, :cond_0

    invoke-virtual {v2}, Ljava/io/FileInputStream;->close()V

    return-void

    :cond_0
    :try_start_1
    iget-object v4, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    new-instance v5, Ljava/util/zip/ZipEntry;

    invoke-virtual {p1}, Ljava/io/File;->getName()Ljava/lang/String;

    move-result-object p1

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v6, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {v5, p1}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v5}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V

    :goto_0
    if-lez v3, :cond_1

    iget-object p1, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    const/4 v0, 0x0

    invoke-virtual {p1, v1, v0, v3}, Ljava/util/zip/ZipOutputStream;->write([BII)V

    invoke-virtual {v2, v1}, Ljava/io/FileInputStream;->read([B)I

    move-result v3

    goto :goto_0

    :cond_1
    iget-object p0, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {p0}, Ljava/util/zip/ZipOutputStream;->closeEntry()V
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    invoke-virtual {v2}, Ljava/io/FileInputStream;->close()V

    return-void

    :catchall_0
    move-exception p0

    :try_start_2
    invoke-virtual {v2}, Ljava/io/FileInputStream;->close()V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    goto :goto_1

    :catchall_1
    move-exception p1

    invoke-virtual {p0, p1}, Ljava/lang/Throwable;->addSuppressed(Ljava/lang/Throwable;)V

    :goto_1
    throw p0
.end method

.method static full([I)[I
    .locals 11

    const/4 v0, 0x3

    new-array v1, v0, [I

    const/4 v2, 0x0

    if-eqz p0, :cond_2

    array-length v3, p0

    const/4 v4, 0x4

    if-le v3, v4, :cond_2

    aget v3, p0, v2

    if-lez v3, :cond_2

    const/16 v5, 0xc8

    if-ge v3, v5, :cond_2

    const/4 v3, 0x1

    aget v5, p0, v3

    const/4 v6, 0x2

    if-le v5, v6, :cond_2

    move v5, v2

    move v7, v5

    :goto_0
    aget v8, p0, v2

    if-ge v5, v8, :cond_1

    if-ge v7, v0, :cond_1

    aget v8, p0, v3

    mul-int v9, v5, v8

    add-int/2addr v9, v4

    array-length v10, p0

    if-gt v9, v10, :cond_1

    mul-int v9, v5, v8

    add-int/2addr v9, v6

    aget v9, p0, v9

    const/16 v10, 0x3e80

    if-lt v9, v10, :cond_0

    mul-int/2addr v8, v5

    add-int/2addr v8, v0

    aget v8, p0, v8

    const/16 v9, 0x2ee0

    if-lt v8, v9, :cond_0

    add-int/lit8 v8, v7, 0x1

    aput v5, v1, v7

    move v7, v8

    :cond_0
    add-int/lit8 v5, v5, 0x1

    goto :goto_0

    :cond_1
    move v2, v7

    :cond_2
    invoke-static {v1, v2}, Ljava/util/Arrays;->copyOf([II)[I

    move-result-object p0

    return-object p0
.end method

.method private modes()[I
    .locals 6

    const-string v0, "sensor modes: "

    const/4 v1, 0x0

    :try_start_0
    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object v2

    const-string v3, "camera"

    invoke-virtual {v2, v3}, Landroid/app/Application;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Landroid/hardware/camera2/CameraManager;

    iget-object v3, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-object v3, v3, LX96Big508$Shot;->cam:Ljava/lang/String;

    invoke-virtual {v2, v3}, Landroid/hardware/camera2/CameraManager;->getCameraCharacteristics(Ljava/lang/String;)Landroid/hardware/camera2/CameraCharacteristics;

    move-result-object v2

    new-instance v3, Landroid/hardware/camera2/CameraCharacteristics$Key;

    const-string v4, "org.quic.camera2.sensormode.info.SensorModeTable"

    const-class v5, [I

    invoke-direct {v3, v4, v5}, Landroid/hardware/camera2/CameraCharacteristics$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v2, v3}, Landroid/hardware/camera2/CameraCharacteristics;->get(Landroid/hardware/camera2/CameraCharacteristics$Key;)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, [I

    invoke-static {v2}, LX96Raw511;->full([I)[I

    move-result-object v3

    if-nez v2, :cond_0

    const-string v2, "no table"

    goto :goto_0

    :cond_0
    invoke-static {v2}, Ljava/util/Arrays;->toString([I)Ljava/lang/String;

    move-result-object v2

    :goto_0
    invoke-static {v3}, Ljava/util/Arrays;->toString([I)Ljava/lang/String;

    move-result-object v4

    new-instance v5, Ljava/lang/StringBuilder;

    invoke-direct {v5, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, "; of full size: "

    invoke-virtual {v5, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-direct {p0, v2}, LX96Raw511;->note(Ljava/lang/String;)V

    array-length v2, v3

    if-nez v2, :cond_1

    filled-new-array {v1}, [I

    move-result-object p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object p0

    :cond_1
    return-object v3

    :catchall_0
    move-exception v2

    invoke-static {v2}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v2

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, LX96Raw511;->note(Ljava/lang/String;)V

    filled-new-array {v1}, [I

    move-result-object p0

    return-object p0
.end method

.method private next()V
    .locals 3

    const-wide/16 v0, 0x0

    iput-wide v0, p0, LX96Raw511;->sent:J

    iget v0, p0, LX96Raw511;->n:I

    add-int/lit8 v0, v0, 0x1

    iput v0, p0, LX96Raw511;->n:I

    iget-object v1, p0, LX96Raw511;->ways:Ljava/util/List;

    invoke-interface {v1}, Ljava/util/List;->size()I

    move-result v1

    if-lt v0, v1, :cond_0

    iget-object v0, p0, LX96Raw511;->x:LX96Big508$Shot;

    invoke-direct {p0}, LX96Raw511;->said()Ljava/lang/String;

    move-result-object p0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "200 MP test done: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, ". The next press takes a photo again"

    invoke-virtual {v1, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {v0, p0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void

    :cond_0
    :try_start_0
    iget-object v0, p0, LX96Raw511;->x:LX96Big508$Shot;

    invoke-static {v0}, LX96Big508;->choose(LX96Big508$Shot;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    iget-object p0, p0, LX96Raw511;->x:LX96Big508$Shot;

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "200 MP test: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {p0, v0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void
.end method

.method private note(Ljava/lang/String;)V
    .locals 5

    iget-object v0, p0, LX96Raw511;->text:Ljava/lang/StringBuilder;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v1

    iget-wide v3, p0, LX96Raw511;->t0:J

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
    .locals 9
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/io/IOException;
        }
    .end annotation

    const-string v0, "vivo\'s list of sensor modes: "

    iget-object v1, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    if-eqz v1, :cond_0

    goto/16 :goto_3

    :cond_0
    new-instance v1, Ljava/io/File;

    const-string v2, "Download"

    invoke-static {v2}, Landroid/os/Environment;->getExternalStoragePublicDirectory(Ljava/lang/String;)Ljava/io/File;

    move-result-object v2

    iget-object v3, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-object v3, v3, LX96Big508$Shot;->cam:Ljava/lang/String;

    const-string v4, "3"

    invoke-virtual {v4, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-eqz v3, :cond_1

    const-string v3, "35mm"

    goto :goto_0

    :cond_1
    const-string v3, "85mm"

    :goto_0
    sget-object v4, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {}, Ljava/lang/System;->currentTimeMillis()J

    move-result-wide v5

    invoke-static {v5, v6}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    filled-new-array {v5}, [Ljava/lang/Object;

    move-result-object v5

    const-string v6, "_%1$tH%1$tM%1$tS.zip"

    invoke-static {v4, v6, v5}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v4

    new-instance v5, Ljava/lang/StringBuilder;

    const-string v6, "X96_200MP_probe_"

    invoke-direct {v5, v6}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v5, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-direct {v1, v2, v3}, Ljava/io/File;-><init>(Ljava/io/File;Ljava/lang/String;)V

    iput-object v1, p0, LX96Raw511;->file:Ljava/io/File;

    new-instance v1, Ljava/util/zip/ZipOutputStream;

    new-instance v2, Ljava/io/BufferedOutputStream;

    new-instance v3, Ljava/io/FileOutputStream;

    iget-object v4, p0, LX96Raw511;->file:Ljava/io/File;

    invoke-direct {v3, v4}, Ljava/io/FileOutputStream;-><init>(Ljava/io/File;)V

    const/high16 v4, 0x40000

    invoke-direct {v2, v3, v4}, Ljava/io/BufferedOutputStream;-><init>(Ljava/io/OutputStream;I)V

    invoke-direct {v1, v2}, Ljava/util/zip/ZipOutputStream;-><init>(Ljava/io/OutputStream;)V

    iput-object v1, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    const/4 v2, 0x1

    invoke-virtual {v1, v2}, Ljava/util/zip/ZipOutputStream;->setLevel(I)V

    :try_start_0
    new-instance v1, Ljava/io/File;

    const-string v2, "/vendor/etc/camera/sensormode-selector"

    invoke-direct {v1, v2}, Ljava/io/File;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1}, Ljava/io/File;->listFiles()[Ljava/io/File;

    move-result-object v1

    if-nez v1, :cond_2

    const-string v2, "not to be read"

    goto :goto_1

    :cond_2
    array-length v2, v1

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " file(s)"

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    :goto_1
    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-direct {p0, v2}, LX96Raw511;->note(Ljava/lang/String;)V

    if-eqz v1, :cond_4

    array-length v2, v1

    const/4 v3, 0x0

    :goto_2
    if-ge v3, v2, :cond_4

    aget-object v4, v1, v3

    invoke-virtual {v4}, Ljava/io/File;->length()J

    move-result-wide v5

    const-wide/32 v7, 0x3d0900

    cmp-long v5, v5, v7

    if-gez v5, :cond_3

    invoke-direct {p0, v4}, LX96Raw511;->copy(Ljava/io/File;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :cond_3
    add-int/lit8 v3, v3, 0x1

    goto :goto_2

    :catchall_0
    move-exception v1

    invoke-static {v1}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, LX96Raw511;->note(Ljava/lang/String;)V

    :cond_4
    :goto_3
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

    iget-object v1, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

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

    iget-object v1, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {v1, v0}, Ljava/util/zip/ZipOutputStream;->write([B)V

    add-int/lit8 p1, p1, 0x1

    goto :goto_0

    :cond_0
    const/4 p1, 0x0

    invoke-virtual {p2, p1}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    iget-object p0, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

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

.method private said()Ljava/lang/String;
    .locals 4

    invoke-virtual {p0}, LX96Raw511;->shut()V

    iget-object v0, p0, LX96Raw511;->file:Ljava/io/File;

    if-nez v0, :cond_0

    const-string p0, "nothing came"

    return-object p0

    :cond_0
    invoke-virtual {v0}, Ljava/io/File;->getName()Ljava/lang/String;

    move-result-object v0

    iget-object p0, p0, LX96Raw511;->file:Ljava/io/File;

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

.method private store()V
    .locals 29

    move-object/from16 v1, p0

    const-string v0, " ms"

    const-string v8, ": "

    const-string v2, "CELLS OF "

    const-string v3, ", "

    iget-object v9, v1, LX96Raw511;->pic:Landroid/media/Image;

    const/4 v4, 0x0

    iput-object v4, v1, LX96Raw511;->pic:Landroid/media/Image;

    iget-object v4, v1, LX96Raw511;->result:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v10

    iget v5, v1, LX96Raw511;->n:I

    add-int/lit8 v6, v5, 0x1

    iget-object v7, v1, LX96Raw511;->ways:Ljava/util/List;

    invoke-interface {v7, v5}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v5

    check-cast v5, Ljava/lang/String;

    new-instance v7, Ljava/lang/StringBuilder;

    invoke-direct {v7}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v6, "_"

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    :try_start_0
    invoke-virtual {v9}, Landroid/media/Image;->getPlanes()[Landroid/media/Image$Plane;

    move-result-object v6

    const/4 v12, 0x0

    aget-object v6, v6, v12

    invoke-virtual {v6}, Landroid/media/Image$Plane;->getBuffer()Ljava/nio/ByteBuffer;

    move-result-object v7

    invoke-virtual {v7}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v7

    sget-object v13, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    invoke-virtual {v7, v13}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    invoke-virtual {v6}, Landroid/media/Image$Plane;->getRowStride()I

    move-result v6

    invoke-virtual {v9}, Landroid/media/Image;->getHeight()I

    move-result v13

    invoke-virtual {v9}, Landroid/media/Image;->getWidth()I

    move-result v14

    move v15, v12

    move/from16 v16, v13

    iget-wide v12, v1, LX96Raw511;->got:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_2

    move-object/from16 v17, v9

    move-wide/from16 v18, v10

    :try_start_1
    iget-wide v9, v1, LX96Raw511;->sent:J

    sub-long/2addr v12, v9

    if-nez v4, :cond_0

    const-string v3, ", no result"

    move/from16 v20, v15

    goto :goto_0

    :cond_0
    sget-object v9, Landroid/hardware/camera2/CaptureResult;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v9}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v9

    invoke-static {v9}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v9

    sget-object v10, Landroid/hardware/camera2/CaptureResult;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v10}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v10

    invoke-static {v10}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v10

    invoke-static {v4}, LX96Big508;->seamless(Landroid/hardware/camera2/TotalCaptureResult;)Ljava/lang/String;

    move-result-object v11

    move/from16 v20, v15

    sget-object v15, Landroid/hardware/camera2/CaptureResult;->SENSOR_DYNAMIC_BLACK_LEVEL:Landroid/hardware/camera2/CaptureResult$Key;

    invoke-virtual {v4, v15}, Landroid/hardware/camera2/TotalCaptureResult;->get(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;

    move-result-object v4

    check-cast v4, [F

    invoke-static {v4}, Ljava/util/Arrays;->toString([F)Ljava/lang/String;

    move-result-object v4

    new-instance v15, Ljava/lang/StringBuilder;

    invoke-direct {v15, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v15, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, " ns ISO "

    invoke-virtual {v15, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, ", sensor mode "

    invoke-virtual {v15, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v3, ", black "

    invoke-virtual {v15, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v15}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    :goto_0
    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v4, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v14}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v9, "x"

    invoke-virtual {v4, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v9, v16

    invoke-virtual {v4, v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v10, " after "

    invoke-virtual {v4, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v12, v13}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-direct {v1, v3}, LX96Raw511;->note(Ljava/lang/String;)V

    invoke-virtual/range {v17 .. v17}, Landroid/media/Image;->getWidth()I

    move-result v3

    const/16 v4, 0x3fc0

    if-ne v3, v4, :cond_9

    const/16 v3, 0x1068

    const/16 v4, 0xc80

    invoke-static {v7, v6, v9, v3, v4}, LX96Big508;->any(Ljava/nio/ByteBuffer;IIII)Z

    move-result v3

    if-nez v3, :cond_1

    goto/16 :goto_5

    :cond_1
    invoke-static {v7, v6, v9}, LX96Raw511;->beside(Ljava/nio/ByteBuffer;II)[D

    move-result-object v3

    invoke-static {v3}, LX96Raw511;->cell([D)I

    move-result v10

    const/4 v15, 0x1

    if-ne v10, v15, :cond_2

    const-string v2, "colours in order (plain RGGB)"

    goto :goto_1

    :cond_2
    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v10}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " x "

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v10}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, ", as they come from the sensor"

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    :goto_1
    sget-object v4, Ljava/util/Locale;->US:Ljava/util/Locale;

    const-string v11, "; beside 1: %.1f 2: %.1f 4: %.1f 8: %.1f, below %.1f %.1f %.1f %.1f; "

    aget-wide v12, v3, v20

    invoke-static {v12, v13}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v21

    aget-wide v12, v3, v15

    invoke-static {v12, v13}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v22

    const/4 v12, 0x2

    aget-wide v12, v3, v12

    invoke-static {v12, v13}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v23

    const/4 v12, 0x3

    aget-wide v12, v3, v12

    invoke-static {v12, v13}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v24

    const/4 v12, 0x4

    aget-wide v13, v3, v12

    invoke-static {v13, v14}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v25

    const/4 v13, 0x5

    aget-wide v13, v3, v13

    invoke-static {v13, v14}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v26

    const/4 v13, 0x6

    aget-wide v13, v3, v13

    invoke-static {v13, v14}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v27

    const/4 v13, 0x7

    aget-wide v13, v3, v13

    invoke-static {v13, v14}, Ljava/lang/Double;->valueOf(D)Ljava/lang/Double;

    move-result-object v28

    filled-new-array/range {v21 .. v28}, [Ljava/lang/Object;

    move-result-object v3

    invoke-static {v4, v11, v3}, Ljava/lang/String;->format(Ljava/util/Locale;Ljava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    invoke-static {v7, v6, v9}, LX96Big508;->plain(Ljava/nio/ByteBuffer;II)Ljava/lang/String;

    move-result-object v4

    new-instance v11, Ljava/lang/StringBuilder;

    invoke-direct {v11}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v11, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v11}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-direct {v1, v2}, LX96Raw511;->note(Ljava/lang/String;)V

    invoke-direct {v1}, LX96Raw511;->open()V

    div-int/lit8 v13, v9, 0x2
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_1

    add-int/lit16 v13, v13, -0x400

    and-int/lit8 v2, v13, -0x8

    move-object v3, v7

    const/16 v7, 0x800

    move v4, v6

    move v6, v2

    move-object v2, v5

    const/16 v5, 0x1be0    # 1.0E-41f

    :try_start_2
    invoke-direct/range {v1 .. v7}, LX96Raw511;->piece(Ljava/lang/String;Ljava/nio/ByteBuffer;IIII)V

    iget v5, v1, LX96Raw511;->n:I

    if-eqz v5, :cond_4

    if-le v10, v15, :cond_3

    goto :goto_2

    :cond_3
    move/from16 v10, v20

    goto :goto_3

    :cond_4
    :goto_2
    move v10, v15

    :goto_3
    const/16 v5, 0x3bc0

    const/16 v6, 0x1de0

    move/from16 v15, v20

    filled-new-array {v15, v6, v5}, [I

    move-result-object v11

    div-int/lit8 v13, v9, 0x2

    add-int/lit16 v13, v13, -0x200

    and-int/lit8 v5, v13, -0x8

    add-int/lit16 v13, v9, -0x400

    and-int/lit8 v6, v13, -0x8

    const/4 v15, 0x0

    filled-new-array {v15, v5, v6}, [I

    move-result-object v13

    const/4 v15, 0x0

    :goto_4
    const/16 v5, 0x9

    if-ge v15, v5, :cond_7

    if-eq v15, v12, :cond_6

    if-nez v10, :cond_5

    if-eqz v15, :cond_5

    const/16 v5, 0x8

    if-ne v15, v5, :cond_6

    :cond_5
    rem-int/lit8 v5, v15, 0x3

    aget v5, v11, v5

    div-int/lit8 v6, v15, 0x3

    aget v6, v13, v6

    const/16 v7, 0x400

    invoke-direct/range {v1 .. v7}, LX96Raw511;->piece(Ljava/lang/String;Ljava/nio/ByteBuffer;IIII)V

    :cond_6
    add-int/lit8 v15, v15, 0x1

    goto :goto_4

    :cond_7
    if-eqz v10, :cond_8

    invoke-static {v3, v4, v9}, LX96Raw511;->places(Ljava/nio/ByteBuffer;II)[B

    move-result-object v3

    iget-object v4, v1, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    new-instance v5, Ljava/util/zip/ZipEntry;

    array-length v6, v3

    div-int/lit16 v6, v6, 0x4000

    new-instance v7, Ljava/lang/StringBuilder;

    invoke-direct {v7}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v7, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v9, "_places_64x"

    invoke-virtual {v7, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v6, "x64.f32"

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v6

    invoke-direct {v5, v6}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v5}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V

    iget-object v4, v1, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {v4, v3}, Ljava/util/zip/ZipOutputStream;->write([B)V

    iget-object v3, v1, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {v3}, Ljava/util/zip/ZipOutputStream;->closeEntry()V

    :cond_8
    iget-object v3, v1, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    invoke-virtual {v3}, Ljava/util/zip/ZipOutputStream;->flush()V

    goto :goto_7

    :cond_9
    :goto_5
    move-object v2, v5

    move v4, v6

    move-object v3, v7

    move/from16 v15, v20

    invoke-static {v3, v4, v9, v15, v15}, LX96Big508;->any(Ljava/nio/ByteBuffer;IIII)Z

    move-result v3

    if-eqz v3, :cond_a

    const-string v3, "12 MP in the corner"

    goto :goto_6

    :cond_a
    const-string v3, "empty"

    :goto_6
    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v8}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v3

    invoke-direct {v1, v3}, LX96Raw511;->note(Ljava/lang/String;)V

    :goto_7
    invoke-static {}, LX96Big508;->now()J

    move-result-wide v3

    sub-long v3, v3, v18

    new-instance v5, Ljava/lang/StringBuilder;

    invoke-direct {v5}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v5, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v6, ": kept in "

    invoke-virtual {v5, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v3, v4}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v5, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v5}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, LX96Raw511;->note(Ljava/lang/String;)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    goto :goto_9

    :catchall_0
    move-exception v0

    goto :goto_8

    :catchall_1
    move-exception v0

    move-object v2, v5

    goto :goto_8

    :catchall_2
    move-exception v0

    move-object v2, v5

    move-object/from16 v17, v9

    :goto_8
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

    invoke-direct {v1, v0}, LX96Raw511;->note(Ljava/lang/String;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_3

    :goto_9
    invoke-virtual/range {v17 .. v17}, Landroid/media/Image;->close()V

    invoke-direct {v1}, LX96Raw511;->next()V

    return-void

    :catchall_3
    move-exception v0

    invoke-virtual/range {v17 .. v17}, Landroid/media/Image;->close()V

    throw v0
.end method

.method static wanted(Ljava/lang/String;)Z
    .locals 1

    sget v0, LX96Raw511;->done:I

    invoke-static {p0}, LX96Raw511;->bit(Ljava/lang/String;)I

    move-result p0

    and-int/2addr p0, v0

    if-nez p0, :cond_0

    const-string p0, "x96_200probe_on.txt"

    invoke-static {p0}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result p0

    if-eqz p0, :cond_0

    const/4 p0, 0x1

    return p0

    :cond_0
    const/4 p0, 0x0

    return p0
.end method


# virtual methods
.method came(Landroid/media/Image;)V
    .locals 2

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v0

    new-instance v1, LX96Raw511$1;

    invoke-direct {v1, p0, p1}, LX96Raw511$1;-><init>(LX96Raw511;Landroid/media/Image;)V

    invoke-virtual {v0, v1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    return-void
.end method

.method look(J)V
    .locals 8

    iget-wide v0, p0, LX96Raw511;->t0:J

    sub-long v0, p1, v0

    const-wide/32 v2, 0x1adb0

    cmp-long v0, v0, v2

    if-lez v0, :cond_0

    iget-object p1, p0, LX96Raw511;->x:LX96Big508$Shot;

    invoke-direct {p0}, LX96Raw511;->said()Ljava/lang/String;

    move-result-object p0

    new-instance p2, Ljava/lang/StringBuilder;

    const-string v0, "200 MP test stopped after 110 s, "

    invoke-direct {p2, v0}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p1, p0}, LX96Big508;->over(LX96Big508$Shot;Ljava/lang/String;)V

    return-void

    :cond_0
    iget-wide v0, p0, LX96Raw511;->sent:J

    const-wide/16 v2, 0x0

    cmp-long v4, v0, v2

    if-lez v4, :cond_1

    iget-object v4, p0, LX96Raw511;->pic:Landroid/media/Image;

    if-eqz v4, :cond_1

    iget-wide v4, p0, LX96Raw511;->got:J

    sub-long v4, p1, v4

    const-wide/16 v6, 0x5dc

    cmp-long v4, v4, v6

    if-lez v4, :cond_1

    invoke-direct {p0}, LX96Raw511;->store()V

    return-void

    :cond_1
    cmp-long v2, v0, v2

    if-lez v2, :cond_2

    iget-object v2, p0, LX96Raw511;->pic:Landroid/media/Image;

    if-nez v2, :cond_2

    sub-long/2addr p1, v0

    const-wide/16 v0, 0x32c8

    cmp-long p1, p1, v0

    if-lez p1, :cond_2

    const-string p1, "nothing came for 13 s"

    invoke-direct {p0, p1}, LX96Raw511;->note(Ljava/lang/String;)V

    invoke-direct {p0}, LX96Raw511;->next()V

    :cond_2
    return-void
.end method

.method public onCaptureBufferLost(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/view/Surface;J)V
    .locals 0

    iget-wide p1, p0, LX96Raw511;->sent:J

    const-wide/16 p4, 0x0

    cmp-long p1, p1, p4

    if-eqz p1, :cond_1

    iget-object p1, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-object p1, p1, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    if-eqz p1, :cond_0

    iget-object p1, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-object p1, p1, LX96Big508$Shot;->r:Landroid/media/ImageReader;

    invoke-virtual {p1}, Landroid/media/ImageReader;->getSurface()Landroid/view/Surface;

    move-result-object p1

    if-eq p3, p1, :cond_0

    goto :goto_0

    :cond_0
    const-string p1, "the camera lost the picture"

    invoke-direct {p0, p1}, LX96Raw511;->note(Ljava/lang/String;)V

    invoke-direct {p0}, LX96Raw511;->next()V

    :cond_1
    :goto_0
    return-void
.end method

.method public onCaptureCompleted(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V
    .locals 4

    iget-wide v0, p0, LX96Raw511;->sent:J

    const-wide/16 v2, 0x0

    cmp-long v0, v0, v2

    if-eqz v0, :cond_0

    iput-object p3, p0, LX96Raw511;->result:Landroid/hardware/camera2/TotalCaptureResult;

    :cond_0
    iget-object v0, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-object v0, v0, LX96Big508$Shot;->cb:Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;

    invoke-virtual {v0, p1, p2, p3}, Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;->onCaptureCompleted(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V

    iget-wide p1, p0, LX96Raw511;->sent:J

    cmp-long p1, p1, v2

    if-eqz p1, :cond_1

    iget-object p1, p0, LX96Raw511;->pic:Landroid/media/Image;

    if-eqz p1, :cond_1

    invoke-direct {p0}, LX96Raw511;->store()V

    :cond_1
    return-void
.end method

.method public onCaptureFailed(Landroid/hardware/camera2/CameraCaptureSession;Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CaptureFailure;)V
    .locals 2

    iget-wide p1, p0, LX96Raw511;->sent:J

    const-wide/16 v0, 0x0

    cmp-long p1, p1, v0

    if-nez p1, :cond_0

    return-void

    :cond_0
    invoke-virtual {p3}, Landroid/hardware/camera2/CaptureFailure;->getReason()I

    move-result p1

    new-instance p2, Ljava/lang/StringBuilder;

    const-string p3, "the camera failed, reason "

    invoke-direct {p2, p3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {p2, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {p2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, LX96Raw511;->note(Ljava/lang/String;)V

    invoke-direct {p0}, LX96Raw511;->next()V

    return-void
.end method

.method send()V
    .locals 13
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Exception;
        }
    .end annotation

    const-string v0, " of "

    const-class v1, [I

    iget-object v2, p0, LX96Raw511;->ways:Ljava/util/List;

    iget v3, p0, LX96Raw511;->n:I

    invoke-interface {v2, v3}, Ljava/util/List;->get(I)Ljava/lang/Object;

    move-result-object v2

    check-cast v2, Ljava/lang/String;

    iget-object v3, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-object v3, v3, LX96Big508$Shot;->b:Landroid/hardware/camera2/CaptureRequest$Builder;

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v4

    const-string v6, "few"

    invoke-virtual {v2, v6}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v6

    const/4 v7, 0x0

    if-eqz v6, :cond_0

    sget-object v6, LX96Raw511;->SPARE:[Ljava/lang/String;

    array-length v8, v6

    const/4 v9, 0x0

    :goto_0
    if-ge v9, v8, :cond_0

    aget-object v10, v6, v9

    new-instance v11, Landroid/hardware/camera2/CaptureRequest$Key;

    const-class v12, Ljava/lang/Integer;

    invoke-direct {v11, v10, v12}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v3, v11, v7}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    add-int/lit8 v9, v9, 0x1

    goto :goto_0

    :cond_0
    const-string v6, "mode"

    invoke-virtual {v2, v6}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    move-result v6

    const-string v8, "vivo.control.forceSensorMode"

    if-eqz v6, :cond_1

    const/4 v6, 0x4

    invoke-virtual {v2, v6}, Ljava/lang/String;->substring(I)Ljava/lang/String;

    move-result-object v6

    invoke-static {v6}, Ljava/lang/Integer;->parseInt(Ljava/lang/String;)I

    move-result v6

    filled-new-array {v6}, [I

    move-result-object v6

    invoke-static {v3, v8, v6}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    :cond_1
    const-string v6, "vivo.control.requestId"

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v9

    invoke-static {v3, v6, v9}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-string v6, "vivo.control.frameFlag"

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v9

    invoke-static {v3, v6, v9}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    const-wide/16 v9, 0x5

    add-long/2addr v4, v9

    invoke-static {v4, v5}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v4

    const-string v5, "vivo.control.globalCaptureId"

    invoke-static {v3, v5, v4}, LX96Big508;->set(Landroid/hardware/camera2/CaptureRequest$Builder;Ljava/lang/String;Ljava/lang/Object;)V

    sget-object v4, Landroid/hardware/camera2/CaptureRequest;->SENSOR_EXPOSURE_TIME:Landroid/hardware/camera2/CaptureRequest$Key;

    iget-object v5, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-wide v5, v5, LX96Big508$Shot;->et:J

    long-to-double v5, v5

    iget-object v9, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-wide v9, v9, LX96Big508$Shot;->light:D

    mul-double/2addr v5, v9

    invoke-static {v5, v6}, Ljava/lang/Math;->round(D)J

    move-result-wide v5

    invoke-static {v5, v6}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v5

    invoke-virtual {v3, v4, v5}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    sget-object v4, Landroid/hardware/camera2/CaptureRequest;->SENSOR_SENSITIVITY:Landroid/hardware/camera2/CaptureRequest$Key;

    iget-object v5, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget v5, v5, LX96Big508$Shot;->iso:I

    invoke-static {v5}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;

    move-result-object v5

    invoke-virtual {v3, v4, v5}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    :try_start_0
    iput-object v7, p0, LX96Raw511;->result:Landroid/hardware/camera2/TotalCaptureResult;

    invoke-static {}, LX96Big508;->now()J

    move-result-wide v4

    iput-wide v4, p0, LX96Raw511;->sent:J

    iget-object v4, p0, LX96Raw511;->x:LX96Big508$Shot;

    iget-object v4, v4, LX96Big508$Shot;->s:Landroid/hardware/camera2/CameraCaptureSession;

    invoke-virtual {v3}, Landroid/hardware/camera2/CaptureRequest$Builder;->build()Landroid/hardware/camera2/CaptureRequest;

    move-result-object v5

    invoke-static {}, LX96Big508;->hand()Landroid/os/Handler;

    move-result-object v6

    invoke-virtual {v4, v5, p0, v6}, Landroid/hardware/camera2/CameraCaptureSession;->capture(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;Landroid/os/Handler;)I

    iget v4, p0, LX96Raw511;->n:I

    add-int/lit8 v4, v4, 0x1

    iget-object v5, p0, LX96Raw511;->ways:Ljava/util/List;

    invoke-interface {v5}, Ljava/util/List;->size()I

    move-result v5

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6}, Ljava/lang/StringBuilder;-><init>()V

    const-string v9, "frame "

    invoke-virtual {v6, v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v4, ", "

    invoke-virtual {v6, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v2, ": sent"

    invoke-virtual {v6, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    invoke-direct {p0, v2}, LX96Raw511;->note(Ljava/lang/String;)V

    iget v2, p0, LX96Raw511;->n:I

    add-int/lit8 v2, v2, 0x1

    iget-object p0, p0, LX96Raw511;->ways:Ljava/util/List;

    invoke-interface {p0}, Ljava/util/List;->size()I

    move-result p0

    new-instance v4, Ljava/lang/StringBuilder;

    invoke-direct {v4}, Ljava/lang/StringBuilder;-><init>()V

    const-string v5, "200 MP test: frame "

    invoke-virtual {v4, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, p0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Big508;->tell(Ljava/lang/String;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    invoke-static {v3}, LX96Big508;->still(Ljava/lang/Object;)Z

    new-instance p0, Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-direct {p0, v8, v1}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v3, p0, v7}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    return-void

    :catchall_0
    move-exception p0

    invoke-static {v3}, LX96Big508;->still(Ljava/lang/Object;)Z

    new-instance v0, Landroid/hardware/camera2/CaptureRequest$Key;

    invoke-direct {v0, v8, v1}, Landroid/hardware/camera2/CaptureRequest$Key;-><init>(Ljava/lang/String;Ljava/lang/Class;)V

    invoke-virtual {v3, v0, v7}, Landroid/hardware/camera2/CaptureRequest$Builder;->set(Landroid/hardware/camera2/CaptureRequest$Key;Ljava/lang/Object;)V

    throw p0
.end method

.method declared-synchronized shut()V
    .locals 5

    const-string v0, "test: "

    monitor-enter p0

    :try_start_0
    iget-object v1, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    const/4 v2, 0x0

    iput-object v2, p0, LX96Raw511;->zip:Ljava/util/zip/ZipOutputStream;

    const-wide/16 v3, 0x0

    iput-wide v3, p0, LX96Raw511;->sent:J
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    if-eqz v1, :cond_0

    :try_start_1
    new-instance v3, Ljava/util/zip/ZipEntry;

    const-string v4, "info.txt"

    invoke-direct {v3, v4}, Ljava/util/zip/ZipEntry;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v3}, Ljava/util/zip/ZipOutputStream;->putNextEntry(Ljava/util/zip/ZipEntry;)V

    iget-object v3, p0, LX96Raw511;->text:Ljava/lang/StringBuilder;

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
    iget-object v0, p0, LX96Raw511;->pic:Landroid/media/Image;

    if-eqz v0, :cond_1

    invoke-virtual {v0}, Landroid/media/Image;->close()V

    iput-object v2, p0, LX96Raw511;->pic:Landroid/media/Image;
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

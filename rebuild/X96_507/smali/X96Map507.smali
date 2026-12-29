.class public final LX96Map507;
.super Ljava/lang/Object;
.source "X96Map507.java"


# static fields
.field private static final DATA:Ljava/lang/ThreadLocal;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/lang/ThreadLocal<",
            "Lcom/google/googlex/gcam/ShotMetadata;",
            ">;"
        }
    .end annotation
.end field

.field static final OFF:Ljava/lang/String; = "x96_uhdr507_off.txt"


# direct methods
.method static constructor <clinit>()V
    .locals 1

    new-instance v0, Ljava/lang/ThreadLocal;

    invoke-direct {v0}, Ljava/lang/ThreadLocal;-><init>()V

    sput-object v0, LX96Map507;->DATA:Ljava/lang/ThreadLocal;

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method public static go(III)V
    .locals 28

    const-string v0, " "

    const-string v1, "X96_507 14 mm: the glow map (UHDR) follows the lens correction, "

    const-string v2, "X96_507 14 mm: glow map (UHDR) stays as it is, not known ("

    const-string v3, "X96_507 glow map: "

    const-wide/16 v4, 0x0

    :try_start_0
    sget-object v6, LX96Map507;->DATA:Ljava/lang/ThreadLocal;

    invoke-virtual {v6}, Ljava/lang/ThreadLocal;->get()Ljava/lang/Object;

    move-result-object v7

    check-cast v7, Lcom/google/googlex/gcam/ShotMetadata;

    if-lez p0, :cond_c

    if-nez v7, :cond_0

    goto/16 :goto_7

    :cond_0
    invoke-virtual {v6}, Ljava/lang/ThreadLocal;->remove()V

    invoke-static {v7}, Lcom/google/googlex/gcam/ShotMetadata;->a(Lcom/google/googlex/gcam/ShotMetadata;)J

    move-result-wide v8

    cmp-long v6, v8, v4

    if-nez v6, :cond_1

    move-wide v6, v4

    goto :goto_0

    :cond_1
    invoke-static {v8, v9, v7}, Lcom/google/googlex/gcam/GcamModuleJNI;->ShotMetadata_hdr_gain_map_get(JLcom/google/googlex/gcam/ShotMetadata;)J

    move-result-wide v6

    :goto_0
    cmp-long v8, v6, v4

    if-nez v8, :cond_2

    return-void

    :cond_2
    const/4 v8, 0x0

    invoke-static {v6, v7, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedImageU8_write_view(JLcom/google/googlex/gcam/InterleavedImageU8;)J

    move-result-wide v6
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_5

    :try_start_1
    invoke-static {v6, v7, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedWriteViewU8_read_view(JLcom/google/googlex/gcam/InterleavedWriteViewU8;)J

    move-result-wide v9
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_4

    :try_start_2
    invoke-static {v9, v10, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedReadViewU8_data(JLcom/google/googlex/gcam/InterleavedReadViewU8;)J

    move-result-wide v11

    invoke-static {v9, v10, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedReadViewU8_width(JLcom/google/googlex/gcam/InterleavedReadViewU8;)I

    move-result v13

    invoke-static {v9, v10, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedReadViewU8_height(JLcom/google/googlex/gcam/InterleavedReadViewU8;)I

    move-result v14

    invoke-static {v9, v10, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedReadViewU8_channels(JLcom/google/googlex/gcam/InterleavedReadViewU8;)I

    move-result v15

    cmp-long v16, v11, v4

    if-eqz v16, :cond_a

    if-lez v13, :cond_a

    if-lez v14, :cond_a

    if-gtz v15, :cond_3

    goto/16 :goto_5

    :cond_3
    const-string v16, "x96_uhdr507_off.txt"

    invoke-static/range {v16 .. v16}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v16

    if-nez v16, :cond_8

    invoke-static {}, LX96Fine507;->lib()Z

    move-result v16

    if-nez v16, :cond_4

    goto/16 :goto_4

    :cond_4
    invoke-static {v9, v10, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedReadViewU8_x_stride(JLcom/google/googlex/gcam/InterleavedReadViewU8;)I

    move-result v16

    move/from16 v17, v16

    invoke-static {v9, v10, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedReadViewU8_y_stride(JLcom/google/googlex/gcam/InterleavedReadViewU8;)I

    move-result v16

    invoke-static {v9, v10, v8}, Lcom/google/googlex/gcam/GcamModuleJNI;->InterleavedReadViewU8_c_stride(JLcom/google/googlex/gcam/InterleavedReadViewU8;)I

    move-result v8

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v22
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_3

    move-wide/from16 v24, v4

    int-to-long v4, v13

    move-wide/from16 v18, v4

    int-to-long v4, v14

    mul-long v4, v4, v18

    move-wide/from16 v26, v4

    int-to-long v4, v15

    mul-long v4, v4, v26

    const-wide/32 v18, 0x1e84800

    cmp-long v4, v4, v18

    if-lez v4, :cond_5

    const/4 v4, -0x3

    move v11, v8

    move v5, v15

    move/from16 v8, v16

    move/from16 v15, v17

    goto :goto_1

    :cond_5
    mul-int v4, v13, v14

    mul-int/2addr v4, v15

    :try_start_3
    invoke-static {v4}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object v21

    move/from16 v19, p1

    move/from16 v20, p2

    move/from16 v18, v15

    move/from16 v15, v17

    move/from16 v17, v8

    invoke-static/range {v11 .. v21}, LX96Map507;->warp(JIIIIIIIILjava/nio/ByteBuffer;)I

    move-result v4
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_2

    move/from16 v8, v16

    move/from16 v11, v17

    move/from16 v5, v18

    :goto_1
    const-string v12, "x"

    if-gez v4, :cond_6

    :try_start_4
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, "): "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v13}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v14}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v5}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, " steps "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v15}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v8}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v11}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " for "

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v0, p1

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move/from16 v0, p2

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_0

    move-wide/from16 v17, v6

    goto :goto_2

    :catchall_0
    move-exception v0

    goto/16 :goto_8

    :cond_6
    const-wide/16 v15, 0x64

    int-to-long v4, v4

    mul-long/2addr v4, v15

    :try_start_5
    div-long v4, v4, v26

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v15
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_2

    move-wide/from16 v17, v6

    sub-long v6, v15, v22

    :try_start_6
    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, v13}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v14}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v1, ", "

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " % moved, "

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v6, v7}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v1, " ms"

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    :goto_2
    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_1

    cmp-long v0, v9, v24

    if-eqz v0, :cond_7

    :try_start_7
    invoke-static {v9, v10}, Lcom/google/googlex/gcam/GcamModuleJNI;->delete_InterleavedReadViewU8(J)V

    :cond_7
    cmp-long v0, v17, v24

    if-eqz v0, :cond_e

    :goto_3
    invoke-static/range {v17 .. v18}, Lcom/google/googlex/gcam/GcamModuleJNI;->delete_InterleavedWriteViewU8(J)V

    return-void

    :catchall_1
    move-exception v0

    move-wide/from16 v6, v17

    goto :goto_8

    :catchall_2
    move-exception v0

    goto :goto_6

    :cond_8
    :goto_4
    move-wide/from16 v24, v4

    move-wide/from16 v17, v6

    cmp-long v0, v9, v24

    if-eqz v0, :cond_9

    invoke-static {v9, v10}, Lcom/google/googlex/gcam/GcamModuleJNI;->delete_InterleavedReadViewU8(J)V

    :cond_9
    cmp-long v0, v17, v24

    if-eqz v0, :cond_e

    goto :goto_3

    :cond_a
    :goto_5
    move-wide/from16 v24, v4

    move-wide/from16 v17, v6

    cmp-long v0, v9, v24

    if-eqz v0, :cond_b

    invoke-static {v9, v10}, Lcom/google/googlex/gcam/GcamModuleJNI;->delete_InterleavedReadViewU8(J)V
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_6

    :cond_b
    cmp-long v0, v17, v24

    if-eqz v0, :cond_e

    goto :goto_3

    :catchall_3
    move-exception v0

    move-wide/from16 v24, v4

    :goto_6
    move-wide/from16 v17, v6

    goto :goto_8

    :catchall_4
    move-exception v0

    move-wide/from16 v24, v4

    move-wide/from16 v17, v6

    move-wide/from16 v9, v24

    goto :goto_8

    :cond_c
    :goto_7
    return-void

    :catchall_5
    move-exception v0

    move-wide/from16 v24, v4

    move-wide/from16 v6, v24

    move-wide v9, v6

    :goto_8
    :try_start_8
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lacquire;->lg(Ljava/lang/String;)V
    :try_end_8
    .catchall {:try_start_8 .. :try_end_8} :catchall_7

    cmp-long v0, v9, v24

    if-eqz v0, :cond_d

    :try_start_9
    invoke-static {v9, v10}, Lcom/google/googlex/gcam/GcamModuleJNI;->delete_InterleavedReadViewU8(J)V

    :cond_d
    cmp-long v0, v6, v24

    if-eqz v0, :cond_e

    invoke-static {v6, v7}, Lcom/google/googlex/gcam/GcamModuleJNI;->delete_InterleavedWriteViewU8(J)V
    :try_end_9
    .catchall {:try_start_9 .. :try_end_9} :catchall_6

    :catchall_6
    :cond_e
    return-void

    :catchall_7
    move-exception v0

    cmp-long v1, v9, v24

    if-eqz v1, :cond_f

    :try_start_a
    invoke-static {v9, v10}, Lcom/google/googlex/gcam/GcamModuleJNI;->delete_InterleavedReadViewU8(J)V

    :cond_f
    cmp-long v1, v6, v24

    if-eqz v1, :cond_10

    invoke-static {v6, v7}, Lcom/google/googlex/gcam/GcamModuleJNI;->delete_InterleavedWriteViewU8(J)V
    :try_end_a
    .catchall {:try_start_a .. :try_end_a} :catchall_8

    :catchall_8
    :cond_10
    throw v0
.end method

.method public static meta(Lcom/google/googlex/gcam/ShotMetadata;)V
    .locals 1

    if-nez p0, :cond_0

    :try_start_0
    sget-object p0, LX96Map507;->DATA:Ljava/lang/ThreadLocal;

    invoke-virtual {p0}, Ljava/lang/ThreadLocal;->remove()V

    return-void

    :cond_0
    sget-object v0, LX96Map507;->DATA:Ljava/lang/ThreadLocal;

    invoke-virtual {v0, p0}, Ljava/lang/ThreadLocal;->set(Ljava/lang/Object;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :catchall_0
    return-void
.end method

.method private static native warp(JIIIIIIIILjava/nio/ByteBuffer;)I
.end method

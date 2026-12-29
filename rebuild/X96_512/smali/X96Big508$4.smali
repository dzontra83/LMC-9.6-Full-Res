.class LX96Big508$4;
.super Ljava/lang/Object;
.source "X96Big508.java"

# interfaces
.implements Ljava/lang/Runnable;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = LX96Big508;->level(Ljava/nio/ByteBuffer;IIDIDDI)[J
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic val$b:Ljava/nio/ByteBuffer;

.field final synthetic val$bad:[Ljava/lang/Throwable;

.field final synthetic val$cells:Ljava/util/concurrent/atomic/AtomicLong;

.field final synthetic val$full:I

.field final synthetic val$h:I

.field final synthetic val$next:Ljava/util/concurrent/atomic/AtomicInteger;

.field final synthetic val$q:I

.field final synthetic val$rim:I

.field final synthetic val$rs:I

.field final synthetic val$top:Ljava/util/concurrent/atomic/AtomicInteger;

.field final synthetic val$wb:I

.field final synthetic val$wr:I


# direct methods
.method constructor <init>(Ljava/nio/ByteBuffer;ILjava/util/concurrent/atomic/AtomicInteger;IIIIIILjava/util/concurrent/atomic/AtomicLong;Ljava/util/concurrent/atomic/AtomicInteger;[Ljava/lang/Throwable;)V
    .locals 0
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "()V"
        }
    .end annotation

    iput-object p1, p0, LX96Big508$4;->val$b:Ljava/nio/ByteBuffer;

    iput p2, p0, LX96Big508$4;->val$rs:I

    iput-object p3, p0, LX96Big508$4;->val$next:Ljava/util/concurrent/atomic/AtomicInteger;

    iput p4, p0, LX96Big508$4;->val$h:I

    iput p5, p0, LX96Big508$4;->val$q:I

    iput p6, p0, LX96Big508$4;->val$full:I

    iput p7, p0, LX96Big508$4;->val$wr:I

    iput p8, p0, LX96Big508$4;->val$wb:I

    iput p9, p0, LX96Big508$4;->val$rim:I

    iput-object p10, p0, LX96Big508$4;->val$cells:Ljava/util/concurrent/atomic/AtomicLong;

    iput-object p11, p0, LX96Big508$4;->val$top:Ljava/util/concurrent/atomic/AtomicInteger;

    iput-object p12, p0, LX96Big508$4;->val$bad:[Ljava/lang/Throwable;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public run()V
    .locals 21

    move-object/from16 v1, p0

    const/16 v0, 0x3fc0

    :try_start_0
    new-array v3, v0, [S

    new-array v4, v0, [S

    new-array v5, v0, [S

    new-array v6, v0, [S

    iget-object v7, v1, LX96Big508$4;->val$b:Ljava/nio/ByteBuffer;

    invoke-virtual {v7}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v7

    sget-object v8, Ljava/nio/ByteOrder;->LITTLE_ENDIAN:Ljava/nio/ByteOrder;

    invoke-virtual {v7, v8}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v7

    invoke-virtual {v7}, Ljava/nio/ByteBuffer;->asShortBuffer()Ljava/nio/ShortBuffer;

    move-result-object v11

    iget v7, v1, LX96Big508$4;->val$rs:I

    div-int/lit8 v12, v7, 0x2

    const-wide/16 v7, 0x0

    const/4 v9, 0x0

    :goto_0
    iget-object v10, v1, LX96Big508$4;->val$next:Ljava/util/concurrent/atomic/AtomicInteger;

    const/16 v13, 0x40

    invoke-virtual {v10, v13}, Ljava/util/concurrent/atomic/AtomicInteger;->getAndAdd(I)I

    move-result v10

    iget v13, v1, LX96Big508$4;->val$h:I

    if-ge v10, v13, :cond_3

    add-int/lit8 v14, v10, 0x40

    invoke-static {v14, v13}, Ljava/lang/Math;->min(II)I

    move-result v13

    move-wide v14, v7

    move v7, v10

    :goto_1
    add-int/lit8 v8, v7, 0x1

    if-ge v8, v13, :cond_2

    mul-int v10, v7, v12

    invoke-virtual {v11, v10}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v11, v3}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    const/16 v16, 0x0

    mul-int v2, v8, v12

    :try_start_1
    invoke-virtual {v11, v2}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v11, v4}, Ljava/nio/ShortBuffer;->get([S)Ljava/nio/ShortBuffer;

    iget v0, v1, LX96Big508$4;->val$q:I

    invoke-static {v3, v5, v0, v7}, LX96Big508;->-$$Nest$smrow([S[SII)I

    move-result v0

    move-object/from16 v17, v3

    iget v3, v1, LX96Big508$4;->val$q:I

    invoke-static {v4, v6, v3, v8}, LX96Big508;->-$$Nest$smrow([S[SII)I

    move-result v3

    invoke-static {v0, v3}, Ljava/lang/Math;->max(II)I

    move-result v0

    iget v3, v1, LX96Big508$4;->val$full:I

    add-int/lit8 v8, v3, -0x3f

    if-le v0, v8, :cond_0

    move v8, v7

    iget v7, v1, LX96Big508$4;->val$q:I

    move/from16 v18, v8

    iget v8, v1, LX96Big508$4;->val$wr:I

    move/from16 v19, v9

    iget v9, v1, LX96Big508$4;->val$wb:I

    add-int/lit8 v3, v3, -0x40

    move/from16 v20, v10

    move v10, v3

    move-object/from16 v3, v17

    move/from16 v17, v13

    move/from16 v13, v20

    move/from16 v20, v12

    move/from16 v12, v19

    invoke-static/range {v3 .. v10}, LX96Big508;->-$$Nest$smrefill([S[S[S[SIIII)I

    move-result v7

    int-to-long v7, v7

    add-long/2addr v14, v7

    goto :goto_2

    :cond_0
    move/from16 v18, v7

    move/from16 v20, v12

    move-object/from16 v3, v17

    move v12, v9

    move/from16 v17, v13

    move v13, v10

    :goto_2
    invoke-static {v12, v0}, Ljava/lang/Math;->max(II)I

    move-result v9

    iget v0, v1, LX96Big508$4;->val$rim:I

    const/16 v7, 0x3fc0

    rsub-int v0, v0, 0x3fc0

    :goto_3
    if-ge v0, v7, :cond_1

    iget v8, v1, LX96Big508$4;->val$rim:I

    sub-int v10, v0, v8

    aget-short v10, v5, v10

    aput-short v10, v5, v0

    sub-int v8, v0, v8

    aget-short v8, v6, v8

    aput-short v8, v6, v0

    add-int/lit8 v0, v0, 0x1

    goto :goto_3

    :cond_1
    invoke-virtual {v11, v13}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v11, v5}, Ljava/nio/ShortBuffer;->put([S)Ljava/nio/ShortBuffer;

    invoke-virtual {v11, v2}, Ljava/nio/Buffer;->position(I)Ljava/nio/Buffer;

    invoke-virtual {v11, v6}, Ljava/nio/ShortBuffer;->put([S)Ljava/nio/ShortBuffer;

    add-int/lit8 v0, v18, 0x2

    move v12, v7

    move v7, v0

    move v0, v12

    move/from16 v13, v17

    move/from16 v12, v20

    goto/16 :goto_1

    :cond_2
    move/from16 v20, v12

    move v12, v9

    move-wide v7, v14

    move/from16 v12, v20

    goto/16 :goto_0

    :cond_3
    const/16 v16, 0x0

    iget-object v0, v1, LX96Big508$4;->val$cells:Ljava/util/concurrent/atomic/AtomicLong;

    invoke-virtual {v0, v7, v8}, Ljava/util/concurrent/atomic/AtomicLong;->addAndGet(J)J

    :goto_4
    iget-object v0, v1, LX96Big508$4;->val$top:Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-virtual {v0}, Ljava/util/concurrent/atomic/AtomicInteger;->get()I

    move-result v0

    if-ge v0, v9, :cond_4

    iget-object v2, v1, LX96Big508$4;->val$top:Ljava/util/concurrent/atomic/AtomicInteger;

    invoke-virtual {v2, v0, v9}, Ljava/util/concurrent/atomic/AtomicInteger;->compareAndSet(II)Z

    move-result v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    if-nez v0, :cond_4

    goto :goto_4

    :catchall_0
    move-exception v0

    goto :goto_5

    :catchall_1
    move-exception v0

    const/16 v16, 0x0

    :goto_5
    iget-object v1, v1, LX96Big508$4;->val$bad:[Ljava/lang/Throwable;

    aput-object v0, v1, v16

    :cond_4
    return-void
.end method

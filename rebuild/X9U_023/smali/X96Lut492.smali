.class public final LX96Lut492;
.super Ljava/lang/Object;
.source "X96Lut492.java"


# annotations
.annotation system Ldalvik/annotation/MemberClasses;
    value = {
        LX96Lut492$Out;
    }
.end annotation


# static fields
.field static final AMOUNT:Ljava/lang/String; = "pref_lut_strength_key"

.field static final FS:Ljava/lang/String; = "#version 300 es\n#extension GL_OES_EGL_image_external_essl3 : require\nprecision highp float;precision highp sampler3D;uniform samplerExternalOES cam;uniform sampler3D lut;uniform float amount;in vec2 p;out vec4 o;vec3 L(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}uniform float haze,gain;uniform mat3 mat;const vec3 Y=vec3(.2126,.7152,.0722);vec3 grade(vec3 c){vec3 l=max(L(c)-haze,0.)/(1.-haze),r=max(mat*l,0.);r*=dot(l,Y)/max(dot(r,Y),1e-5);r=min(r*gain/(1.+(gain-1.)*max(r.r,max(r.g,r.b))),1.);return mix(r*12.92,1.055*pow(max(r,1e-5),vec3(1./2.4))-.055,step(.0031308,r));}void main(){vec3 c=clamp(texture(cam,p).rgb,0.,1.);if(gain>0.)c=grade(c);o=vec4(mix(c,texture(lut,c*(63./64.)+.5/64.).rgb,amount),1.);}"

.field static final MOST:I = 0x8

.field static final N:I = 0x40

.field static final OFF:Ljava/lang/String; = "x96_lutview492_off.txt"

.field static final ON:Ljava/lang/String; = "pref_gcam_lut_key"

.field private static final PLAIN:[F

.field static final VS:Ljava/lang/String; = "#version 300 es\nout vec2 p;void main(){p=vec2(gl_VertexID&1,gl_VertexID>>1);gl_Position=vec4(p*2.-1.,0.,1.);}"

.field static final WHICH:Ljava/lang/String; = "pref_lut_selection_key"

.field private static amount:F = 0.0f

.field private static asked:J = 0x0L

.field private static dead:Z = false

.field private static late:I = 0x0

.field private static live:LX96Lut492; = null

.field private static name:Ljava/lang/String; = ""

.field private static seen:J

.field private static sign:Ljava/lang/String;

.field private static volatile tab:Ljava/nio/ByteBuffer;

.field private static tabFile:Ljava/lang/String;

.field private static volatile tabFor:Ljava/lang/String;

.field private static tabMs:I


# instance fields
.field private d:Landroid/opengl/EGLDisplay;

.field private ec:Landroid/opengl/EGLContext;

.field private final free:Ljava/util/ArrayDeque;
    .annotation system Ldalvik/annotation/Signature;
        value = {
            "Ljava/util/ArrayDeque<",
            "LX96Lut492$Out;",
            ">;"
        }
    .end annotation
.end field

.field private final h:Landroid/os/Handler;

.field private volatile last:J

.field private lfbo:I

.field private look:I

.field private made:I

.field private over:Z

.field private pb:Landroid/opengl/EGLSurface;

.field private plain:I

.field private prog:I

.field private seenPx:Ljava/nio/ByteBuffer;

.field private shown:I

.field private slow:I

.field private sum:J

.field private tcam:I

.field private final th:Landroid/os/HandlerThread;

.field private tlut:I

.field private ua:I

.field private ug:I

.field private uh:I

.field private um:I

.field private up:Ljava/nio/ByteBuffer;

.field private worst:J


# direct methods
.method static bridge synthetic -$$Nest$fgetd(LX96Lut492;)Landroid/opengl/EGLDisplay;
    .locals 0

    iget-object p0, p0, LX96Lut492;->d:Landroid/opengl/EGLDisplay;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetec(LX96Lut492;)Landroid/opengl/EGLContext;
    .locals 0

    iget-object p0, p0, LX96Lut492;->ec:Landroid/opengl/EGLContext;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetfree(LX96Lut492;)Ljava/util/ArrayDeque;
    .locals 0

    iget-object p0, p0, LX96Lut492;->free:Ljava/util/ArrayDeque;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgeth(LX96Lut492;)Landroid/os/Handler;
    .locals 0

    iget-object p0, p0, LX96Lut492;->h:Landroid/os/Handler;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetlast(LX96Lut492;)J
    .locals 2

    iget-wide v0, p0, LX96Lut492;->last:J

    return-wide v0
.end method

.method static bridge synthetic -$$Nest$fgetmade(LX96Lut492;)I
    .locals 0

    iget p0, p0, LX96Lut492;->made:I

    return p0
.end method

.method static bridge synthetic -$$Nest$fgetover(LX96Lut492;)Z
    .locals 0

    iget-boolean p0, p0, LX96Lut492;->over:Z

    return p0
.end method

.method static bridge synthetic -$$Nest$fgetpb(LX96Lut492;)Landroid/opengl/EGLSurface;
    .locals 0

    iget-object p0, p0, LX96Lut492;->pb:Landroid/opengl/EGLSurface;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetplain(LX96Lut492;)I
    .locals 0

    iget p0, p0, LX96Lut492;->plain:I

    return p0
.end method

.method static bridge synthetic -$$Nest$fgetshown(LX96Lut492;)I
    .locals 0

    iget p0, p0, LX96Lut492;->shown:I

    return p0
.end method

.method static bridge synthetic -$$Nest$fgetslow(LX96Lut492;)I
    .locals 0

    iget p0, p0, LX96Lut492;->slow:I

    return p0
.end method

.method static bridge synthetic -$$Nest$fgetsum(LX96Lut492;)J
    .locals 2

    iget-wide v0, p0, LX96Lut492;->sum:J

    return-wide v0
.end method

.method static bridge synthetic -$$Nest$fgetth(LX96Lut492;)Landroid/os/HandlerThread;
    .locals 0

    iget-object p0, p0, LX96Lut492;->th:Landroid/os/HandlerThread;

    return-object p0
.end method

.method static bridge synthetic -$$Nest$fgetworst(LX96Lut492;)J
    .locals 2

    iget-wide v0, p0, LX96Lut492;->worst:J

    return-wide v0
.end method

.method static bridge synthetic -$$Nest$fputover(LX96Lut492;Z)V
    .locals 0

    iput-boolean p1, p0, LX96Lut492;->over:Z

    return-void
.end method

.method static bridge synthetic -$$Nest$mback(LX96Lut492;LX96Lut492$Out;)V
    .locals 0

    invoke-direct {p0, p1}, LX96Lut492;->back(LX96Lut492$Out;)V

    return-void
.end method

.method static bridge synthetic -$$Nest$mdraw(LX96Lut492;Landroid/hardware/HardwareBuffer;LX96Lut492$Out;Ljava/nio/ByteBuffer;FLX96View023$Ask;J)V
    .locals 0

    invoke-direct/range {p0 .. p7}, LX96Lut492;->draw(Landroid/hardware/HardwareBuffer;LX96Lut492$Out;Ljava/nio/ByteBuffer;FLX96View023$Ask;J)V

    return-void
.end method

.method static bridge synthetic -$$Nest$mend(LX96Lut492;)V
    .locals 0

    invoke-direct {p0}, LX96Lut492;->end()V

    return-void
.end method

.method static bridge synthetic -$$Nest$sfgetlive()LX96Lut492;
    .locals 1

    sget-object v0, LX96Lut492;->live:LX96Lut492;

    return-object v0
.end method

.method static bridge synthetic -$$Nest$sfputlive(LX96Lut492;)V
    .locals 0

    sput-object p0, LX96Lut492;->live:LX96Lut492;

    return-void
.end method

.method static bridge synthetic -$$Nest$smask(JZ)Ljava/lang/String;
    .locals 0

    invoke-static {p0, p1, p2}, LX96Lut492;->ask(JZ)Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method static bridge synthetic -$$Nest$smread(Ljava/lang/String;)V
    .locals 0

    invoke-static {p0}, LX96Lut492;->read(Ljava/lang/String;)V

    return-void
.end method

.method static constructor <clinit>()V
    .locals 1

    const/16 v0, 0xb

    new-array v0, v0, [F

    sput-object v0, LX96Lut492;->PLAIN:[F

    return-void
.end method

.method private constructor <init>()V
    .locals 4

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    new-instance v0, Landroid/os/HandlerThread;

    const-string v1, "x96lut492"

    const/4 v2, -0x8

    invoke-direct {v0, v1, v2}, Landroid/os/HandlerThread;-><init>(Ljava/lang/String;I)V

    iput-object v0, p0, LX96Lut492;->th:Landroid/os/HandlerThread;

    new-instance v1, Ljava/util/ArrayDeque;

    invoke-direct {v1}, Ljava/util/ArrayDeque;-><init>()V

    iput-object v1, p0, LX96Lut492;->free:Ljava/util/ArrayDeque;

    invoke-virtual {v0}, Landroid/os/HandlerThread;->start()V

    new-instance v1, Landroid/os/Handler;

    invoke-virtual {v0}, Landroid/os/HandlerThread;->getLooper()Landroid/os/Looper;

    move-result-object v0

    invoke-direct {v1, v0}, Landroid/os/Handler;-><init>(Landroid/os/Looper;)V

    iput-object v1, p0, LX96Lut492;->h:Landroid/os/Handler;

    new-instance v0, LX96Lut492$3;

    invoke-direct {v0, p0}, LX96Lut492$3;-><init>(LX96Lut492;)V

    const-wide/16 v2, 0xbb8

    invoke-virtual {v1, v0, v2, v3}, Landroid/os/Handler;->postDelayed(Ljava/lang/Runnable;J)Z

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    iput-wide v0, p0, LX96Lut492;->last:J

    return-void
.end method

.method private static ask(JZ)Ljava/lang/String;
    .locals 6

    sput-wide p0, LX96Lut492;->asked:J

    const-string p0, "pref_gcam_lut_key"

    invoke-static {p0}, Lmod/lens/LensValue;->SetLensKeyValue(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, Lmod/Fix/Pref;->MenuValue(Ljava/lang/String;)I

    move-result p1

    invoke-static {p0}, Lmod/lens/LensValue;->SetLensKeyValue(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    const-string v0, "pref_lut_strength_key"

    const-string v1, ""

    if-nez p1, :cond_0

    move-object v2, v1

    goto :goto_0

    :cond_0
    const-string v2, "pref_lut_selection_key"

    invoke-static {v2}, Lmod/Fix/Pref;->getKey(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v2

    invoke-static {v2}, Lmod/Fix/Pref;->getStringValue(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v2

    invoke-static {v0}, Lmod/Fix/Pref;->getKey(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v3

    invoke-static {v3}, Lmod/Fix/Pref;->getStringValue(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v3

    new-instance v4, Ljava/lang/StringBuilder;

    const-string v5, " "

    invoke-direct {v4, v5}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v4, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v4}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    :goto_0
    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v4, "="

    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v2

    sget-object v3, LX96Lut492;->sign:Ljava/lang/String;

    invoke-virtual {v2, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    const/4 v4, 0x0

    if-eqz v3, :cond_1

    if-nez p2, :cond_1

    return-object v4

    :cond_1
    sget-object v3, LX96Lut492;->sign:Ljava/lang/String;

    invoke-virtual {v2, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    sput-object v2, LX96Lut492;->sign:Ljava/lang/String;

    if-eqz p1, :cond_6

    sget-boolean p1, LX96Lut492;->dead:Z

    if-eqz p1, :cond_2

    const-string p1, "it failed before in this run"

    goto :goto_2

    :cond_2
    const-string p1, "x96_lutview492_off.txt"

    invoke-static {p1}, Lacquire;->flag154(Ljava/lang/String;)Z

    move-result v2

    if-eqz v2, :cond_3

    goto :goto_2

    :cond_3
    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;

    move-result-object p1

    invoke-static {p1}, Lcom/gcam/lut/processor/LutUtils;->getSelectedLut(Landroid/content/Context;)Ljava/lang/String;

    move-result-object p1

    if-eqz p1, :cond_5

    invoke-virtual {p1}, Ljava/lang/String;->length()I

    move-result v2

    if-nez v2, :cond_4

    goto :goto_1

    :cond_4
    move-object v1, p1

    move-object p1, v4

    goto :goto_2

    :cond_5
    :goto_1
    const-string p1, "no LUT chosen"

    :goto_2
    invoke-static {v0}, Lmod/Fix/Pref;->getKey(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    const-string v2, "1.0"

    invoke-static {v0, v2}, Lmod/Fix/Pref;->SetDefaultMenuString(Ljava/lang/String;Ljava/lang/String;)V

    :try_start_0
    invoke-static {v0}, Lmod/Fix/Pref;->getStringValue(Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Ljava/lang/Float;->parseFloat(Ljava/lang/String;)F

    move-result v0

    sput v0, LX96Lut492;->amount:F
    :try_end_0
    .catch Ljava/lang/RuntimeException; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_3

    :catch_0
    const/high16 v0, 0x3f800000    # 1.0f

    sput v0, LX96Lut492;->amount:F

    goto :goto_3

    :cond_6
    move-object p1, v4

    :goto_3
    sput-object v1, LX96Lut492;->name:Ljava/lang/String;

    if-eqz p1, :cond_7

    if-nez v3, :cond_7

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v2, "FILTERS on, plain viewfinder: "

    invoke-direct {v0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-static {p1}, LX96Lut492;->say(Ljava/lang/String;)V

    :cond_7
    invoke-virtual {v1}, Ljava/lang/String;->length()I

    move-result p1

    if-nez p1, :cond_8

    return-object v4

    :cond_8
    if-nez v3, :cond_9

    sget p1, LX96Lut492;->amount:F

    const/high16 v0, 0x42c80000    # 100.0f

    mul-float/2addr p1, v0

    invoke-static {p1}, Ljava/lang/Math;->round(F)I

    move-result p1

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v2, "FILTERS on ("

    invoke-direct {v0, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "): \'"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "\' "

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0, p1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string p0, " % in the viewfinder"

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Lut492;->say(Ljava/lang/String;)V

    :cond_9
    if-nez p2, :cond_a

    sget-object p0, LX96Lut492;->tabFor:Ljava/lang/String;

    invoke-virtual {v1, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result p0

    if-nez p0, :cond_b

    :cond_a
    move-object v4, v1

    :cond_b
    return-object v4
.end method

.method private away(LX96Lut492$Out;)V
    .locals 2

    iget-object v0, p0, LX96Lut492;->h:Landroid/os/Handler;

    new-instance v1, LX96Lut492$5;

    invoke-direct {v1, p0, p1}, LX96Lut492$5;-><init>(LX96Lut492;LX96Lut492$Out;)V

    invoke-virtual {v0, v1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    return-void
.end method

.method private declared-synchronized back(LX96Lut492$Out;)V
    .locals 1

    monitor-enter p0

    const/4 v0, 0x0

    :try_start_0
    iput-boolean v0, p1, LX96Lut492$Out;->lost:Z

    iget-boolean v0, p0, LX96Lut492;->over:Z

    if-eqz v0, :cond_0

    invoke-virtual {p1}, LX96Lut492$Out;->drop()V

    goto :goto_0

    :cond_0
    iget-object v0, p0, LX96Lut492;->free:Ljava/util/ArrayDeque;

    invoke-virtual {v0, p1}, Ljava/util/ArrayDeque;->add(Ljava/lang/Object;)Z
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    :goto_0
    monitor-exit p0

    return-void

    :catchall_0
    move-exception p1

    :try_start_1
    monitor-exit p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p1
.end method

.method public static begin()V
    .locals 3

    :try_start_0
    new-instance v0, LX96Lut492$1;

    const-string v1, "x96lut492t"

    invoke-direct {v0, v1}, LX96Lut492$1;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0}, LX96Lut492$1;->start()V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-void

    :catchall_0
    move-exception v0

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "begin: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Lut492;->say(Ljava/lang/String;)V

    return-void
.end method

.method private draw(Landroid/hardware/HardwareBuffer;LX96Lut492$Out;Ljava/nio/ByteBuffer;FLX96View023$Ask;J)V
    .locals 18

    move-object/from16 v0, p0

    move-object/from16 v1, p2

    move-object/from16 v2, p3

    move-object/from16 v3, p5

    const-string v4, "GL 0x"

    iget-object v5, v0, LX96Lut492;->ec:Landroid/opengl/EGLContext;

    if-nez v5, :cond_0

    invoke-direct {v0}, LX96Lut492;->start()V

    :cond_0
    const/4 v5, 0x0

    if-eqz v2, :cond_1

    iget-object v6, v0, LX96Lut492;->up:Ljava/nio/ByteBuffer;

    if-eq v6, v2, :cond_1

    const v6, 0x84c1

    invoke-static {v6}, Landroid/opengl/GLES30;->glActiveTexture(I)V

    invoke-virtual {v2}, Ljava/nio/ByteBuffer;->duplicate()Ljava/nio/ByteBuffer;

    move-result-object v6

    invoke-virtual {v6, v5}, Ljava/nio/ByteBuffer;->position(I)Ljava/nio/ByteBuffer;

    const/16 v14, 0x1908

    const/16 v15, 0x1401

    const v7, 0x806f

    const/4 v8, 0x0

    const v9, 0x8058

    const/16 v10, 0x40

    const/16 v11, 0x40

    const/16 v12, 0x40

    const/4 v13, 0x0

    move-object/from16 v16, v6

    invoke-static/range {v7 .. v16}, Landroid/opengl/GLES30;->glTexImage3D(IIIIIIIIILjava/nio/Buffer;)V

    iput-object v2, v0, LX96Lut492;->up:Ljava/nio/ByteBuffer;

    :cond_1
    const/4 v2, 0x1

    new-array v6, v2, [I

    iget v7, v1, LX96Lut492$Out;->fbo:I

    const v8, 0x8d40

    if-nez v7, :cond_3

    new-instance v7, Lcom/google/android/libraries/oliveoil/gl/EGLImage;

    iget-object v9, v1, LX96Lut492$Out;->hb:Landroid/hardware/HardwareBuffer;

    invoke-direct {v7, v9}, Lcom/google/android/libraries/oliveoil/gl/EGLImage;-><init>(Landroid/hardware/HardwareBuffer;)V

    iput-object v7, v1, LX96Lut492$Out;->img:Lcom/google/android/libraries/oliveoil/gl/EGLImage;

    invoke-static {v2, v6, v5}, Landroid/opengl/GLES30;->glGenRenderbuffers(I[II)V

    aget v7, v6, v5

    iput v7, v1, LX96Lut492$Out;->rbo:I

    iget v7, v1, LX96Lut492$Out;->rbo:I

    const v9, 0x8d41

    invoke-static {v9, v7}, Landroid/opengl/GLES30;->glBindRenderbuffer(II)V

    iget-object v7, v1, LX96Lut492$Out;->img:Lcom/google/android/libraries/oliveoil/gl/EGLImage;

    iget-wide v10, v7, Lcom/google/android/libraries/oliveoil/gl/EGLImage;->b:J

    invoke-static {v10, v11}, Lcom/google/android/libraries/oliveoil/gl/EGLImage;->attachToRbo(J)V

    invoke-static {v2, v6, v5}, Landroid/opengl/GLES30;->glGenFramebuffers(I[II)V

    aget v6, v6, v5

    iput v6, v1, LX96Lut492$Out;->fbo:I

    iget v6, v1, LX96Lut492$Out;->fbo:I

    invoke-static {v8, v6}, Landroid/opengl/GLES30;->glBindFramebuffer(II)V

    const v6, 0x8ce0

    iget v7, v1, LX96Lut492$Out;->rbo:I

    invoke-static {v8, v6, v9, v7}, Landroid/opengl/GLES30;->glFramebufferRenderbuffer(IIII)V

    invoke-static {v8}, Landroid/opengl/GLES30;->glCheckFramebufferStatus(I)I

    move-result v6

    const v7, 0x8cd5

    if-ne v6, v7, :cond_2

    goto :goto_0

    :cond_2
    new-instance v0, Ljava/lang/IllegalStateException;

    invoke-static {v6}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v1

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "picture for the display, GL 0x"

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-direct {v0, v1}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw v0

    :cond_3
    :goto_0
    new-instance v6, Lcom/google/android/libraries/oliveoil/gl/EGLImage;

    move-object/from16 v7, p1

    invoke-direct {v6, v7}, Lcom/google/android/libraries/oliveoil/gl/EGLImage;-><init>(Landroid/hardware/HardwareBuffer;)V

    const v7, 0x84c0

    :try_start_0
    invoke-static {v7}, Landroid/opengl/GLES30;->glActiveTexture(I)V

    iget v7, v0, LX96Lut492;->tcam:I

    const v9, 0x8d65

    invoke-static {v9, v7}, Landroid/opengl/GLES30;->glBindTexture(II)V

    iget-wide v9, v6, Lcom/google/android/libraries/oliveoil/gl/EGLImage;->b:J

    invoke-static {v9, v10}, Lcom/google/android/libraries/oliveoil/gl/EGLImage;->attachToTexture(J)V

    sget-object v7, LX96Lut492;->PLAIN:[F

    const/4 v9, 0x4

    const/4 v10, 0x5

    if-eqz v3, :cond_5

    invoke-static/range {p5 .. p7}, LX96View023;->due(LX96View023$Ask;J)Z

    move-result v7

    if-eqz v7, :cond_4

    iget v7, v0, LX96Lut492;->look:I

    invoke-static {v7}, Landroid/opengl/GLES30;->glUseProgram(I)V

    iget v7, v0, LX96Lut492;->lfbo:I

    invoke-static {v8, v7}, Landroid/opengl/GLES30;->glBindFramebuffer(II)V

    const/16 v7, 0x30

    const/16 v11, 0x24

    invoke-static {v5, v5, v7, v11}, Landroid/opengl/GLES30;->glViewport(IIII)V

    invoke-static {v10, v5, v9}, Landroid/opengl/GLES30;->glDrawArrays(III)V

    iget-object v7, v0, LX96Lut492;->seenPx:Ljava/nio/ByteBuffer;

    invoke-virtual {v7, v5}, Ljava/nio/ByteBuffer;->position(I)Ljava/nio/ByteBuffer;

    iget-object v7, v0, LX96Lut492;->seenPx:Ljava/nio/ByteBuffer;

    const/4 v11, 0x0

    const/4 v12, 0x0

    const/16 v13, 0x30

    const/16 v14, 0x24

    const/16 v15, 0x1908

    const/16 v16, 0x1401

    move-object/from16 v17, v7

    invoke-static/range {v11 .. v17}, Landroid/opengl/GLES30;->glReadPixels(IIIIIILjava/nio/Buffer;)V

    iget-object v7, v0, LX96Lut492;->seenPx:Ljava/nio/ByteBuffer;

    move-wide/from16 v11, p6

    invoke-static {v7, v3, v11, v12}, LX96View023;->learn(Ljava/nio/ByteBuffer;LX96View023$Ask;J)V

    goto :goto_1

    :cond_4
    move-wide/from16 v11, p6

    :goto_1
    invoke-static/range {p5 .. p7}, LX96View023;->now(LX96View023$Ask;J)[F

    move-result-object v7

    :cond_5
    iget v3, v0, LX96Lut492;->prog:I

    invoke-static {v3}, Landroid/opengl/GLES30;->glUseProgram(I)V

    iget v3, v0, LX96Lut492;->uh:I

    aget v11, v7, v5

    invoke-static {v3, v11}, Landroid/opengl/GLES30;->glUniform1f(IF)V

    iget v3, v0, LX96Lut492;->ug:I

    aget v11, v7, v2

    invoke-static {v3, v11}, Landroid/opengl/GLES30;->glUniform1f(IF)V

    iget v3, v0, LX96Lut492;->um:I

    const/4 v11, 0x2

    invoke-static {v3, v2, v2, v7, v11}, Landroid/opengl/GLES30;->glUniformMatrix3fv(IIZ[FI)V

    iget v2, v1, LX96Lut492$Out;->fbo:I

    invoke-static {v8, v2}, Landroid/opengl/GLES30;->glBindFramebuffer(II)V

    iget v2, v1, LX96Lut492$Out;->w:I

    iget v1, v1, LX96Lut492$Out;->h:I

    invoke-static {v5, v5, v2, v1}, Landroid/opengl/GLES30;->glViewport(IIII)V

    iget v0, v0, LX96Lut492;->ua:I

    move/from16 v1, p4

    invoke-static {v0, v1}, Landroid/opengl/GLES30;->glUniform1f(IF)V

    invoke-static {v10, v5, v9}, Landroid/opengl/GLES30;->glDrawArrays(III)V

    invoke-static {}, Landroid/opengl/GLES30;->glFinish()V

    invoke-static {}, Landroid/opengl/GLES30;->glGetError()I

    move-result v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-nez v0, :cond_6

    invoke-virtual {v6}, Lcom/google/android/libraries/oliveoil/gl/EGLImage;->close()V

    return-void

    :cond_6
    :try_start_1
    new-instance v1, Ljava/lang/IllegalStateException;

    invoke-static {v0}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    invoke-direct {v2, v4}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {v1, v0}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :catchall_0
    move-exception v0

    invoke-virtual {v6}, Lcom/google/android/libraries/oliveoil/gl/EGLImage;->close()V

    throw v0
.end method

.method private end()V
    .locals 2

    iget-object v0, p0, LX96Lut492;->h:Landroid/os/Handler;

    new-instance v1, LX96Lut492$6;

    invoke-direct {v1, p0}, LX96Lut492$6;-><init>(LX96Lut492;)V

    invoke-virtual {v0, v1}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    return-void
.end method

.method private static fail(Ljava/lang/Throwable;)V
    .locals 4

    const-class v0, LX96Lut492;

    monitor-enter v0

    :try_start_0
    sget-object v1, LX96Lut492;->live:LX96Lut492;

    const/4 v2, 0x0

    sput-object v2, LX96Lut492;->live:LX96Lut492;

    const/4 v3, 0x1

    sput-boolean v3, LX96Lut492;->dead:Z

    sput-object v2, LX96Lut492;->sign:Ljava/lang/String;

    const-string v2, ""

    sput-object v2, LX96Lut492;->name:Ljava/lang/String;

    monitor-exit v0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    invoke-virtual {p0}, Ljava/lang/Throwable;->getStackTrace()[Ljava/lang/StackTraceElement;

    move-result-object v0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    array-length v2, v0

    if-lez v2, :cond_0

    const/4 v2, 0x0

    aget-object v0, v0, v2

    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, " at "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    goto :goto_0

    :cond_0
    const-string v0, ""

    :goto_0
    new-instance v2, Ljava/lang/StringBuilder;

    const-string v3, "failed: "

    invoke-direct {v2, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "; plain viewfinder until the app starts again"

    invoke-virtual {v2, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v2}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Lut492;->say(Ljava/lang/String;)V

    if-eqz v1, :cond_1

    invoke-direct {v1}, LX96Lut492;->end()V

    :cond_1
    return-void

    :catchall_0
    move-exception p0

    :try_start_1
    monitor-exit v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    throw p0
.end method

.method public static look(Landroid/hardware/HardwareBuffer;Lows;)Landroid/hardware/HardwareBuffer;
    .locals 0

    :try_start_0
    invoke-static {p0, p1}, LX96Lut492;->next(Landroid/hardware/HardwareBuffer;Lows;)Landroid/hardware/HardwareBuffer;

    move-result-object p0
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    return-object p0

    :catchall_0
    move-exception p1

    invoke-static {p1}, LX96Lut492;->fail(Ljava/lang/Throwable;)V

    return-object p0
.end method

.method private static make(Ljava/lang/String;)I
    .locals 6

    const/4 v0, 0x1

    new-array v0, v0, [I

    invoke-static {}, Landroid/opengl/GLES30;->glCreateProgram()I

    move-result v1

    const/4 v2, 0x0

    move v3, v2

    :goto_0
    const/4 v4, 0x2

    if-ge v3, v4, :cond_3

    if-nez v3, :cond_0

    const v4, 0x8b31

    goto :goto_1

    :cond_0
    const v4, 0x8b30

    :goto_1
    invoke-static {v4}, Landroid/opengl/GLES30;->glCreateShader(I)I

    move-result v4

    if-nez v3, :cond_1

    const-string v5, "#version 300 es\nout vec2 p;void main(){p=vec2(gl_VertexID&1,gl_VertexID>>1);gl_Position=vec4(p*2.-1.,0.,1.);}"

    goto :goto_2

    :cond_1
    move-object v5, p0

    :goto_2
    invoke-static {v4, v5}, Landroid/opengl/GLES30;->glShaderSource(ILjava/lang/String;)V

    invoke-static {v4}, Landroid/opengl/GLES30;->glCompileShader(I)V

    const v5, 0x8b81

    invoke-static {v4, v5, v0, v2}, Landroid/opengl/GLES30;->glGetShaderiv(II[II)V

    aget v5, v0, v2

    if-eqz v5, :cond_2

    invoke-static {v1, v4}, Landroid/opengl/GLES30;->glAttachShader(II)V

    invoke-static {v4}, Landroid/opengl/GLES30;->glDeleteShader(I)V

    add-int/lit8 v3, v3, 0x1

    goto :goto_0

    :cond_2
    new-instance p0, Ljava/lang/IllegalStateException;

    invoke-static {v4}, Landroid/opengl/GLES30;->glGetShaderInfoLog(I)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "shader "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v3}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v2, ": "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw p0

    :cond_3
    invoke-static {v1}, Landroid/opengl/GLES30;->glLinkProgram(I)V

    const p0, 0x8b82

    invoke-static {v1, p0, v0, v2}, Landroid/opengl/GLES30;->glGetProgramiv(II[II)V

    aget p0, v0, v2

    if-eqz p0, :cond_4

    return v1

    :cond_4
    new-instance p0, Ljava/lang/IllegalStateException;

    invoke-static {v1}, Landroid/opengl/GLES30;->glGetProgramInfoLog(I)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    const-string v2, "pram: "

    invoke-direct {v1, v2}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-direct {p0, v0}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw p0
.end method

.method static mix(IBI)I
    .locals 1

    const/16 v0, 0xff

    and-int/2addr p1, v0

    sub-int/2addr p1, p0

    mul-int/2addr p1, p2

    add-int/lit16 p1, p1, 0x80

    shr-int/lit8 p1, p1, 0x8

    add-int/2addr p0, p1

    if-gez p0, :cond_0

    const/4 p0, 0x0

    return p0

    :cond_0
    if-le p0, v0, :cond_1

    return v0

    :cond_1
    return p0
.end method

.method private static need(ZLjava/lang/String;)V
    .locals 2

    if-eqz p0, :cond_0

    return-void

    :cond_0
    new-instance p0, Ljava/lang/IllegalStateException;

    invoke-static {}, Landroid/opengl/EGL14;->eglGetError()I

    move-result v0

    invoke-static {v0}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v0

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p1, " failed, EGL 0x"

    invoke-virtual {v1, p1}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p1

    invoke-direct {p0, p1}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw p0
.end method

.method private static declared-synchronized next(Landroid/hardware/HardwareBuffer;Lows;)Landroid/hardware/HardwareBuffer;
    .locals 9
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Throwable;
        }
    .end annotation

    const-class v1, LX96Lut492;

    monitor-enter v1

    :try_start_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v7

    sget-wide v2, LX96Lut492;->asked:J

    sub-long v2, v7, v2

    const-wide/16 v4, 0x1f4

    cmp-long v0, v2, v4

    const/4 v2, 0x0

    if-gtz v0, :cond_1

    sget-wide v3, LX96Lut492;->seen:J

    sub-long v3, v7, v3

    const-wide/16 v5, 0x12c

    cmp-long v0, v3, v5

    if-lez v0, :cond_0

    goto :goto_0

    :cond_0
    move-object v0, v2

    goto :goto_1

    :cond_1
    :goto_0
    const/4 v0, 0x0

    invoke-static {v7, v8, v0}, LX96Lut492;->ask(JZ)Ljava/lang/String;

    move-result-object v0

    :goto_1
    if-eqz v0, :cond_2

    new-instance v3, LX96Lut492$2;

    const-string v4, "x96lut492t"

    invoke-direct {v3, v4, v0}, LX96Lut492$2;-><init>(Ljava/lang/String;Ljava/lang/String;)V

    invoke-virtual {v3}, LX96Lut492$2;->start()V

    :cond_2
    sput-wide v7, LX96Lut492;->seen:J

    sget-object v0, LX96Lut492;->tab:Ljava/nio/ByteBuffer;

    sget-object v3, LX96Lut492;->name:Ljava/lang/String;

    invoke-virtual {v3}, Ljava/lang/String;->length()I

    move-result v3

    if-eqz v3, :cond_4

    sget-object v3, LX96Lut492;->name:Ljava/lang/String;

    sget-object v4, LX96Lut492;->tabFor:Ljava/lang/String;

    invoke-virtual {v3, v4}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v3

    if-nez v3, :cond_3

    goto :goto_2

    :cond_3
    move-object v4, v0

    goto :goto_3

    :cond_4
    :goto_2
    move-object v4, v2

    :goto_3
    sget-boolean v0, LX96Lut492;->dead:Z

    if-nez v0, :cond_a

    invoke-static {}, LX96Lut492;->photo()Z

    move-result v0

    if-nez v0, :cond_5

    goto :goto_5

    :cond_5
    invoke-static {}, LX96View023;->ask()LX96View023$Ask;

    move-result-object v6
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-nez v4, :cond_6

    if-nez v6, :cond_6

    monitor-exit v1

    return-object p0

    :cond_6
    :try_start_1
    sget-object v0, LX96Lut492;->live:LX96Lut492;

    if-nez v0, :cond_7

    new-instance v0, LX96Lut492;

    invoke-direct {v0}, LX96Lut492;-><init>()V

    sput-object v0, LX96Lut492;->live:LX96Lut492;

    :cond_7
    sget-object v2, LX96Lut492;->live:LX96Lut492;

    if-nez v4, :cond_8

    const/4 v0, 0x0

    goto :goto_4

    :cond_8
    sget v0, LX96Lut492;->amount:F

    :goto_4
    move-object v3, p0

    move v5, v0

    invoke-direct/range {v2 .. v8}, LX96Lut492;->show(Landroid/hardware/HardwareBuffer;Ljava/nio/ByteBuffer;FLX96View023$Ask;J)LX96Lut492$Out;

    move-result-object p0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    if-nez p0, :cond_9

    monitor-exit v1

    return-object v3

    :cond_9
    :try_start_2
    invoke-virtual {p1, p0}, Lows;->d(Lpci;)V

    iget-object p0, p0, LX96Lut492$Out;->hb:Landroid/hardware/HardwareBuffer;
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    monitor-exit v1

    return-object p0

    :cond_a
    :goto_5
    move-object v3, p0

    monitor-exit v1

    return-object v3

    :catchall_0
    move-exception v0

    move-object p0, v0

    :try_start_3
    monitor-exit v1
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    throw p0
.end method

.method static photo()Z
    .locals 3

    sget v0, Lmod/lens/mdmitriev/AuxButtonsLayout;->GetMode:I

    const/4 v1, 0x1

    if-eqz v0, :cond_1

    if-eq v0, v1, :cond_1

    const/4 v2, 0x6

    if-eq v0, v2, :cond_1

    const/4 v2, 0x7

    if-eq v0, v2, :cond_1

    const/16 v2, 0xa

    if-eq v0, v2, :cond_1

    const/16 v2, 0xf

    if-eq v0, v2, :cond_1

    const/16 v2, 0x10

    if-ne v0, v2, :cond_0

    goto :goto_0

    :cond_0
    const/4 v0, 0x0

    return v0

    :cond_1
    :goto_0
    return v1
.end method

.method private static read(Ljava/lang/String;)V
    .locals 14

    const-string v1, "LUT \'"

    const-string v2, "pref_lut_strength_key"

    monitor-enter v2

    :try_start_0
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v3

    new-instance v0, Ljava/io/File;

    invoke-static {}, Landroid/os/Environment;->getExternalStorageDirectory()Ljava/io/File;

    move-result-object v5

    invoke-virtual {v5}, Ljava/io/File;->getAbsolutePath()Ljava/lang/String;

    move-result-object v5

    new-instance v6, Ljava/lang/StringBuilder;

    invoke-direct {v6}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v5, "/LMC/9.6/LUTS/"

    invoke-virtual {v6, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v6}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    invoke-direct {v0, v5}, Ljava/io/File;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0}, Ljava/io/File;->length()J

    move-result-wide v5

    invoke-virtual {v0}, Ljava/io/File;->lastModified()J

    move-result-wide v7

    new-instance v9, Ljava/lang/StringBuilder;

    invoke-direct {v9}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v9, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v10, " "

    invoke-virtual {v9, v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v5, v6}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v5, " "

    invoke-virtual {v9, v5}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v9, v7, v8}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    invoke-virtual {v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v5

    sget-object v6, LX96Lut492;->tabFile:Ljava/lang/String;

    invoke-virtual {v5, v6}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v6

    if-eqz v6, :cond_0

    monitor-exit v2
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    return-void

    :cond_0
    :try_start_1
    invoke-virtual {v0}, Ljava/io/File;->exists()Z

    move-result v6

    if-eqz v6, :cond_1

    invoke-virtual {v0}, Ljava/io/File;->getPath()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, Lr2/a;->c(Ljava/lang/String;)Landroid/graphics/Bitmap;

    move-result-object v6

    const/high16 v0, 0x40000

    new-array v7, v0, [I

    const/16 v12, 0x200

    const/16 v13, 0x200

    const/4 v8, 0x0

    const/16 v9, 0x200

    const/4 v10, 0x0

    const/4 v11, 0x0

    invoke-virtual/range {v6 .. v13}, Landroid/graphics/Bitmap;->getPixels([IIIIIII)V

    invoke-virtual {v6}, Landroid/graphics/Bitmap;->recycle()V

    const/high16 v0, 0x100000

    invoke-static {v0}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object v0

    invoke-static {}, Ljava/nio/ByteOrder;->nativeOrder()Ljava/nio/ByteOrder;

    move-result-object v6

    invoke-virtual {v0, v6}, Ljava/nio/ByteBuffer;->order(Ljava/nio/ByteOrder;)Ljava/nio/ByteBuffer;

    move-result-object v0

    invoke-static {v7, v0}, LX96Lut492;->unfold([ILjava/nio/ByteBuffer;)V

    const/4 v6, 0x0

    sput-object v6, LX96Lut492;->tabFor:Ljava/lang/String;

    sput-object v0, LX96Lut492;->tab:Ljava/nio/ByteBuffer;

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v6

    sub-long/2addr v6, v3

    long-to-int v0, v6

    sput v0, LX96Lut492;->tabMs:I

    sput-object p0, LX96Lut492;->tabFor:Ljava/lang/String;

    goto :goto_0

    :cond_1
    new-instance v0, Ljava/lang/IllegalStateException;

    const-string v3, "no such file"

    invoke-direct {v0, v3}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    :catchall_0
    move-exception v0

    :try_start_2
    invoke-static {v0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object v0

    new-instance v3, Ljava/lang/StringBuilder;

    invoke-direct {v3, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "\' cannot be read ("

    invoke-virtual {v3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string p0, "): plain viewfinder"

    invoke-virtual {v3, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Lut492;->say(Ljava/lang/String;)V

    :goto_0
    sput-object v5, LX96Lut492;->tabFile:Ljava/lang/String;

    monitor-exit v2

    return-void

    :catchall_1
    move-exception v0

    move-object p0, v0

    monitor-exit v2
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    throw p0
.end method

.method static say(Ljava/lang/String;)V
    .locals 2

    const-string v0, "X96_492 "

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

.method private show(Landroid/hardware/HardwareBuffer;Ljava/nio/ByteBuffer;FLX96View023$Ask;J)LX96Lut492$Out;
    .locals 16
    .annotation system Ldalvik/annotation/Throws;
        value = {
            Ljava/lang/Throwable;
        }
    .end annotation

    move-object/from16 v1, p0

    move-wide/from16 v7, p5

    iput-wide v7, v1, LX96Lut492;->last:J

    invoke-virtual/range {p1 .. p1}, Landroid/hardware/HardwareBuffer;->getWidth()I

    move-result v0

    invoke-virtual/range {p1 .. p1}, Landroid/hardware/HardwareBuffer;->getHeight()I

    move-result v2

    invoke-direct {v1, v0, v2}, LX96Lut492;->take(II)LX96Lut492$Out;

    move-result-object v3

    const/4 v11, 0x0

    const/4 v12, 0x1

    if-nez v3, :cond_0

    iget v0, v1, LX96Lut492;->plain:I

    add-int/2addr v0, v12

    iput v0, v1, LX96Lut492;->plain:I

    return-object v11

    :cond_0
    new-instance v10, Ljava/util/concurrent/CountDownLatch;

    invoke-direct {v10, v12}, Ljava/util/concurrent/CountDownLatch;-><init>(I)V

    new-array v9, v12, [Ljava/lang/Throwable;

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v13

    iget-object v15, v1, LX96Lut492;->h:Landroid/os/Handler;

    new-instance v0, LX96Lut492$4;

    move-object/from16 v2, p1

    move-object/from16 v4, p2

    move/from16 v5, p3

    move-object/from16 v6, p4

    invoke-direct/range {v0 .. v10}, LX96Lut492$4;-><init>(LX96Lut492;Landroid/hardware/HardwareBuffer;LX96Lut492$Out;Ljava/nio/ByteBuffer;FLX96View023$Ask;J[Ljava/lang/Throwable;Ljava/util/concurrent/CountDownLatch;)V

    invoke-virtual {v15, v0}, Landroid/os/Handler;->post(Ljava/lang/Runnable;)Z

    move-result v0

    if-eqz v0, :cond_9

    const-wide/16 v4, 0x258

    sget-object v0, Ljava/util/concurrent/TimeUnit;->MILLISECONDS:Ljava/util/concurrent/TimeUnit;

    invoke-virtual {v10, v4, v5, v0}, Ljava/util/concurrent/CountDownLatch;->await(JLjava/util/concurrent/TimeUnit;)Z

    move-result v0

    if-nez v0, :cond_3

    monitor-enter v3

    :try_start_0
    invoke-virtual {v10}, Ljava/util/concurrent/CountDownLatch;->getCount()J

    move-result-wide v4

    const-wide/16 v6, 0x0

    cmp-long v0, v4, v6

    if-lez v0, :cond_2

    iput-boolean v12, v3, LX96Lut492$Out;->lost:Z

    iget v0, v1, LX96Lut492;->plain:I

    add-int/2addr v0, v12

    iput v0, v1, LX96Lut492;->plain:I

    sget v0, LX96Lut492;->late:I

    add-int/2addr v0, v12

    sput v0, LX96Lut492;->late:I

    const/4 v1, 0x3

    if-ge v0, v1, :cond_1

    monitor-exit v3

    return-object v11

    :cond_1
    new-instance v0, Ljava/lang/IllegalStateException;

    const-string v1, "GPU busy for 600 ms, three times"

    invoke-direct {v0, v1}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw v0

    :cond_2
    monitor-exit v3

    goto :goto_0

    :catchall_0
    move-exception v0

    monitor-exit v3
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    throw v0

    :cond_3
    :goto_0
    const/4 v0, 0x0

    aget-object v2, v9, v0

    if-nez v2, :cond_8

    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtimeNanos()J

    move-result-wide v4

    sub-long/2addr v4, v13

    iget-wide v6, v1, LX96Lut492;->sum:J

    add-long/2addr v6, v4

    iput-wide v6, v1, LX96Lut492;->sum:J

    iget-wide v6, v1, LX96Lut492;->worst:J

    invoke-static {v6, v7, v4, v5}, Ljava/lang/Math;->max(JJ)J

    move-result-wide v6

    iput-wide v6, v1, LX96Lut492;->worst:J

    const-wide/32 v6, 0x2625a00

    cmp-long v0, v4, v6

    if-lez v0, :cond_4

    iget v0, v1, LX96Lut492;->slow:I

    add-int/2addr v0, v12

    iput v0, v1, LX96Lut492;->slow:I

    :cond_4
    iget v0, v1, LX96Lut492;->shown:I

    add-int/lit8 v2, v0, 0x1

    iput v2, v1, LX96Lut492;->shown:I

    if-nez v0, :cond_7

    iget v0, v3, LX96Lut492$Out;->w:I

    iget v1, v3, LX96Lut492$Out;->h:I

    invoke-virtual/range {p1 .. p1}, Landroid/hardware/HardwareBuffer;->getFormat()I

    move-result v2

    invoke-static {v2}, Ljava/lang/Integer;->toHexString(I)Ljava/lang/String;

    move-result-object v2

    if-nez p2, :cond_5

    const-string v6, ", no LUT"

    goto :goto_1

    :cond_5
    sget v6, LX96Lut492;->tabMs:I

    new-instance v7, Ljava/lang/StringBuilder;

    const-string v8, ", table read in "

    invoke-direct {v7, v8}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v6, " ms"

    invoke-virtual {v7, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v7}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v6

    :goto_1
    if-nez p4, :cond_6

    const-string v7, ""

    goto :goto_2

    :cond_6
    const-string v7, ", veil off"

    :goto_2
    const-wide/32 v8, 0xf4240

    div-long/2addr v4, v8

    new-instance v8, Ljava/lang/StringBuilder;

    const-string v9, "live picture: "

    invoke-direct {v8, v9}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, "x"

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v1}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;

    const-string v0, " format 0x"

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v6}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v7}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    const-string v0, ", first one took "

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;

    const-string v0, " ms"

    invoke-virtual {v8, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    invoke-static {v0}, LX96Lut492;->say(Ljava/lang/String;)V

    :cond_7
    return-object v3

    :cond_8
    invoke-direct {v1, v3}, LX96Lut492;->back(LX96Lut492$Out;)V

    aget-object v0, v9, v0

    throw v0

    :cond_9
    new-instance v0, Ljava/lang/IllegalStateException;

    const-string v1, "thread gone"

    invoke-direct {v0, v1}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw v0
.end method

.method private static side(III)V
    .locals 3

    invoke-static {p0}, Landroid/opengl/GLES30;->glActiveTexture(I)V

    invoke-static {p1, p2}, Landroid/opengl/GLES30;->glBindTexture(II)V

    const/16 p0, 0x2800

    const/16 p2, 0x2801

    filled-new-array {p0, p2}, [I

    move-result-object p0

    const/4 p2, 0x0

    move v0, p2

    :goto_0
    const/4 v1, 0x2

    if-ge v0, v1, :cond_0

    aget v1, p0, v0

    const/16 v2, 0x2601

    invoke-static {p1, v1, v2}, Landroid/opengl/GLES30;->glTexParameteri(III)V

    add-int/lit8 v0, v0, 0x1

    goto :goto_0

    :cond_0
    const/16 p0, 0x2802

    const/16 v0, 0x2803

    filled-new-array {p0, v0}, [I

    move-result-object p0

    :goto_1
    if-ge p2, v1, :cond_1

    aget v0, p0, p2

    const v2, 0x812f

    invoke-static {p1, v0, v2}, Landroid/opengl/GLES30;->glTexParameteri(III)V

    add-int/lit8 p2, p2, 0x1

    goto :goto_1

    :cond_1
    return-void
.end method

.method private start()V
    .locals 13

    const/4 v0, 0x0

    invoke-static {v0}, Landroid/opengl/EGL14;->eglGetDisplay(I)Landroid/opengl/EGLDisplay;

    move-result-object v1

    iput-object v1, p0, LX96Lut492;->d:Landroid/opengl/EGLDisplay;

    const/4 v2, 0x2

    new-array v9, v2, [I

    const/4 v11, 0x1

    invoke-static {v1, v9, v0, v9, v11}, Landroid/opengl/EGL14;->eglInitialize(Landroid/opengl/EGLDisplay;[II[II)Z

    move-result v1

    const-string v3, "eglInitialize"

    invoke-static {v1, v3}, LX96Lut492;->need(ZLjava/lang/String;)V

    new-array v6, v11, [Landroid/opengl/EGLConfig;

    iget-object v3, p0, LX96Lut492;->d:Landroid/opengl/EGLDisplay;

    const/16 v1, 0xd

    new-array v4, v1, [I

    fill-array-data v4, :array_0

    const/4 v8, 0x1

    const/4 v10, 0x0

    const/4 v5, 0x0

    const/4 v7, 0x0

    invoke-static/range {v3 .. v10}, Landroid/opengl/EGL14;->eglChooseConfig(Landroid/opengl/EGLDisplay;[II[Landroid/opengl/EGLConfig;II[II)Z

    move-result v1

    if-eqz v1, :cond_0

    aget v1, v9, v0

    if-lez v1, :cond_0

    move v1, v11

    goto :goto_0

    :cond_0
    move v1, v0

    :goto_0
    const-string v3, "eglChooseConfig"

    invoke-static {v1, v3}, LX96Lut492;->need(ZLjava/lang/String;)V

    iget-object v1, p0, LX96Lut492;->d:Landroid/opengl/EGLDisplay;

    aget-object v3, v6, v0

    sget-object v4, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    const/16 v5, 0x3100

    const/16 v7, 0x3101

    const/16 v8, 0x3098

    const/4 v10, 0x3

    const/16 v12, 0x3038

    filled-new-array {v8, v10, v5, v7, v12}, [I

    move-result-object v5

    invoke-static {v1, v3, v4, v5, v0}, Landroid/opengl/EGL14;->eglCreateContext(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLConfig;Landroid/opengl/EGLContext;[II)Landroid/opengl/EGLContext;

    move-result-object v1

    if-eqz v1, :cond_1

    sget-object v3, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    if-ne v1, v3, :cond_2

    :cond_1
    iget-object v1, p0, LX96Lut492;->d:Landroid/opengl/EGLDisplay;

    aget-object v3, v6, v0

    sget-object v4, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    filled-new-array {v8, v10, v12}, [I

    move-result-object v5

    invoke-static {v1, v3, v4, v5, v0}, Landroid/opengl/EGL14;->eglCreateContext(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLConfig;Landroid/opengl/EGLContext;[II)Landroid/opengl/EGLContext;

    move-result-object v1

    :cond_2
    if-eqz v1, :cond_3

    sget-object v3, Landroid/opengl/EGL14;->EGL_NO_CONTEXT:Landroid/opengl/EGLContext;

    if-eq v1, v3, :cond_3

    move v3, v11

    goto :goto_1

    :cond_3
    move v3, v0

    :goto_1
    const-string v4, "eglCreateContext"

    invoke-static {v3, v4}, LX96Lut492;->need(ZLjava/lang/String;)V

    iput-object v1, p0, LX96Lut492;->ec:Landroid/opengl/EGLContext;

    iget-object v1, p0, LX96Lut492;->d:Landroid/opengl/EGLDisplay;

    aget-object v3, v6, v0

    const/16 v4, 0x3057

    const/16 v5, 0x3056

    filled-new-array {v4, v11, v5, v11, v12}, [I

    move-result-object v4

    invoke-static {v1, v3, v4, v0}, Landroid/opengl/EGL14;->eglCreatePbufferSurface(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLConfig;[II)Landroid/opengl/EGLSurface;

    move-result-object v1

    iput-object v1, p0, LX96Lut492;->pb:Landroid/opengl/EGLSurface;

    iget-object v3, p0, LX96Lut492;->d:Landroid/opengl/EGLDisplay;

    iget-object v4, p0, LX96Lut492;->ec:Landroid/opengl/EGLContext;

    invoke-static {v3, v1, v1, v4}, Landroid/opengl/EGL14;->eglMakeCurrent(Landroid/opengl/EGLDisplay;Landroid/opengl/EGLSurface;Landroid/opengl/EGLSurface;Landroid/opengl/EGLContext;)Z

    move-result v1

    const-string v3, "eglMakeCurrent"

    invoke-static {v1, v3}, LX96Lut492;->need(ZLjava/lang/String;)V

    const-string v1, "#version 300 es\n#extension GL_OES_EGL_image_external_essl3 : require\nprecision highp float;uniform samplerExternalOES cam;in vec2 p;out vec4 o;vec3 L(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}void main(){vec3 s=vec3(0.);for(int i=0;i<16;i++)s+=L(clamp(texture(cam,p+(vec2(float(i&3),float(i>>2))-1.5)/vec2(192.,144.)).rgb,0.,1.));o=vec4(sqrt(s/16.),1.);}"

    invoke-static {v1}, LX96Lut492;->make(Ljava/lang/String;)I

    move-result v1

    iput v1, p0, LX96Lut492;->look:I

    const-string v1, "#version 300 es\n#extension GL_OES_EGL_image_external_essl3 : require\nprecision highp float;precision highp sampler3D;uniform samplerExternalOES cam;uniform sampler3D lut;uniform float amount;in vec2 p;out vec4 o;vec3 L(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}uniform float haze,gain;uniform mat3 mat;const vec3 Y=vec3(.2126,.7152,.0722);vec3 grade(vec3 c){vec3 l=max(L(c)-haze,0.)/(1.-haze),r=max(mat*l,0.);r*=dot(l,Y)/max(dot(r,Y),1e-5);r=min(r*gain/(1.+(gain-1.)*max(r.r,max(r.g,r.b))),1.);return mix(r*12.92,1.055*pow(max(r,1e-5),vec3(1./2.4))-.055,step(.0031308,r));}void main(){vec3 c=clamp(texture(cam,p).rgb,0.,1.);if(gain>0.)c=grade(c);o=vec4(mix(c,texture(lut,c*(63./64.)+.5/64.).rgb,amount),1.);}"

    invoke-static {v1}, LX96Lut492;->make(Ljava/lang/String;)I

    move-result v1

    iput v1, p0, LX96Lut492;->prog:I

    invoke-static {v11, v9, v0}, Landroid/opengl/GLES30;->glGenRenderbuffers(I[II)V

    aget v1, v9, v0

    const v3, 0x8d41

    invoke-static {v3, v1}, Landroid/opengl/GLES30;->glBindRenderbuffer(II)V

    const/16 v1, 0x30

    const/16 v4, 0x24

    const v5, 0x8058

    invoke-static {v3, v5, v1, v4}, Landroid/opengl/GLES30;->glRenderbufferStorage(IIII)V

    aget v1, v9, v0

    invoke-static {v11, v9, v0}, Landroid/opengl/GLES30;->glGenFramebuffers(I[II)V

    aget v4, v9, v0

    iput v4, p0, LX96Lut492;->lfbo:I

    const v5, 0x8d40

    invoke-static {v5, v4}, Landroid/opengl/GLES30;->glBindFramebuffer(II)V

    const v4, 0x8ce0

    invoke-static {v5, v4, v3, v1}, Landroid/opengl/GLES30;->glFramebufferRenderbuffer(IIII)V

    const/16 v1, 0x1b00

    invoke-static {v1}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;

    move-result-object v1

    iput-object v1, p0, LX96Lut492;->seenPx:Ljava/nio/ByteBuffer;

    iget v1, p0, LX96Lut492;->look:I

    invoke-static {v1}, Landroid/opengl/GLES30;->glUseProgram(I)V

    iget v1, p0, LX96Lut492;->look:I

    const-string v3, "cam"

    invoke-static {v1, v3}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v1

    invoke-static {v1, v0}, Landroid/opengl/GLES30;->glUniform1i(II)V

    iget v1, p0, LX96Lut492;->prog:I

    invoke-static {v1}, Landroid/opengl/GLES30;->glUseProgram(I)V

    iget v1, p0, LX96Lut492;->prog:I

    const-string v4, "amount"

    invoke-static {v1, v4}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v1

    iput v1, p0, LX96Lut492;->ua:I

    iget v1, p0, LX96Lut492;->prog:I

    const-string v4, "haze"

    invoke-static {v1, v4}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v1

    iput v1, p0, LX96Lut492;->uh:I

    iget v1, p0, LX96Lut492;->prog:I

    const-string v4, "gain"

    invoke-static {v1, v4}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v1

    iput v1, p0, LX96Lut492;->ug:I

    iget v1, p0, LX96Lut492;->prog:I

    const-string v4, "mat"

    invoke-static {v1, v4}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v1

    iput v1, p0, LX96Lut492;->um:I

    iget v1, p0, LX96Lut492;->prog:I

    invoke-static {v1, v3}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v1

    invoke-static {v1, v0}, Landroid/opengl/GLES30;->glUniform1i(II)V

    iget v1, p0, LX96Lut492;->prog:I

    const-string v3, "lut"

    invoke-static {v1, v3}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I

    move-result v1

    invoke-static {v1, v11}, Landroid/opengl/GLES30;->glUniform1i(II)V

    invoke-static {v2, v9, v0}, Landroid/opengl/GLES30;->glGenTextures(I[II)V

    aget v0, v9, v0

    iput v0, p0, LX96Lut492;->tcam:I

    aget v0, v9, v11

    iput v0, p0, LX96Lut492;->tlut:I

    const/16 v0, 0xcf5

    const/4 v1, 0x4

    invoke-static {v0, v1}, Landroid/opengl/GLES30;->glPixelStorei(II)V

    const v0, 0x8d65

    iget v1, p0, LX96Lut492;->tcam:I

    const v2, 0x84c0

    invoke-static {v2, v0, v1}, LX96Lut492;->side(III)V

    const v0, 0x84c1

    iget p0, p0, LX96Lut492;->tlut:I

    const v1, 0x806f

    invoke-static {v0, v1, p0}, LX96Lut492;->side(III)V

    const p0, 0x8072

    const v0, 0x812f

    invoke-static {v1, p0, v0}, Landroid/opengl/GLES30;->glTexParameteri(III)V

    return-void

    nop

    :array_0
    .array-data 4
        0x3040
        0x40
        0x3033
        0x1
        0x3024
        0x8
        0x3023
        0x8
        0x3022
        0x8
        0x3021
        0x8
        0x3038
    .end array-data
.end method

.method public static still(Landroid/graphics/Bitmap;)V
    .locals 13

    :try_start_0
    sget-object v0, LX96Lut492;->tab:Ljava/nio/ByteBuffer;

    const-class v1, LX96Lut492;

    monitor-enter v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    :try_start_1
    sget-object v2, LX96Lut492;->name:Ljava/lang/String;

    invoke-virtual {v2}, Ljava/lang/String;->length()I

    move-result v2

    if-eqz v2, :cond_0

    sget-object v2, LX96Lut492;->name:Ljava/lang/String;

    sget-object v3, LX96Lut492;->tabFor:Ljava/lang/String;

    invoke-virtual {v2, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v2

    if-nez v2, :cond_1

    :cond_0
    const/4 v0, 0x0

    :cond_1
    sget-boolean v2, LX96Lut492;->dead:Z

    if-nez v2, :cond_6

    invoke-static {}, LX96Lut492;->photo()Z

    move-result v2

    if-nez v2, :cond_2

    goto/16 :goto_1

    :cond_2
    sget v2, LX96Lut492;->amount:F

    monitor-exit v1
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    if-nez v0, :cond_3

    :try_start_2
    invoke-static {}, LX96View023;->soon()Z

    move-result v1

    if-nez v1, :cond_3

    goto/16 :goto_2

    :cond_3
    invoke-virtual {p0}, Landroid/graphics/Bitmap;->getWidth()I

    move-result v3

    invoke-virtual {p0}, Landroid/graphics/Bitmap;->getHeight()I

    move-result v7

    mul-int v1, v3, v7

    new-array v4, v1, [I

    move v10, v7

    const/4 v7, 0x0

    const/4 v8, 0x0

    const/4 v5, 0x0

    move v9, v3

    move v6, v3

    move-object v3, p0

    invoke-virtual/range {v3 .. v10}, Landroid/graphics/Bitmap;->getPixels([IIIIIII)V

    move v7, v10

    const/high16 p0, 0x43800000    # 256.0f

    mul-float/2addr v2, p0

    invoke-static {v2}, Ljava/lang/Math;->round(F)I

    move-result p0

    invoke-static {v4}, LX96View023;->still([I)V

    if-nez v0, :cond_4

    move-object v1, v4

    const/4 v4, 0x0

    const/4 v5, 0x0

    const/4 v2, 0x0

    move-object v0, v3

    move v3, v6

    invoke-virtual/range {v0 .. v7}, Landroid/graphics/Bitmap;->setPixels([IIIIIII)V

    return-void

    :cond_4
    move v2, v1

    move-object v1, v4

    const/4 v4, 0x0

    :goto_0
    if-ge v4, v2, :cond_5

    aget v5, v1, v4

    shr-int/lit8 v8, v5, 0x10

    and-int/lit16 v8, v8, 0xff

    shr-int/lit8 v9, v5, 0x8

    and-int/lit16 v9, v9, 0xff

    and-int/lit16 v10, v5, 0xff

    mul-int/lit8 v11, v10, 0x3f

    add-int/lit8 v11, v11, 0x7f

    div-int/lit16 v11, v11, 0xff

    mul-int/lit8 v11, v11, 0x40

    mul-int/lit8 v12, v9, 0x3f

    add-int/lit8 v12, v12, 0x7f

    div-int/lit16 v12, v12, 0xff

    add-int/2addr v11, v12

    mul-int/lit8 v11, v11, 0x40

    mul-int/lit8 v12, v8, 0x3f

    add-int/lit8 v12, v12, 0x7f

    div-int/lit16 v12, v12, 0xff

    add-int/2addr v11, v12

    mul-int/lit8 v11, v11, 0x4

    const/high16 v12, -0x1000000

    and-int/2addr v5, v12

    invoke-virtual {v0, v11}, Ljava/nio/ByteBuffer;->get(I)B

    move-result v12

    invoke-static {v8, v12, p0}, LX96Lut492;->mix(IBI)I

    move-result v8

    shl-int/lit8 v8, v8, 0x10

    or-int/2addr v5, v8

    add-int/lit8 v8, v11, 0x1

    invoke-virtual {v0, v8}, Ljava/nio/ByteBuffer;->get(I)B

    move-result v8

    invoke-static {v9, v8, p0}, LX96Lut492;->mix(IBI)I

    move-result v8

    shl-int/lit8 v8, v8, 0x8

    or-int/2addr v5, v8

    add-int/lit8 v11, v11, 0x2

    invoke-virtual {v0, v11}, Ljava/nio/ByteBuffer;->get(I)B

    move-result v8

    invoke-static {v10, v8, p0}, LX96Lut492;->mix(IBI)I

    move-result v8

    or-int/2addr v5, v8

    aput v5, v1, v4

    add-int/lit8 v4, v4, 0x1

    goto :goto_0

    :cond_5
    const/4 v4, 0x0

    const/4 v5, 0x0

    const/4 v2, 0x0

    move-object v0, v3

    move v3, v6

    invoke-virtual/range {v0 .. v7}, Landroid/graphics/Bitmap;->setPixels([IIIIIII)V
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_1

    return-void

    :cond_6
    :goto_1
    :try_start_3
    monitor-exit v1

    return-void

    :catchall_0
    move-exception v0

    move-object p0, v0

    monitor-exit v1
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    :try_start_4
    throw p0
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_1

    :catchall_1
    move-exception v0

    move-object p0, v0

    invoke-static {p0}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;

    move-result-object p0

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v1, "still: "

    invoke-direct {v0, v1}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    invoke-virtual {v0, p0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object p0

    invoke-static {p0}, LX96Lut492;->say(Ljava/lang/String;)V

    :goto_2
    return-void
.end method

.method private declared-synchronized take(II)LX96Lut492$Out;
    .locals 2

    monitor-enter p0

    :goto_0
    :try_start_0
    iget-object v0, p0, LX96Lut492;->free:Ljava/util/ArrayDeque;

    invoke-virtual {v0}, Ljava/util/ArrayDeque;->isEmpty()Z

    move-result v0

    if-nez v0, :cond_1

    iget-object v0, p0, LX96Lut492;->free:Ljava/util/ArrayDeque;

    invoke-virtual {v0}, Ljava/util/ArrayDeque;->poll()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, LX96Lut492$Out;

    iget v1, v0, LX96Lut492$Out;->w:I

    if-ne v1, p1, :cond_0

    iget v1, v0, LX96Lut492$Out;->h:I
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_0

    if-ne v1, p2, :cond_0

    monitor-exit p0

    return-object v0

    :cond_0
    :try_start_1
    iget v1, p0, LX96Lut492;->made:I

    add-int/lit8 v1, v1, -0x1

    iput v1, p0, LX96Lut492;->made:I

    invoke-direct {p0, v0}, LX96Lut492;->away(LX96Lut492$Out;)V

    goto :goto_0

    :cond_1
    iget v0, p0, LX96Lut492;->made:I
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    const/16 v1, 0x8

    if-lt v0, v1, :cond_2

    monitor-exit p0

    const/4 p0, 0x0

    return-object p0

    :cond_2
    :try_start_2
    new-instance v0, LX96Lut492$Out;

    invoke-direct {v0, p0, p1, p2}, LX96Lut492$Out;-><init>(LX96Lut492;II)V

    iget p1, p0, LX96Lut492;->made:I

    add-int/lit8 p1, p1, 0x1

    iput p1, p0, LX96Lut492;->made:I
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    monitor-exit p0

    return-object v0

    :catchall_0
    move-exception p1

    :try_start_3
    monitor-exit p0
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_0

    throw p1
.end method

.method static unfold([ILjava/nio/ByteBuffer;)V
    .locals 9

    const/4 v0, 0x0

    move v1, v0

    :goto_0
    const/16 v2, 0x40

    if-ge v1, v2, :cond_2

    move v3, v0

    :goto_1
    if-ge v3, v2, :cond_1

    shr-int/lit8 v4, v1, 0x3

    mul-int/2addr v4, v2

    add-int/2addr v4, v3

    mul-int/lit16 v4, v4, 0x200

    and-int/lit8 v5, v1, 0x7

    mul-int/2addr v5, v2

    add-int/2addr v4, v5

    move v5, v0

    :goto_2
    if-ge v5, v2, :cond_0

    add-int v6, v4, v5

    aget v6, p0, v6

    shr-int/lit8 v7, v6, 0x10

    int-to-byte v7, v7

    invoke-virtual {p1, v7}, Ljava/nio/ByteBuffer;->put(B)Ljava/nio/ByteBuffer;

    move-result-object v7

    shr-int/lit8 v8, v6, 0x8

    int-to-byte v8, v8

    invoke-virtual {v7, v8}, Ljava/nio/ByteBuffer;->put(B)Ljava/nio/ByteBuffer;

    move-result-object v7

    int-to-byte v6, v6

    invoke-virtual {v7, v6}, Ljava/nio/ByteBuffer;->put(B)Ljava/nio/ByteBuffer;

    move-result-object v6

    const/4 v7, -0x1

    invoke-virtual {v6, v7}, Ljava/nio/ByteBuffer;->put(B)Ljava/nio/ByteBuffer;

    add-int/lit8 v5, v5, 0x1

    goto :goto_2

    :cond_0
    add-int/lit8 v3, v3, 0x1

    goto :goto_1

    :cond_1
    add-int/lit8 v1, v1, 0x1

    goto :goto_0

    :cond_2
    invoke-virtual {p1}, Ljava/nio/ByteBuffer;->flip()Ljava/nio/ByteBuffer;

    return-void
.end method

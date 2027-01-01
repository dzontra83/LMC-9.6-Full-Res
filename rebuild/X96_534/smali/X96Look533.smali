.class public final LX96Look533;
.super Ljava/lang/Thread;
.field static final OFF:Ljava/lang/String; = "x96_look533_off.txt"
.field static final FILE:Ljava/lang/String; = "x96look533"
.field static final N:I = 0x7
.field static final MOST:I = 0x14
.field static final LOT:I = 0x40
.field static final NAME:[Ljava/lang/String;
.field private static volatile now:[I
.field private static volatile gone:Z
.field private static there:I
.field private static none:Ljava/nio/ByteBuffer;
.field private static final shots:Ljava/util/ArrayDeque;
.field static final FS:Ljava/lang/String; = "#version 300 es\n#extension GL_OES_EGL_image_external_essl3 : require\nprecision highp float;precision highp sampler3D;uniform samplerExternalOES cam;uniform sampler3D lut;uniform float amount;uniform vec4 e0;uniform vec4 e1;in vec2 p;out vec4 o;float F(float u){u=clamp(u,1./1024.,1.);float v=u;if(e1.z!=0.){float G=exp2(2.*e1.z),x=pow(v,2.2);v=min(pow(G*x/(1.+(G-1.)*x),1./2.2),1.);}float w=1.-v,q;w*=w;float s=v*(1.+(e0.y>0.?1.2:.6)*e0.y*w*w);if(e0.z>0.){float g=exp2(.8*e0.z);q=s<.42?.42*pow(s/.42,g):1.-.58*pow(max(1.-s,0.)/.58,g);}else q=s+e0.z*1.52*s*(1.-s)*(s-.42);return q/u;}vec3 E(vec3 c){const vec3 Y=vec3(.299,.587,.114);if(e1.w!=0.){float u=(e1.w>0.?.1:.12)*e1.w,v=(e1.w>0.?-.2:-.22)*e1.w,w=min(4.-4.*dot(c,Y),1.);c.r*=1.+u*(u>0.?min(w,4.-4.*c.r):w);c.b*=1.+v*(v>0.?min(w,4.-4.*c.b):w);}if(e0.x!=0.){float w=(1.-min(c.r,min(c.g,c.b)))*10.*e0.x;w=e0.x>0.?min(w,e0.x):max(w,e0.x);c=min(c*(1.+vec3(.05,-.08,.05)*w),1.);}if(e0.y!=0.||e0.z!=0.||e1.z!=0.)c*=min(F(dot(c,Y)),F(max(c.r,max(c.g,c.b))));if(e0.w!=0.||e1.x!=0.){float y=dot(c,Y),m=max(c.r,max(c.g,c.b)),q=min(c.r,min(c.g,c.b)),k=1.-(m-q)/max(m,.001),a=e0.w*(e0.w>0.?.8:1.)+e1.x*(e1.x>0.?.9:.72)*k*k;if(a>0.)a=min(a*min(y/.06,1.),max(1./max(max((m-y)/max(1.-y,.0001),(y-q)/max(y,.0001)),.0001)-1.,0.));else a=max(a,-1.);c+=(c-y)*a;}return clamp(c,0.,1.);}void main(){vec3 c=clamp(texture(cam,p).rgb,0.,1.);if(e1.y>0.)c=E(c);o=vec4(mix(c,texture(lut,c*(63./64.)+.5/64.).rgb,amount),1.);}"
.field private final p:J
.field private final w:I
.field private final y0:I
.field private final y1:I
.field private final ys:I
.field private final v:[I
.field  done:I
.method static get()[I
    .locals 9
    sget-object v7, LX96Look533;->now:[I
    move-object/from16 v6, v7
    move-object/from16 v7, v6
    if-eqz v7, :l_c
    move-object/from16 v7, v6
    goto/32 :l_f
    :l_c
    invoke-static {}, LX96Look533;->load()[I
    move-result-object v7
    :l_f
    return-object v7
.end method
.method static gone()Z
    .locals 8
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v6
    sget-boolean v6, LX96Look533;->gone:Z
    return v6
.end method
.method static on()Z
    .locals 11
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v8
    move-object/from16 v6, v8
    const/16 v8, 0x0
    move/from16 v7, v8
    :l_6
    move/from16 v8, v7
    const/16 v9, 0x7
    move/from16 v0, v8
    move/from16 v1, v9
    if-ge v0, v1, :l_1a
    move-object/from16 v8, v6
    move/from16 v9, v7
    aget v8, v8, v9
    if-eqz v8, :l_14
    const/16 v8, 0x1
    return v8
    :l_14
    add-int/lit8 v7, v7, 0x1
    goto/32 :l_6
    :l_1a
    const/16 v8, 0x0
    return v8
.end method
.method private static load()[I
    .locals 17
    sget-object v11, LX96Look533;->shots:Ljava/util/ArrayDeque;
    move-object/from16 v12, v11
    move-object/from16 v6, v12
    monitor-enter v11
    :l_6
    sget-object v11, LX96Look533;->now:[I
    if-eqz v11, :l_12
    sget-object v11, LX96Look533;->now:[I
    move-object/from16 v12, v6
    monitor-exit v12
    :l_11
    return-object v11
    :l_12
    const/16 v11, 0x7
    move/from16 v0, v11
    new-array v2, v0, [I
    move-object/from16 v11, v2
    move-object/from16 v7, v11
    :l_17
    const-string v11, "x96_look533_off.txt"
    invoke-static/range {v11 .. v11}, Lacquire;->flag154(Ljava/lang/String;)Z
    move-result v11
    sput-boolean v11, LX96Look533;->gone:Z
    sget-boolean v11, LX96Look533;->gone:Z
    if-nez v11, :l_4f
    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;
    move-result-object v11
    const-string v12, "x96look533"
    const/16 v13, 0x0
    invoke-virtual/range {v11 .. v13}, Landroid/app/Application;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v11
    move-object/from16 v8, v11
    const/16 v11, 0x0
    move/from16 v9, v11
    :l_31
    move/from16 v11, v9
    const/16 v12, 0x7
    move/from16 v0, v11
    move/from16 v1, v12
    if-ge v0, v1, :l_4f
    move-object/from16 v11, v7
    move/from16 v12, v9
    move-object/from16 v13, v8
    sget-object v14, LX96Look533;->NAME:[Ljava/lang/String;
    move/from16 v15, v9
    aget-object v14, v14, v15
    const/16 v15, 0x0
    invoke-interface/range {v13 .. v15}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I
    move-result v13
    invoke-static/range {v13 .. v13}, LX96Look533;->fit(I)I
    move-result v13
    aput v13, v11, v12
    add-int/lit8 v9, v9, 0x1
    goto/32 :l_31
    :l_4f
    goto/32 :l_69
    :l_52
    move-exception v11
    move-object/from16 v8, v11
    new-instance v11, Ljava/lang/StringBuilder;
    move-object/from16 v12, v11
    invoke-direct/range {v12 .. v12}, Ljava/lang/StringBuilder;-><init>()V
    const-string v12, "settings: "
    invoke-virtual/range {v11 .. v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v11
    move-object/from16 v12, v8
    invoke-virtual/range {v11 .. v12}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v11
    invoke-virtual/range {v11 .. v11}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v11
    invoke-static/range {v11 .. v11}, LX96Look533;->say(Ljava/lang/String;)V
    :l_69
    move-object/from16 v11, v7
    sput-object v11, LX96Look533;->now:[I
    sget-boolean v11, LX96Look533;->gone:Z
    if-eqz v11, :l_78
    const-string v11, "switched off: x96_look533_off.txt"
    invoke-static/range {v11 .. v11}, LX96Look533;->say(Ljava/lang/String;)V
    :l_78
    move-object/from16 v11, v7
    move-object/from16 v12, v6
    monitor-exit v12
    :l_7b
    return-object v11
    :l_7c
    move-exception v11
    move-object/from16 v10, v11
    move-object/from16 v11, v6
    monitor-exit v11
    :l_80
    move-object/from16 v11, v10
    throw v11
    .catchall {:l_6 .. :l_11} :l_7c
    .catchall {:l_12 .. :l_17} :l_7c
    .catch Ljava/lang/Throwable; {:l_17 .. :l_4f} :l_52
    .catchall {:l_17 .. :l_4f} :l_7c
    .catchall {:l_4f .. :l_7b} :l_7c
    .catchall {:l_7c .. :l_80} :l_7c
.end method
.method static fit(I)I
    .locals 10
    move/from16 v6, p0
    move/from16 v7, v6
    const/16 v8, -0x14
    move/from16 v0, v7
    move/from16 v1, v8
    if-ge v0, v1, :l_b
    const/16 v7, -0x14
    goto/32 :l_17
    :l_b
    move/from16 v7, v6
    const/16 v8, 0x14
    move/from16 v0, v7
    move/from16 v1, v8
    if-le v0, v1, :l_16
    const/16 v7, 0x14
    goto/32 :l_17
    :l_16
    move/from16 v7, v6
    :l_17
    return v7
.end method
.method static set(II)Z
    .locals 13
    move/from16 v6, p0
    move/from16 v7, p1
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v9
    invoke-virtual/range {v9 .. v9}, [I->clone()Ljava/lang/Object;
    move-result-object v9
    check-cast v9, [I
    move-object/from16 v8, v9
    move/from16 v9, v7
    invoke-static/range {v9 .. v9}, LX96Look533;->fit(I)I
    move-result v9
    move/from16 v7, v9
    sget-boolean v9, LX96Look533;->gone:Z
    if-nez v9, :l_1c
    move-object/from16 v9, v8
    move/from16 v10, v6
    aget v9, v9, v10
    move/from16 v10, v7
    move/from16 v0, v9
    move/from16 v1, v10
    if-ne v0, v1, :l_1e
    :l_1c
    const/16 v9, 0x0
    return v9
    :l_1e
    move-object/from16 v9, v8
    move/from16 v10, v6
    move/from16 v11, v7
    aput v11, v9, v10
    move-object/from16 v9, v8
    sput-object v9, LX96Look533;->now:[I
    const/16 v9, 0x1
    return v9
.end method
.method static keep()V
    .locals 14
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v9
    move-object/from16 v6, v9
    new-instance v9, Ljava/lang/StringBuilder;
    move-object/from16 v10, v9
    invoke-direct/range {v10 .. v10}, Ljava/lang/StringBuilder;-><init>()V
    const-string v10, "sliders: "
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    move-object/from16 v10, v6
    invoke-static/range {v10 .. v10}, LX96Look533;->text([I)Ljava/lang/String;
    move-result-object v10
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-virtual/range {v9 .. v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v9
    invoke-static/range {v9 .. v9}, LX96Look533;->say(Ljava/lang/String;)V
    :l_1d
    invoke-static {}, Landroid/app/ActivityThread;->currentApplication()Landroid/app/Application;
    move-result-object v9
    const-string v10, "x96look533"
    const/16 v11, 0x0
    invoke-virtual/range {v9 .. v11}, Landroid/app/Application;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v9
    invoke-interface/range {v9 .. v9}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v9
    move-object/from16 v7, v9
    const/16 v9, 0x0
    move/from16 v8, v9
    :l_2e
    move/from16 v9, v8
    const/16 v10, 0x7
    move/from16 v0, v9
    move/from16 v1, v10
    if-ge v0, v1, :l_49
    move-object/from16 v9, v7
    sget-object v10, LX96Look533;->NAME:[Ljava/lang/String;
    move/from16 v11, v8
    aget-object v10, v10, v11
    move-object/from16 v11, v6
    move/from16 v12, v8
    aget v11, v11, v12
    invoke-interface/range {v9 .. v11}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;
    move-result-object v9
    add-int/lit8 v8, v8, 0x1
    goto/32 :l_2e
    :l_49
    move-object/from16 v9, v7
    invoke-interface/range {v9 .. v9}, Landroid/content/SharedPreferences$Editor;->apply()V
    :l_4f
    goto/32 :l_69
    :l_52
    move-exception v9
    move-object/from16 v7, v9
    new-instance v9, Ljava/lang/StringBuilder;
    move-object/from16 v10, v9
    invoke-direct/range {v10 .. v10}, Ljava/lang/StringBuilder;-><init>()V
    const-string v10, "settings: "
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    move-object/from16 v10, v7
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-virtual/range {v9 .. v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v9
    invoke-static/range {v9 .. v9}, LX96Look533;->say(Ljava/lang/String;)V
    :l_69
    return-void
    .catch Ljava/lang/Throwable; {:l_1d .. :l_4f} :l_52
.end method
.method static num(I)Ljava/lang/String;
    .locals 12
    move/from16 v6, p0
    move/from16 v8, v6
    if-gez v8, :l_9
    move/from16 v8, v6
    move/from16 v0, v8
    neg-int v2, v0
    move/from16 v8, v2
    goto/32 :l_a
    :l_9
    move/from16 v8, v6
    :l_a
    move/from16 v7, v8
    move/from16 v8, v6
    if-nez v8, :l_14
    const-string v8, "0"
    goto/32 :l_42
    :l_14
    new-instance v8, Ljava/lang/StringBuilder;
    move-object/from16 v9, v8
    invoke-direct/range {v9 .. v9}, Ljava/lang/StringBuilder;-><init>()V
    move/from16 v9, v6
    if-gez v9, :l_24
    const-string v9, "-"
    goto/32 :l_26
    :l_24
    const-string v9, "+"
    :l_26
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v8
    move/from16 v9, v7
    const/16 v10, 0x2
    div-int v9, v9, v10
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v8
    move/from16 v9, v7
    const/16 v10, 0x1
    and-int v9, v9, v10
    if-eqz v9, :l_3a
    const-string v9, ".5"
    goto/32 :l_3c
    :l_3a
    const-string v9, ".0"
    :l_3c
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v8
    invoke-virtual/range {v8 .. v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v8
    :l_42
    return-object v8
.end method
.method static text([I)Ljava/lang/String;
    .locals 13
    move-object/from16 v6, p0
    const-string v9, ""
    move-object/from16 v7, v9
    const/16 v9, 0x0
    move/from16 v8, v9
    :l_5
    move/from16 v9, v8
    const/16 v10, 0x7
    move/from16 v0, v9
    move/from16 v1, v10
    if-ge v0, v1, :l_4d
    move-object/from16 v9, v6
    move/from16 v10, v8
    aget v9, v9, v10
    if-eqz v9, :l_47
    new-instance v9, Ljava/lang/StringBuilder;
    move-object/from16 v10, v9
    invoke-direct/range {v10 .. v10}, Ljava/lang/StringBuilder;-><init>()V
    move-object/from16 v10, v7
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    move-object/from16 v10, v7
    invoke-virtual/range {v10 .. v10}, Ljava/lang/String;->length()I
    move-result v10
    if-lez v10, :l_28
    const-string v10, ", "
    goto/32 :l_2a
    :l_28
    const-string v10, ""
    :l_2a
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    sget-object v10, LX96Look533;->NAME:[Ljava/lang/String;
    move/from16 v11, v8
    aget-object v10, v10, v11
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    const-string v10, " "
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    move-object/from16 v10, v6
    move/from16 v11, v8
    aget v10, v10, v11
    invoke-static/range {v10 .. v10}, LX96Look533;->num(I)Ljava/lang/String;
    move-result-object v10
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-virtual/range {v9 .. v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v9
    move-object/from16 v7, v9
    :l_47
    add-int/lit8 v8, v8, 0x1
    goto/32 :l_5
    :l_4d
    move-object/from16 v9, v7
    invoke-virtual/range {v9 .. v9}, Ljava/lang/String;->length()I
    move-result v9
    if-lez v9, :l_58
    move-object/from16 v9, v7
    goto/32 :l_5a
    :l_58
    const-string v9, "all 0"
    :l_5a
    return-object v9
.end method
.method static say(Ljava/lang/String;)V
    .locals 11
    move-object/from16 v6, p0
    :l_0
    new-instance v8, Ljava/lang/StringBuilder;
    move-object/from16 v9, v8
    invoke-direct/range {v9 .. v9}, Ljava/lang/StringBuilder;-><init>()V
    const-string v9, "X96_533 "
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v8
    move-object/from16 v9, v6
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v8
    invoke-virtual/range {v8 .. v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v8
    invoke-static/range {v8 .. v8}, Lacquire;->lg(Ljava/lang/String;)V
    :l_16
    goto/32 :l_1a
    :l_19
    move-exception v8
    move-object/from16 v7, v8
    :l_1a
    return-void
    .catch Ljava/lang/Throwable; {:l_0 .. :l_16} :l_19
.end method
.method static plain()Ljava/nio/ByteBuffer;
    .locals 8
    sget-object v6, LX96Look533;->none:Ljava/nio/ByteBuffer;
    if-nez v6, :l_e
    const v6, 0x100000
    invoke-static/range {v6 .. v6}, Ljava/nio/ByteBuffer;->allocateDirect(I)Ljava/nio/ByteBuffer;
    move-result-object v6
    sput-object v6, LX96Look533;->none:Ljava/nio/ByteBuffer;
    :l_e
    sget-object v6, LX96Look533;->none:Ljava/nio/ByteBuffer;
    return-object v6
.end method
.method static much(Ljava/nio/ByteBuffer;F)F
    .locals 11
    move-object/from16 v6, p0
    move/from16 v7, p1
    move-object/from16 v8, v6
    sget-object v9, LX96Look533;->none:Ljava/nio/ByteBuffer;
    move-object/from16 v0, v8
    move-object/from16 v1, v9
    if-ne v0, v1, :l_b
    const/16 v8, 0x0
    goto/32 :l_c
    :l_b
    move/from16 v8, v7
    :l_c
    return v8
.end method
.method static draw(I)V
    .locals 16
    move/from16 v6, p0
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v9
    move-object/from16 v7, v9
    invoke-static {}, LX96Look533;->on()Z
    move-result v9
    move/from16 v8, v9
    move/from16 v9, v6
    const-string v10, "e0"
    invoke-static/range {v9 .. v10}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I
    move-result v9
    move-object/from16 v10, v7
    const/16 v11, 0x4
    aget v10, v10, v11
    move/from16 v0, v10
    int-to-float v2, v0
    move/from16 v10, v2
    const v11, 0x3d4ccccd
    mul-float v10, v10, v11
    move-object/from16 v11, v7
    const/16 v12, 0x1
    aget v11, v11, v12
    move/from16 v0, v11
    int-to-float v2, v0
    move/from16 v11, v2
    const v12, 0x3d4ccccd
    mul-float v11, v11, v12
    move-object/from16 v12, v7
    const/16 v13, 0x0
    aget v12, v12, v13
    move/from16 v0, v12
    int-to-float v2, v0
    move/from16 v12, v2
    const v13, 0x3d4ccccd
    mul-float v12, v12, v13
    move-object/from16 v13, v7
    const/16 v14, 0x2
    aget v13, v13, v14
    move/from16 v0, v13
    int-to-float v2, v0
    move/from16 v13, v2
    const v14, 0x3d4ccccd
    mul-float v13, v13, v14
    invoke-static/range {v9 .. v13}, Landroid/opengl/GLES30;->glUniform4f(IFFFF)V
    move/from16 v9, v6
    const-string v10, "e1"
    invoke-static/range {v9 .. v10}, Landroid/opengl/GLES30;->glGetUniformLocation(ILjava/lang/String;)I
    move-result v9
    move-object/from16 v10, v7
    const/16 v11, 0x3
    aget v10, v10, v11
    move/from16 v0, v10
    int-to-float v2, v0
    move/from16 v10, v2
    const v11, 0x3d4ccccd
    mul-float v10, v10, v11
    move/from16 v11, v8
    if-eqz v11, :l_42
    const v11, 0x3f800000
    goto/32 :l_43
    :l_42
    const/16 v11, 0x0
    :l_43
    move-object/from16 v12, v7
    const/16 v13, 0x5
    aget v12, v12, v13
    move/from16 v0, v12
    int-to-float v2, v0
    move/from16 v12, v2
    const v13, 0x3d4ccccd
    mul-float v12, v12, v13
    move-object/from16 v13, v7
    const/16 v14, 0x6
    aget v13, v13, v14
    move/from16 v0, v13
    int-to-float v2, v0
    move/from16 v13, v2
    const v14, 0x3d4ccccd
    mul-float v13, v13, v14
    invoke-static/range {v9 .. v13}, Landroid/opengl/GLES30;->glUniform4f(IFFFF)V
    return-void
.end method
.method static still(Landroid/graphics/Bitmap;)V
    .locals 25
    move-object/from16 v6, p0
    :l_0
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v16
    move-object/from16 v7, v16
    invoke-static {}, LX96Look533;->on()Z
    move-result v16
    if-eqz v16, :l_10
    invoke-static {}, LX96Lut492;->photo()Z
    move-result v16
    if-nez v16, :l_11
    :l_10
    return-void
    :l_11
    move-object/from16 v16, v6
    invoke-virtual/range {v16 .. v16}, Landroid/graphics/Bitmap;->getWidth()I
    move-result v16
    move/from16 v8, v16
    move-object/from16 v16, v6
    invoke-virtual/range {v16 .. v16}, Landroid/graphics/Bitmap;->getHeight()I
    move-result v16
    move/from16 v9, v16
    move/from16 v16, v8
    move/from16 v17, v9
    mul-int v16, v16, v17
    move/from16 v0, v16
    new-array v2, v0, [I
    move-object/from16 v16, v2
    move-object/from16 v10, v16
    const v16, 0x40000
    move/from16 v0, v16
    new-array v2, v0, [I
    move-object/from16 v16, v2
    move-object/from16 v11, v16
    move-object/from16 v16, v6
    move-object/from16 v17, v10
    const/16 v18, 0x0
    move/from16 v19, v8
    const/16 v20, 0x0
    const/16 v21, 0x0
    move/from16 v22, v8
    move/from16 v23, v9
    invoke-virtual/range {v16 .. v23}, Landroid/graphics/Bitmap;->getPixels([IIIIIII)V
    move-object/from16 v16, v7
    invoke-static/range {v16 .. v16}, LX96Look533;->tone([I)[F
    move-result-object v16
    move-object/from16 v12, v16
    const/16 v16, 0x3
    move/from16 v0, v16
    new-array v2, v0, [F
    move-object/from16 v16, v2
    move-object/from16 v13, v16
    const/16 v16, 0x0
    move/from16 v14, v16
    :l_42
    move/from16 v16, v14
    move-object/from16 v17, v11
    move-object/from16 v0, v17
    array-length v2, v0
    move/from16 v17, v2
    move/from16 v0, v16
    move/from16 v1, v17
    if-ge v0, v1, :l_b0
    move-object/from16 v16, v13
    const/16 v17, 0x0
    move/from16 v18, v14
    const/16 v19, 0x3f
    and-int v18, v18, v19
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    const v19, 0x427c0000
    div-float v18, v18, v19
    aput v18, v16, v17
    move-object/from16 v16, v13
    const/16 v17, 0x1
    move/from16 v18, v14
    const/16 v19, 0x6
    shr-int v18, v18, v19
    const/16 v19, 0x3f
    and-int v18, v18, v19
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    const v19, 0x427c0000
    div-float v18, v18, v19
    aput v18, v16, v17
    move-object/from16 v16, v13
    const/16 v17, 0x2
    move/from16 v18, v14
    const/16 v19, 0xc
    shr-int v18, v18, v19
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    const v19, 0x427c0000
    div-float v18, v18, v19
    aput v18, v16, v17
    move-object/from16 v16, v13
    move-object/from16 v17, v7
    move-object/from16 v18, v12
    invoke-static/range {v16 .. v18}, LX96Look533;->edit([F[I[F)V
    move-object/from16 v16, v11
    move/from16 v17, v14
    move-object/from16 v18, v13
    const/16 v19, 0x0
    aget v18, v18, v19
    const v19, 0x437f0000
    mul-float v18, v18, v19
    const v19, 0x3f000000
    add-float v18, v18, v19
    move/from16 v0, v18
    float-to-int v2, v0
    move/from16 v18, v2
    const/16 v19, 0x10
    shl-int v18, v18, v19
    move-object/from16 v19, v13
    const/16 v20, 0x1
    aget v19, v19, v20
    const v20, 0x437f0000
    mul-float v19, v19, v20
    const v20, 0x3f000000
    add-float v19, v19, v20
    move/from16 v0, v19
    float-to-int v2, v0
    move/from16 v19, v2
    const/16 v20, 0x8
    shl-int v19, v19, v20
    or-int v18, v18, v19
    move-object/from16 v19, v13
    const/16 v20, 0x2
    aget v19, v19, v20
    const v20, 0x437f0000
    mul-float v19, v19, v20
    const v20, 0x3f000000
    add-float v19, v19, v20
    move/from16 v0, v19
    float-to-int v2, v0
    move/from16 v19, v2
    or-int v18, v18, v19
    aput v18, v16, v17
    add-int/lit8 v14, v14, 0x1
    goto/32 :l_42
    :l_b0
    const/16 v16, 0x0
    move/from16 v14, v16
    :l_b3
    move/from16 v16, v14
    move-object/from16 v17, v10
    move-object/from16 v0, v17
    array-length v2, v0
    move/from16 v17, v2
    move/from16 v0, v16
    move/from16 v1, v17
    if-ge v0, v1, :l_114
    move-object/from16 v16, v10
    move/from16 v17, v14
    aget v16, v16, v17
    move/from16 v15, v16
    move-object/from16 v16, v10
    move/from16 v17, v14
    move/from16 v18, v15
    const v19, -0x1000000
    and-int v18, v18, v19
    move-object/from16 v19, v11
    move/from16 v20, v15
    const/16 v21, 0xff
    and-int v20, v20, v21
    const/16 v21, 0x3f
    mul-int v20, v20, v21
    const/16 v21, 0x7f
    add-int v20, v20, v21
    const/16 v21, 0xff
    div-int v20, v20, v21
    const/16 v21, 0xc
    shl-int v20, v20, v21
    move/from16 v21, v15
    const/16 v22, 0x8
    shr-int v21, v21, v22
    const/16 v22, 0xff
    and-int v21, v21, v22
    const/16 v22, 0x3f
    mul-int v21, v21, v22
    const/16 v22, 0x7f
    add-int v21, v21, v22
    const/16 v22, 0xff
    div-int v21, v21, v22
    const/16 v22, 0x6
    shl-int v21, v21, v22
    or-int v20, v20, v21
    move/from16 v21, v15
    const/16 v22, 0x10
    shr-int v21, v21, v22
    const/16 v22, 0xff
    and-int v21, v21, v22
    const/16 v22, 0x3f
    mul-int v21, v21, v22
    const/16 v22, 0x7f
    add-int v21, v21, v22
    const/16 v22, 0xff
    div-int v21, v21, v22
    or-int v20, v20, v21
    aget v19, v19, v20
    or-int v18, v18, v19
    aput v18, v16, v17
    add-int/lit8 v14, v14, 0x1
    goto/32 :l_b3
    :l_114
    move-object/from16 v16, v6
    move-object/from16 v17, v10
    const/16 v18, 0x0
    move/from16 v19, v8
    const/16 v20, 0x0
    const/16 v21, 0x0
    move/from16 v22, v8
    move/from16 v23, v9
    invoke-virtual/range {v16 .. v23}, Landroid/graphics/Bitmap;->setPixels([IIIIIII)V
    :l_120
    goto/32 :l_13a
    :l_123
    move-exception v16
    move-object/from16 v7, v16
    new-instance v16, Ljava/lang/StringBuilder;
    move-object/from16 v17, v16
    invoke-direct/range {v17 .. v17}, Ljava/lang/StringBuilder;-><init>()V
    const-string v17, "still: "
    invoke-virtual/range {v16 .. v17}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v16
    move-object/from16 v17, v7
    invoke-virtual/range {v16 .. v17}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v16
    invoke-virtual/range {v16 .. v16}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v16
    invoke-static/range {v16 .. v16}, LX96Look533;->say(Ljava/lang/String;)V
    :l_13a
    return-void
    .catch Ljava/lang/Throwable; {:l_0 .. :l_10} :l_123
    .catch Ljava/lang/Throwable; {:l_11 .. :l_120} :l_123
.end method
.method static tone([I)[F
    .locals 36
    move-object/from16 v6, p0
    const/16 v27, 0x402
    move/from16 v0, v27
    new-array v2, v0, [F
    move-object/from16 v27, v2
    move-object/from16 v7, v27
    move-object/from16 v27, v6
    const/16 v28, 0x1
    aget v27, v27, v28
    move/from16 v0, v27
    int-to-double v2, v0
    move-wide/from16 v27, v2
    const-wide v29, 0x3fa999999999999aL
    mul-double v27, v27, v29
    move-wide/from16 v8, v27
    move-object/from16 v27, v6
    const/16 v28, 0x0
    aget v27, v27, v28
    move/from16 v0, v27
    int-to-double v2, v0
    move-wide/from16 v27, v2
    const-wide v29, 0x3fa999999999999aL
    mul-double v27, v27, v29
    move-wide/from16 v10, v27
    const-wide v27, 0x4000000000000000L
    const-wide v29, 0x3fe999999999999aL
    move-wide/from16 v31, v10
    mul-double v29, v29, v31
    invoke-static/range {v27 .. v30}, Ljava/lang/Math;->pow(DD)D
    move-result-wide v27
    move-wide/from16 v12, v27
    const-wide v27, 0x4000000000000000L
    move-object/from16 v29, v6
    const/16 v30, 0x5
    aget v29, v29, v30
    move/from16 v0, v29
    int-to-double v2, v0
    move-wide/from16 v29, v2
    const-wide v31, 0x3fb999999999999aL
    mul-double v29, v29, v31
    invoke-static/range {v27 .. v30}, Ljava/lang/Math;->pow(DD)D
    move-result-wide v27
    move-wide/from16 v14, v27
    const/16 v27, 0x1
    move/from16 v16, v27
    :l_3a
    move/from16 v27, v16
    const/16 v28, 0x400
    move/from16 v0, v27
    move/from16 v1, v28
    if-gt v0, v1, :l_106
    move/from16 v27, v16
    move/from16 v0, v27
    int-to-double v2, v0
    move-wide/from16 v27, v2
    const-wide v29, 0x4090000000000000L
    div-double v27, v27, v29
    move-wide/from16 v17, v27
    move-wide/from16 v27, v17
    const-wide v29, 0x400199999999999aL
    invoke-static/range {v27 .. v30}, Ljava/lang/Math;->pow(DD)D
    move-result-wide v27
    move-wide/from16 v19, v27
    move-object/from16 v27, v6
    const/16 v28, 0x5
    aget v27, v27, v28
    if-nez v27, :l_60
    move-wide/from16 v27, v17
    goto/32 :l_75
    :l_60
    move-wide/from16 v27, v14
    move-wide/from16 v29, v19
    mul-double v27, v27, v29
    const-wide v29, 0x3ff0000000000000L
    move-wide/from16 v31, v14
    const-wide v33, 0x3ff0000000000000L
    sub-double v31, v31, v33
    move-wide/from16 v33, v19
    mul-double v31, v31, v33
    add-double v29, v29, v31
    div-double v27, v27, v29
    const-wide v29, 0x3fdd1745d1745d17L
    invoke-static/range {v27 .. v30}, Ljava/lang/Math;->pow(DD)D
    move-result-wide v27
    :l_75
    move-wide/from16 v21, v27
    const-wide v27, 0x3ff0000000000000L
    move-wide/from16 v29, v21
    sub-double v27, v27, v29
    const-wide v29, 0x3ff0000000000000L
    move-wide/from16 v31, v21
    sub-double v29, v29, v31
    mul-double v27, v27, v29
    move-wide/from16 v23, v27
    move-wide/from16 v27, v21
    const-wide v29, 0x3ff0000000000000L
    move-wide/from16 v31, v8
    const-wide/16 v33, 0x0
    cmpl-double v31, v31, v33
    if-lez v31, :l_91
    const-wide v31, 0x3ff3333333333333L
    goto/32 :l_94
    :l_91
    const-wide v31, 0x3fe3333333333333L
    :l_94
    move-wide/from16 v33, v8
    mul-double v31, v31, v33
    move-wide/from16 v33, v23
    mul-double v31, v31, v33
    move-wide/from16 v33, v23
    mul-double v31, v31, v33
    add-double v29, v29, v31
    mul-double v27, v27, v29
    move-wide/from16 v25, v27
    move-wide/from16 v27, v10
    const-wide/16 v29, 0x0
    cmpl-double v27, v27, v29
    if-lez v27, :l_dc
    move-wide/from16 v27, v25
    const-wide v29, 0x3fdae147ae147ae1L
    cmpg-double v27, v27, v29
    if-gez v27, :l_c2
    const-wide v27, 0x3fdae147ae147ae1L
    move-wide/from16 v29, v25
    const-wide v31, 0x3fdae147ae147ae1L
    div-double v29, v29, v31
    move-wide/from16 v31, v12
    invoke-static/range {v29 .. v32}, Ljava/lang/Math;->pow(DD)D
    move-result-wide v29
    mul-double v27, v27, v29
    goto/32 :l_f4
    :l_c2
    const-wide v27, 0x3ff0000000000000L
    const-wide v29, 0x3fe28f5c28f5c28fL
    const-wide v31, 0x3ff0000000000000L
    move-wide/from16 v33, v25
    sub-double v31, v31, v33
    const-wide/16 v33, 0x0
    invoke-static/range {v31 .. v34}, Ljava/lang/Math;->max(DD)D
    move-result-wide v31
    const-wide v33, 0x3fe28f5c28f5c28fL
    div-double v31, v31, v33
    move-wide/from16 v33, v12
    invoke-static/range {v31 .. v34}, Ljava/lang/Math;->pow(DD)D
    move-result-wide v31
    mul-double v29, v29, v31
    sub-double v27, v27, v29
    goto/32 :l_f4
    :l_dc
    move-wide/from16 v27, v25
    move-wide/from16 v29, v10
    const-wide v31, 0x3ff851eb851eb852L
    mul-double v29, v29, v31
    move-wide/from16 v31, v25
    mul-double v29, v29, v31
    const-wide v31, 0x3ff0000000000000L
    move-wide/from16 v33, v25
    sub-double v31, v31, v33
    mul-double v29, v29, v31
    move-wide/from16 v31, v25
    const-wide v33, 0x3fdae147ae147ae1L
    sub-double v31, v31, v33
    mul-double v29, v29, v31
    add-double v27, v27, v29
    :l_f4
    move-wide/from16 v25, v27
    move-object/from16 v27, v7
    move/from16 v28, v16
    move-wide/from16 v29, v25
    move-wide/from16 v31, v17
    div-double v29, v29, v31
    move-wide/from16 v0, v29
    double-to-float v2, v0
    move/from16 v29, v2
    aput v29, v27, v28
    add-int/lit8 v16, v16, 0x1
    goto/32 :l_3a
    :l_106
    move-object/from16 v27, v7
    const/16 v28, 0x0
    move-object/from16 v29, v7
    const/16 v30, 0x1
    aget v29, v29, v30
    aput v29, v27, v28
    move-object/from16 v27, v7
    const/16 v28, 0x401
    move-object/from16 v29, v7
    const/16 v30, 0x400
    aget v29, v29, v30
    aput v29, v27, v28
    move-object/from16 v27, v7
    return-object v27
.end method
.method private static at([FF)F
    .locals 14
    move-object/from16 v6, p0
    move/from16 v7, p1
    move/from16 v9, v7
    const v10, 0x44800000
    mul-float v9, v9, v10
    move/from16 v7, v9
    move/from16 v9, v7
    move/from16 v0, v9
    float-to-int v2, v0
    move/from16 v9, v2
    move/from16 v8, v9
    move-object/from16 v9, v6
    move/from16 v10, v8
    aget v9, v9, v10
    move-object/from16 v10, v6
    move/from16 v11, v8
    const/16 v12, 0x1
    add-int v11, v11, v12
    aget v10, v10, v11
    move-object/from16 v11, v6
    move/from16 v12, v8
    aget v11, v11, v12
    sub-float v10, v10, v11
    move/from16 v11, v7
    move/from16 v12, v8
    move/from16 v0, v12
    int-to-float v2, v0
    move/from16 v12, v2
    sub-float v11, v11, v12
    mul-float v10, v10, v11
    add-float v9, v9, v10
    return v9
.end method
.method static edit([F[I[F)V
    .locals 26
    move-object/from16 v6, p0
    move-object/from16 v7, p1
    move-object/from16 v8, p2
    move-object/from16 v18, v6
    const/16 v19, 0x0
    aget v18, v18, v19
    move/from16 v9, v18
    move-object/from16 v18, v6
    const/16 v19, 0x1
    aget v18, v18, v19
    move/from16 v10, v18
    move-object/from16 v18, v6
    const/16 v19, 0x2
    aget v18, v18, v19
    move/from16 v11, v18
    move-object/from16 v18, v7
    const/16 v19, 0x6
    aget v18, v18, v19
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    const v19, 0x3d4ccccd
    mul-float v18, v18, v19
    move/from16 v12, v18
    move/from16 v18, v12
    const/16 v19, 0x0
    cmpl-float v18, v18, v19
    if-eqz v18, :l_a4
    move/from16 v18, v12
    const/16 v19, 0x0
    cmpl-float v18, v18, v19
    if-lez v18, :l_2b
    const v18, 0x3dcccccd
    goto/32 :l_2d
    :l_2b
    const v18, 0x3df5c28f
    :l_2d
    move/from16 v19, v12
    mul-float v18, v18, v19
    move/from16 v13, v18
    move/from16 v18, v12
    const/16 v19, 0x0
    cmpl-float v18, v18, v19
    if-lez v18, :l_3e
    const v18, -0x41b33333
    goto/32 :l_40
    :l_3e
    const v18, -0x419eb852
    :l_40
    move/from16 v19, v12
    mul-float v18, v18, v19
    move/from16 v14, v18
    const v18, 0x40800000
    const v19, 0x40800000
    const v20, 0x3e991687
    move/from16 v21, v9
    mul-float v20, v20, v21
    const v21, 0x3f1645a2
    move/from16 v22, v10
    mul-float v21, v21, v22
    add-float v20, v20, v21
    const v21, 0x3de978d5
    move/from16 v22, v11
    mul-float v21, v21, v22
    add-float v20, v20, v21
    mul-float v19, v19, v20
    sub-float v18, v18, v19
    const v19, 0x3f800000
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    move/from16 v15, v18
    move/from16 v18, v9
    const v19, 0x3f800000
    move/from16 v20, v13
    move/from16 v21, v13
    const/16 v22, 0x0
    cmpl-float v21, v21, v22
    if-lez v21, :l_7b
    move/from16 v21, v15
    const v22, 0x40800000
    const v23, 0x40800000
    move/from16 v24, v9
    mul-float v23, v23, v24
    sub-float v22, v22, v23
    invoke-static/range {v21 .. v22}, Ljava/lang/Math;->min(FF)F
    move-result v21
    goto/32 :l_7d
    :l_7b
    move/from16 v21, v15
    :l_7d
    mul-float v20, v20, v21
    add-float v19, v19, v20
    mul-float v18, v18, v19
    move/from16 v9, v18
    move/from16 v18, v11
    const v19, 0x3f800000
    move/from16 v20, v14
    move/from16 v21, v14
    const/16 v22, 0x0
    cmpl-float v21, v21, v22
    if-lez v21, :l_9d
    move/from16 v21, v15
    const v22, 0x40800000
    const v23, 0x40800000
    move/from16 v24, v11
    mul-float v23, v23, v24
    sub-float v22, v22, v23
    invoke-static/range {v21 .. v22}, Ljava/lang/Math;->min(FF)F
    move-result v21
    goto/32 :l_9f
    :l_9d
    move/from16 v21, v15
    :l_9f
    mul-float v20, v20, v21
    add-float v19, v19, v20
    mul-float v18, v18, v19
    move/from16 v11, v18
    :l_a4
    move-object/from16 v18, v7
    const/16 v19, 0x4
    aget v18, v18, v19
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    const v19, 0x3d4ccccd
    mul-float v18, v18, v19
    move/from16 v12, v18
    move/from16 v18, v12
    const/16 v19, 0x0
    cmpl-float v18, v18, v19
    if-eqz v18, :l_112
    const v18, 0x3f800000
    move/from16 v19, v9
    move/from16 v20, v10
    move/from16 v21, v11
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->min(FF)F
    move-result v20
    invoke-static/range {v19 .. v20}, Ljava/lang/Math;->min(FF)F
    move-result v19
    sub-float v18, v18, v19
    const v19, 0x41200000
    mul-float v18, v18, v19
    move/from16 v19, v12
    mul-float v18, v18, v19
    move/from16 v13, v18
    move/from16 v18, v12
    const/16 v19, 0x0
    cmpl-float v18, v18, v19
    if-lez v18, :l_da
    move/from16 v18, v13
    move/from16 v19, v12
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    goto/32 :l_e1
    :l_da
    move/from16 v18, v13
    move/from16 v19, v12
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->max(FF)F
    move-result v18
    :l_e1
    move/from16 v13, v18
    move/from16 v18, v9
    const v19, 0x3f800000
    const v20, 0x3d4ccccd
    move/from16 v21, v13
    mul-float v20, v20, v21
    add-float v19, v19, v20
    mul-float v18, v18, v19
    const v19, 0x3f800000
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    move/from16 v9, v18
    move/from16 v18, v10
    const v19, 0x3f800000
    const v20, 0x3da3d70a
    move/from16 v21, v13
    mul-float v20, v20, v21
    sub-float v19, v19, v20
    mul-float v18, v18, v19
    const v19, 0x3f800000
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    move/from16 v10, v18
    move/from16 v18, v11
    const v19, 0x3f800000
    const v20, 0x3d4ccccd
    move/from16 v21, v13
    mul-float v20, v20, v21
    add-float v19, v19, v20
    mul-float v18, v18, v19
    const v19, 0x3f800000
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    move/from16 v11, v18
    :l_112
    move-object/from16 v18, v7
    const/16 v19, 0x0
    aget v18, v18, v19
    if-nez v18, :l_124
    move-object/from16 v18, v7
    const/16 v19, 0x1
    aget v18, v18, v19
    if-nez v18, :l_124
    move-object/from16 v18, v7
    const/16 v19, 0x5
    aget v18, v18, v19
    if-eqz v18, :l_15f
    :l_124
    move-object/from16 v18, v8
    const v19, 0x3e991687
    move/from16 v20, v9
    mul-float v19, v19, v20
    const v20, 0x3f1645a2
    move/from16 v21, v10
    mul-float v20, v20, v21
    add-float v19, v19, v20
    const v20, 0x3de978d5
    move/from16 v21, v11
    mul-float v20, v20, v21
    add-float v19, v19, v20
    invoke-static/range {v18 .. v19}, LX96Look533;->at([FF)F
    move-result v18
    move-object/from16 v19, v8
    move/from16 v20, v9
    move/from16 v21, v10
    move/from16 v22, v11
    invoke-static/range {v21 .. v22}, Ljava/lang/Math;->max(FF)F
    move-result v21
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->max(FF)F
    move-result v20
    invoke-static/range {v19 .. v20}, LX96Look533;->at([FF)F
    move-result v19
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    move/from16 v13, v18
    move/from16 v18, v9
    move/from16 v19, v13
    mul-float v18, v18, v19
    move/from16 v9, v18
    move/from16 v18, v10
    move/from16 v19, v13
    mul-float v18, v18, v19
    move/from16 v10, v18
    move/from16 v18, v11
    move/from16 v19, v13
    mul-float v18, v18, v19
    move/from16 v11, v18
    :l_15f
    move-object/from16 v18, v7
    const/16 v19, 0x2
    aget v18, v18, v19
    if-nez v18, :l_16b
    move-object/from16 v18, v7
    const/16 v19, 0x3
    aget v18, v18, v19
    if-eqz v18, :l_252
    :l_16b
    const v18, 0x3e991687
    move/from16 v19, v9
    mul-float v18, v18, v19
    const v19, 0x3f1645a2
    move/from16 v20, v10
    mul-float v19, v19, v20
    add-float v18, v18, v19
    const v19, 0x3de978d5
    move/from16 v20, v11
    mul-float v19, v19, v20
    add-float v18, v18, v19
    move/from16 v13, v18
    move/from16 v18, v9
    move/from16 v19, v10
    move/from16 v20, v11
    invoke-static/range {v19 .. v20}, Ljava/lang/Math;->max(FF)F
    move-result v19
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->max(FF)F
    move-result v18
    move/from16 v14, v18
    move/from16 v18, v9
    move/from16 v19, v10
    move/from16 v20, v11
    invoke-static/range {v19 .. v20}, Ljava/lang/Math;->min(FF)F
    move-result v19
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    move/from16 v15, v18
    const v18, 0x3f800000
    move/from16 v19, v14
    move/from16 v20, v15
    sub-float v19, v19, v20
    move/from16 v20, v14
    const v21, 0x3a83126f
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->max(FF)F
    move-result v20
    div-float v19, v19, v20
    sub-float v18, v18, v19
    move/from16 v16, v18
    move-object/from16 v18, v7
    const/16 v19, 0x2
    aget v18, v18, v19
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    move-object/from16 v19, v7
    const/16 v20, 0x2
    aget v19, v19, v20
    if-lez v19, :l_1b9
    const v19, 0x3d23d70a
    goto/32 :l_1bb
    :l_1b9
    const v19, 0x3d4ccccd
    :l_1bb
    mul-float v18, v18, v19
    move-object/from16 v19, v7
    const/16 v20, 0x3
    aget v19, v19, v20
    move/from16 v0, v19
    int-to-float v2, v0
    move/from16 v19, v2
    move-object/from16 v20, v7
    const/16 v21, 0x3
    aget v20, v20, v21
    if-lez v20, :l_1cc
    const v20, 0x3d3851ec
    goto/32 :l_1cf
    :l_1cc
    const v20, 0x3d1374bc
    :l_1cf
    mul-float v19, v19, v20
    move/from16 v20, v16
    mul-float v19, v19, v20
    move/from16 v20, v16
    mul-float v19, v19, v20
    add-float v18, v18, v19
    move/from16 v17, v18
    move/from16 v18, v17
    const/16 v19, 0x0
    cmpl-float v18, v18, v19
    if-lez v18, :l_224
    move/from16 v18, v17
    move/from16 v19, v13
    const v20, 0x3d75c28f
    div-float v19, v19, v20
    const v20, 0x3f800000
    invoke-static/range {v19 .. v20}, Ljava/lang/Math;->min(FF)F
    move-result v19
    mul-float v18, v18, v19
    const v19, 0x3f800000
    move/from16 v20, v14
    move/from16 v21, v13
    sub-float v20, v20, v21
    const v21, 0x3f800000
    move/from16 v22, v13
    sub-float v21, v21, v22
    const v22, 0x38d1b717
    invoke-static/range {v21 .. v22}, Ljava/lang/Math;->max(FF)F
    move-result v21
    div-float v20, v20, v21
    move/from16 v21, v13
    move/from16 v22, v15
    sub-float v21, v21, v22
    move/from16 v22, v13
    const v23, 0x38d1b717
    invoke-static/range {v22 .. v23}, Ljava/lang/Math;->max(FF)F
    move-result v22
    div-float v21, v21, v22
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->max(FF)F
    move-result v20
    const v21, 0x38d1b717
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->max(FF)F
    move-result v20
    div-float v19, v19, v20
    const v20, 0x3f800000
    sub-float v19, v19, v20
    const/16 v20, 0x0
    invoke-static/range {v19 .. v20}, Ljava/lang/Math;->max(FF)F
    move-result v19
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    move/from16 v17, v18
    goto/32 :l_22e
    :l_224
    move/from16 v18, v17
    const v19, -0x40800000
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->max(FF)F
    move-result v18
    move/from16 v17, v18
    :l_22e
    move/from16 v18, v9
    move/from16 v19, v9
    move/from16 v20, v13
    sub-float v19, v19, v20
    move/from16 v20, v17
    mul-float v19, v19, v20
    add-float v18, v18, v19
    move/from16 v9, v18
    move/from16 v18, v10
    move/from16 v19, v10
    move/from16 v20, v13
    sub-float v19, v19, v20
    move/from16 v20, v17
    mul-float v19, v19, v20
    add-float v18, v18, v19
    move/from16 v10, v18
    move/from16 v18, v11
    move/from16 v19, v11
    move/from16 v20, v13
    sub-float v19, v19, v20
    move/from16 v20, v17
    mul-float v19, v19, v20
    add-float v18, v18, v19
    move/from16 v11, v18
    :l_252
    move-object/from16 v18, v6
    const/16 v19, 0x0
    move/from16 v20, v9
    const v21, 0x3f800000
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->min(FF)F
    move-result v20
    const/16 v21, 0x0
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->max(FF)F
    move-result v20
    aput v20, v18, v19
    move-object/from16 v18, v6
    const/16 v19, 0x1
    move/from16 v20, v10
    const v21, 0x3f800000
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->min(FF)F
    move-result v20
    const/16 v21, 0x0
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->max(FF)F
    move-result v20
    aput v20, v18, v19
    move-object/from16 v18, v6
    const/16 v19, 0x2
    move/from16 v20, v11
    const v21, 0x3f800000
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->min(FF)F
    move-result v20
    const/16 v21, 0x0
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->max(FF)F
    move-result v20
    aput v20, v18, v19
    return-void
.end method
.method public static press()V
    .locals 17
    :l_0
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v10
    move-object/from16 v6, v10
    const/16 v10, 0x8
    move/from16 v0, v10
    new-array v2, v0, [I
    move-object/from16 v10, v2
    move-object/from16 v7, v10
    invoke-static {}, LX96Lut492;->photo()Z
    move-result v10
    if-eqz v10, :l_18
    move-object/from16 v10, v6
    const/16 v11, 0x0
    move-object/from16 v12, v7
    const/16 v13, 0x0
    const/16 v14, 0x7
    invoke-static/range {v10 .. v14}, Ljava/lang/System;->arraycopy(Ljava/lang/Object;ILjava/lang/Object;II)V
    :l_18
    move-object/from16 v10, v7
    const/16 v11, 0x7
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J
    move-result-wide v12
    const-wide/16 v14, 0x3e8
    div-long v12, v12, v14
    move-wide/from16 v0, v12
    long-to-int v2, v0
    move/from16 v12, v2
    aput v12, v10, v11
    sget-object v10, LX96Look533;->shots:Ljava/util/ArrayDeque;
    move-object/from16 v11, v10
    move-object/from16 v8, v11
    monitor-enter v10
    :l_2a
    sget-object v10, LX96Look533;->shots:Ljava/util/ArrayDeque;
    invoke-virtual/range {v10 .. v10}, Ljava/util/ArrayDeque;->size()I
    move-result v10
    const/16 v11, 0x10
    move/from16 v0, v10
    move/from16 v1, v11
    if-lt v0, v1, :l_3c
    sget-object v10, LX96Look533;->shots:Ljava/util/ArrayDeque;
    invoke-virtual/range {v10 .. v10}, Ljava/util/ArrayDeque;->poll()Ljava/lang/Object;
    move-result-object v10
    :l_3c
    sget-object v10, LX96Look533;->shots:Ljava/util/ArrayDeque;
    move-object/from16 v11, v7
    invoke-virtual/range {v10 .. v11}, Ljava/util/ArrayDeque;->add(Ljava/lang/Object;)Z
    move-result v10
    move-object/from16 v10, v8
    monitor-exit v10
    :l_46
    goto/32 :l_4e
    :l_49
    move-exception v10
    move-object/from16 v9, v10
    move-object/from16 v10, v8
    monitor-exit v10
    :l_4c
    move-object/from16 v10, v9
    throw v10
    :l_4e
    goto/32 :l_69
    :l_51
    move-exception v10
    move-object/from16 v6, v10
    new-instance v10, Ljava/lang/StringBuilder;
    move-object/from16 v11, v10
    invoke-direct/range {v11 .. v11}, Ljava/lang/StringBuilder;-><init>()V
    const-string v11, "press: "
    invoke-virtual/range {v10 .. v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v10
    move-object/from16 v11, v6
    invoke-virtual/range {v10 .. v11}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v10
    invoke-virtual/range {v10 .. v10}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v10
    invoke-static/range {v10 .. v10}, LX96Look533;->say(Ljava/lang/String;)V
    :l_69
    return-void
    .catch Ljava/lang/Throwable; {:l_0 .. :l_2a} :l_51
    .catchall {:l_2a .. :l_46} :l_49
    .catch Ljava/lang/Throwable; {:l_46 .. :l_49} :l_51
    .catchall {:l_49 .. :l_4c} :l_49
    .catch Ljava/lang/Throwable; {:l_4c .. :l_4e} :l_51
.end method
.method private static turn()[I
    .locals 15
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J
    move-result-wide v10
    const-wide/16 v12, 0x3e8
    div-long v10, v10, v12
    move-wide/from16 v0, v10
    long-to-int v2, v0
    move/from16 v10, v2
    move/from16 v6, v10
    sget-object v10, LX96Look533;->shots:Ljava/util/ArrayDeque;
    move-object/from16 v11, v10
    move-object/from16 v7, v11
    monitor-enter v10
    :l_f
    sget-object v10, LX96Look533;->shots:Ljava/util/ArrayDeque;
    invoke-virtual/range {v10 .. v10}, Ljava/util/ArrayDeque;->poll()Ljava/lang/Object;
    move-result-object v10
    check-cast v10, [I
    move-object/from16 v11, v10
    move-object/from16 v8, v11
    if-eqz v10, :l_2c
    move/from16 v10, v6
    move-object/from16 v11, v8
    const/16 v12, 0x7
    aget v11, v11, v12
    sub-int v10, v10, v11
    const/16 v11, 0x5a
    move/from16 v0, v10
    move/from16 v1, v11
    if-ge v0, v1, :l_f
    move-object/from16 v10, v8
    move-object/from16 v11, v7
    monitor-exit v11
    :l_2b
    return-object v10
    :l_2c
    move-object/from16 v10, v7
    monitor-exit v10
    :l_2e
    goto/32 :l_36
    :l_31
    move-exception v10
    move-object/from16 v9, v10
    move-object/from16 v10, v7
    monitor-exit v10
    :l_34
    move-object/from16 v10, v9
    throw v10
    :l_36
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v10
    return-object v10
    .catchall {:l_f .. :l_2b} :l_31
    .catchall {:l_2c .. :l_2e} :l_31
    .catchall {:l_31 .. :l_34} :l_31
.end method
.method private constructor <init>(JIIII[I)V
    .locals 18
    move-object/from16 v6, p0
    move-wide/from16 v7, p1
    move/from16 v9, p3
    move/from16 v10, p4
    move/from16 v11, p5
    move/from16 v12, p6
    move-object/from16 v13, p7
    move-object/from16 v14, v6
    const-string v15, "x96look533"
    invoke-direct/range {v14 .. v15}, Ljava/lang/Thread;-><init>(Ljava/lang/String;)V
    move-object/from16 v14, v6
    move-wide/from16 v15, v7
    move-object/from16 v0, v14
    move-wide/from16 v2, v15
    iput-wide v2, v0, LX96Look533;->p:J
    move-object/from16 v14, v6
    move/from16 v15, v9
    move-object/from16 v0, v14
    move/from16 v2, v15
    iput v2, v0, LX96Look533;->w:I
    move-object/from16 v14, v6
    move/from16 v15, v10
    move-object/from16 v0, v14
    move/from16 v2, v15
    iput v2, v0, LX96Look533;->y0:I
    move-object/from16 v14, v6
    move/from16 v15, v11
    move-object/from16 v0, v14
    move/from16 v2, v15
    iput v2, v0, LX96Look533;->y1:I
    move-object/from16 v14, v6
    move/from16 v15, v12
    move-object/from16 v0, v14
    move/from16 v2, v15
    iput v2, v0, LX96Look533;->ys:I
    move-object/from16 v14, v6
    move-object/from16 v15, v13
    move-object/from16 v0, v14
    move-object/from16 v2, v15
    iput-object v2, v0, LX96Look533;->v:[I
    return-void
.end method
.method public run()V
    .locals 23
    move-object/from16 v6, p0
    move-object/from16 v7, v6
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-wide v2, v0, LX96Look533;->p:J
    move-wide/from16 v8, v2
    move-object/from16 v10, v6
    move-object/from16 v0, v10
    iget v2, v0, LX96Look533;->w:I
    move/from16 v10, v2
    move-object/from16 v11, v6
    move-object/from16 v0, v11
    iget v2, v0, LX96Look533;->y0:I
    move/from16 v11, v2
    move-object/from16 v12, v6
    move-object/from16 v0, v12
    iget v2, v0, LX96Look533;->y1:I
    move/from16 v12, v2
    move-object/from16 v13, v6
    move-object/from16 v0, v13
    iget v2, v0, LX96Look533;->ys:I
    move/from16 v13, v2
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget-object v2, v0, LX96Look533;->v:[I
    move-object/from16 v14, v2
    const/16 v15, 0x0
    aget v14, v14, v15
    move-object/from16 v15, v6
    move-object/from16 v0, v15
    iget-object v2, v0, LX96Look533;->v:[I
    move-object/from16 v15, v2
    const/16 v16, 0x1
    aget v15, v15, v16
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget-object v2, v0, LX96Look533;->v:[I
    move-object/from16 v16, v2
    const/16 v17, 0x2
    aget v16, v16, v17
    move-object/from16 v17, v6
    move-object/from16 v0, v17
    iget-object v2, v0, LX96Look533;->v:[I
    move-object/from16 v17, v2
    const/16 v18, 0x3
    aget v17, v17, v18
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget-object v2, v0, LX96Look533;->v:[I
    move-object/from16 v18, v2
    const/16 v19, 0x4
    aget v18, v18, v19
    move-object/from16 v19, v6
    move-object/from16 v0, v19
    iget-object v2, v0, LX96Look533;->v:[I
    move-object/from16 v19, v2
    const/16 v20, 0x5
    aget v19, v19, v20
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget-object v2, v0, LX96Look533;->v:[I
    move-object/from16 v20, v2
    const/16 v21, 0x6
    aget v20, v20, v21
    invoke-static/range {v8 .. v20}, LX96Look533;->part(JIIIIIIIIIII)I
    move-result v8
    move-object/from16 v0, v7
    move/from16 v2, v8
    iput v2, v0, LX96Look533;->done:I
    return-void
.end method
.method private static native part(JIIIIIIIIIII)I
.end method
.method public static go(JIIIIII)V
    .locals 37
    move-wide/from16 v6, p0
    move/from16 v8, p2
    move/from16 v9, p3
    move/from16 v10, p4
    move/from16 v11, p5
    move/from16 v12, p6
    move/from16 v13, p7
    :l_0
    invoke-static {}, LX96Look533;->turn()[I
    move-result-object v24
    move-object/from16 v14, v24
    const/16 v24, 0x0
    move/from16 v15, v24
    const/16 v24, 0x0
    move/from16 v16, v24
    :l_b
    move/from16 v24, v16
    const/16 v25, 0x7
    move/from16 v0, v24
    move/from16 v1, v25
    if-ge v0, v1, :l_2a
    move/from16 v24, v15
    move-object/from16 v25, v14
    move/from16 v26, v16
    aget v25, v25, v26
    if-eqz v25, :l_20
    const/16 v25, 0x1
    goto/32 :l_21
    :l_20
    const/16 v25, 0x0
    :l_21
    or-int v24, v24, v25
    move/from16 v15, v24
    add-int/lit8 v16, v16, 0x1
    goto/32 :l_b
    :l_2a
    move/from16 v24, v15
    if-nez v24, :l_30
    :l_2f
    return-void
    :l_30
    move/from16 v24, v13
    const/16 v25, 0x3
    move/from16 v0, v24
    move/from16 v1, v25
    if-ne v0, v1, :l_42
    move/from16 v24, v10
    const/16 v25, 0x3
    move/from16 v0, v24
    move/from16 v1, v25
    if-ne v0, v1, :l_42
    move/from16 v24, v12
    const/16 v25, 0x1
    move/from16 v0, v24
    move/from16 v1, v25
    if-eq v0, v1, :l_75
    :l_42
    new-instance v24, Ljava/lang/StringBuilder;
    move-object/from16 v25, v24
    invoke-direct/range {v25 .. v25}, Ljava/lang/StringBuilder;-><init>()V
    const-string v25, "this kind of picture is not known ("
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    move/from16 v25, v10
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, " "
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    move/from16 v25, v12
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, " "
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    move/from16 v25, v13
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, "), no sliders in it"
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    invoke-virtual/range {v24 .. v24}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v24
    invoke-static/range {v24 .. v24}, LX96Look533;->say(Ljava/lang/String;)V
    :l_74
    return-void
    :l_75
    const-string v24, "x96look533"
    move-object/from16 v25, v24
    move-object/from16 v16, v25
    monitor-enter v24
    :l_7b
    sget v24, LX96Look533;->there:I
    if-nez v24, :l_8e
    const/16 v24, -0x1
    sput v24, LX96Look533;->there:I
    const-string v24, "x96look533"
    invoke-static/range {v24 .. v24}, Ljava/lang/System;->loadLibrary(Ljava/lang/String;)V
    const/16 v24, 0x1
    sput v24, LX96Look533;->there:I
    :l_8e
    sget v24, LX96Look533;->there:I
    if-gez v24, :l_98
    move-object/from16 v24, v16
    monitor-exit v24
    :l_97
    return-void
    :l_98
    move-object/from16 v24, v16
    monitor-exit v24
    :l_9b
    goto/32 :l_a6
    :l_9e
    move-exception v24
    move-object/from16 v17, v24
    move-object/from16 v24, v16
    monitor-exit v24
    :l_a3
    move-object/from16 v24, v17
    throw v24
    :l_a6
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J
    move-result-wide v24
    move-wide/from16 v16, v24
    const/16 v24, 0x4
    move/from16 v18, v24
    const/16 v24, 0x0
    move/from16 v19, v24
    move/from16 v24, v18
    move/from16 v0, v24
    new-array v2, v0, [LX96Look533;
    move-object/from16 v24, v2
    move-object/from16 v20, v24
    const/16 v24, 0x0
    move/from16 v21, v24
    move/from16 v24, v18
    const/16 v25, 0x1
    sub-int v24, v24, v25
    move/from16 v22, v24
    :l_c1
    move/from16 v24, v22
    if-ltz v24, :l_11b
    move-object/from16 v24, v20
    move/from16 v25, v22
    new-instance v26, LX96Look533;
    move-object/from16 v27, v26
    move-wide/from16 v28, v6
    move/from16 v30, v8
    move/from16 v31, v9
    move/from16 v0, v31
    int-to-long v2, v0
    move-wide/from16 v31, v2
    move/from16 v33, v22
    move/from16 v0, v33
    int-to-long v2, v0
    move-wide/from16 v33, v2
    mul-long v31, v31, v33
    move/from16 v33, v18
    move/from16 v0, v33
    int-to-long v2, v0
    move-wide/from16 v33, v2
    div-long v31, v31, v33
    move-wide/from16 v0, v31
    long-to-int v2, v0
    move/from16 v31, v2
    move/from16 v32, v9
    move/from16 v0, v32
    int-to-long v2, v0
    move-wide/from16 v32, v2
    move/from16 v34, v22
    const/16 v35, 0x1
    add-int v34, v34, v35
    move/from16 v0, v34
    int-to-long v2, v0
    move-wide/from16 v34, v2
    mul-long v32, v32, v34
    move/from16 v34, v18
    move/from16 v0, v34
    int-to-long v2, v0
    move-wide/from16 v34, v2
    div-long v32, v32, v34
    move-wide/from16 v0, v32
    long-to-int v2, v0
    move/from16 v32, v2
    move/from16 v33, v11
    move-object/from16 v34, v14
    invoke-direct/range {v27 .. v34}, LX96Look533;-><init>(JIIII[I)V
    aput-object v26, v24, v25
    move/from16 v24, v22
    if-nez v24, :l_100
    move-object/from16 v24, v20
    move/from16 v25, v22
    aget-object v24, v24, v25
    invoke-virtual/range {v24 .. v24}, LX96Look533;->run()V
    goto/32 :l_115
    :l_100
    move-object/from16 v24, v20
    move/from16 v25, v22
    aget-object v24, v24, v25
    invoke-virtual/range {v24 .. v24}, LX96Look533;->start()V
    :l_108
    goto/32 :l_115
    :l_10b
    move-exception v24
    move-object/from16 v23, v24
    move-object/from16 v24, v20
    move/from16 v25, v22
    aget-object v24, v24, v25
    invoke-virtual/range {v24 .. v24}, LX96Look533;->run()V
    :l_115
    add-int/lit8 v22, v22, -0x1
    goto/32 :l_c1
    :l_11b
    const/16 v24, 0x1
    move/from16 v22, v24
    :l_11e
    move/from16 v24, v22
    move/from16 v25, v18
    move/from16 v0, v24
    move/from16 v1, v25
    if-ge v0, v1, :l_13e
    :l_125
    move-object/from16 v24, v20
    move/from16 v25, v22
    aget-object v24, v24, v25
    invoke-virtual/range {v24 .. v24}, LX96Look533;->join()V
    :l_12d
    goto/32 :l_138
    :l_130
    move-exception v24
    move-object/from16 v23, v24
    const/16 v24, 0x1
    move/from16 v21, v24
    goto/32 :l_125
    :l_138
    add-int/lit8 v22, v22, 0x1
    goto/32 :l_11e
    :l_13e
    move/from16 v24, v21
    if-eqz v24, :l_149
    invoke-static {}, Ljava/lang/Thread;->currentThread()Ljava/lang/Thread;
    move-result-object v24
    invoke-virtual/range {v24 .. v24}, Ljava/lang/Thread;->interrupt()V
    :l_149
    const/16 v24, 0x0
    move/from16 v22, v24
    :l_14c
    move/from16 v24, v22
    move/from16 v25, v18
    move/from16 v0, v24
    move/from16 v1, v25
    if-ge v0, v1, :l_166
    move/from16 v24, v19
    move-object/from16 v25, v20
    move/from16 v26, v22
    aget-object v25, v25, v26
    move-object/from16 v0, v25
    iget v2, v0, LX96Look533;->done:I
    move/from16 v25, v2
    add-int v24, v24, v25
    move/from16 v19, v24
    add-int/lit8 v22, v22, 0x1
    goto/32 :l_14c
    :l_166
    new-instance v24, Ljava/lang/StringBuilder;
    move-object/from16 v25, v24
    invoke-direct/range {v25 .. v25}, Ljava/lang/StringBuilder;-><init>()V
    const-string v25, "in the photo: "
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    move-object/from16 v25, v14
    invoke-static/range {v25 .. v25}, LX96Look533;->text([I)Ljava/lang/String;
    move-result-object v25
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, "; "
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    move/from16 v25, v19
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, " of "
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    move/from16 v25, v9
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, " rows, "
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J
    move-result-wide v25
    move-wide/from16 v27, v16
    sub-long v25, v25, v27
    invoke-virtual/range {v24 .. v26}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, " ms (off: "
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, "x96_look533_off.txt"
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    const-string v25, ")"
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    invoke-virtual/range {v24 .. v24}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v24
    invoke-static/range {v24 .. v24}, LX96Look533;->say(Ljava/lang/String;)V
    :l_1b6
    goto/32 :l_1d3
    :l_1b9
    move-exception v24
    move-object/from16 v14, v24
    new-instance v24, Ljava/lang/StringBuilder;
    move-object/from16 v25, v24
    invoke-direct/range {v25 .. v25}, Ljava/lang/StringBuilder;-><init>()V
    const-string v25, "photo without the sliders: "
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v24
    move-object/from16 v25, v14
    invoke-virtual/range {v24 .. v25}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v24
    invoke-virtual/range {v24 .. v24}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v24
    invoke-static/range {v24 .. v24}, LX96Look533;->say(Ljava/lang/String;)V
    :l_1d3
    return-void
    .catch Ljava/lang/Throwable; {:l_0 .. :l_2f} :l_1b9
    .catch Ljava/lang/Throwable; {:l_30 .. :l_74} :l_1b9
    .catch Ljava/lang/Throwable; {:l_75 .. :l_7b} :l_1b9
    .catchall {:l_7b .. :l_97} :l_9e
    .catchall {:l_98 .. :l_9b} :l_9e
    .catch Ljava/lang/Throwable; {:l_9b .. :l_9e} :l_1b9
    .catchall {:l_9e .. :l_a3} :l_9e
    .catch Ljava/lang/Throwable; {:l_a3 .. :l_100} :l_1b9
    .catch Ljava/lang/Throwable; {:l_100 .. :l_108} :l_10b
    .catch Ljava/lang/Throwable; {:l_100 .. :l_108} :l_1b9
    .catch Ljava/lang/Throwable; {:l_108 .. :l_125} :l_1b9
    .catch Ljava/lang/InterruptedException; {:l_125 .. :l_12d} :l_130
    .catch Ljava/lang/Throwable; {:l_125 .. :l_12d} :l_1b9
    .catch Ljava/lang/Throwable; {:l_12d .. :l_1b6} :l_1b9
.end method
.method static constructor <clinit>()V
    .locals 11
    const/16 v6, 0x7
    move/from16 v0, v6
    new-array v2, v0, [Ljava/lang/String;
    move-object/from16 v6, v2
    move-object/from16 v7, v6
    const/16 v8, 0x0
    const-string v9, "Contrast"
    aput-object v9, v7, v8
    move-object/from16 v7, v6
    const/16 v8, 0x1
    const-string v9, "Shadows"
    aput-object v9, v7, v8
    move-object/from16 v7, v6
    const/16 v8, 0x2
    const-string v9, "Saturation"
    aput-object v9, v7, v8
    move-object/from16 v7, v6
    const/16 v8, 0x3
    const-string v9, "Vibrance"
    aput-object v9, v7, v8
    move-object/from16 v7, v6
    const/16 v8, 0x4
    const-string v9, "Tint"
    aput-object v9, v7, v8
    move-object/from16 v7, v6
    const/16 v8, 0x5
    const-string v9, "Exposure"
    aput-object v9, v7, v8
    move-object/from16 v7, v6
    const/16 v8, 0x6
    const-string v9, "WB"
    aput-object v9, v7, v8
    sput-object v6, LX96Look533;->NAME:[Ljava/lang/String;
    new-instance v6, Ljava/util/ArrayDeque;
    move-object/from16 v7, v6
    invoke-direct/range {v7 .. v7}, Ljava/util/ArrayDeque;-><init>()V
    sput-object v6, LX96Look533;->shots:Ljava/util/ArrayDeque;
    return-void
.end method

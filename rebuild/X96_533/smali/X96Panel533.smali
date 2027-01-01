.class public final LX96Panel533;
.super Landroid/view/View;
.implements Landroid/view/ViewTreeObserver$OnPreDrawListener;
.implements Ljava/lang/Runnable;
.field static final BLUE:I = -0x443a17
.field static final INK:I = -0xddd9d1
.field static final GREY:I = -0x565653
.field static final CARD:I = -0xe4e4e3
.field static final HIGH:I = 0x68
.field private static knob:LX96Panel533;
.field private static card:LX96Panel533;
.field private static wait:Z
.field private static pick:I
.field private final aux:Landroid/view/View;
.field private final shut:Landroid/view/View;
.field private final big:Z
.field private final d:F
.field private final p:Landroid/graphics/Paint;
.field private final q:Landroid/graphics/RectF;
.field private final at:[I
.field private x0:F
.field private x1:F
.field private top:F
.field private hide:F
.field private hold:I
.field private tap:J
.field private tapX:F
.field private back:LX96Back533;
.field private tree:Landroid/view/ViewTreeObserver;
.method private constructor <init>(Landroid/content/Context;Landroid/view/View;Landroid/view/View;)V
    .locals 15
    move-object/from16 v6, p0
    move-object/from16 v7, p1
    move-object/from16 v8, p2
    move-object/from16 v9, p3
    move-object/from16 v10, v6
    move-object/from16 v11, v7
    invoke-direct/range {v10 .. v11}, Landroid/view/View;-><init>(Landroid/content/Context;)V
    move-object/from16 v10, v6
    new-instance v11, Landroid/graphics/Paint;
    move-object/from16 v12, v11
    const/16 v13, 0x1
    invoke-direct/range {v12 .. v13}, Landroid/graphics/Paint;-><init>(I)V
    move-object/from16 v0, v10
    move-object/from16 v2, v11
    iput-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v10, v6
    new-instance v11, Landroid/graphics/RectF;
    move-object/from16 v12, v11
    invoke-direct/range {v12 .. v12}, Landroid/graphics/RectF;-><init>()V
    move-object/from16 v0, v10
    move-object/from16 v2, v11
    iput-object v2, v0, LX96Panel533;->q:Landroid/graphics/RectF;
    move-object/from16 v10, v6
    const/16 v11, 0x2
    move/from16 v0, v11
    new-array v2, v0, [I
    move-object/from16 v11, v2
    move-object/from16 v0, v10
    move-object/from16 v2, v11
    iput-object v2, v0, LX96Panel533;->at:[I
    move-object/from16 v10, v6
    move-object/from16 v11, v8
    move-object/from16 v0, v10
    move-object/from16 v2, v11
    iput-object v2, v0, LX96Panel533;->aux:Landroid/view/View;
    move-object/from16 v10, v6
    move-object/from16 v11, v9
    move-object/from16 v0, v10
    move-object/from16 v2, v11
    iput-object v2, v0, LX96Panel533;->shut:Landroid/view/View;
    move-object/from16 v10, v6
    move-object/from16 v11, v8
    if-nez v11, :l_36
    const/16 v11, 0x1
    goto/32 :l_37
    :l_36
    const/16 v11, 0x0
    :l_37
    move-object/from16 v0, v10
    move/from16 v2, v11
    iput-boolean v2, v0, LX96Panel533;->big:Z
    move-object/from16 v10, v6
    move-object/from16 v11, v7
    invoke-virtual/range {v11 .. v11}, Landroid/content/Context;->getResources()Landroid/content/res/Resources;
    move-result-object v11
    invoke-virtual/range {v11 .. v11}, Landroid/content/res/Resources;->getDisplayMetrics()Landroid/util/DisplayMetrics;
    move-result-object v11
    move-object/from16 v0, v11
    iget v2, v0, Landroid/util/DisplayMetrics;->density:F
    move/from16 v11, v2
    move-object/from16 v0, v10
    move/from16 v2, v11
    iput v2, v0, LX96Panel533;->d:F
    move-object/from16 v10, v6
    const-string v11, "Picture sliders"
    invoke-virtual/range {v10 .. v11}, LX96Panel533;->setContentDescription(Ljava/lang/CharSequence;)V
    move-object/from16 v10, v6
    move-object/from16 v0, v10
    iget-boolean v2, v0, LX96Panel533;->big:Z
    move/from16 v10, v2
    if-nez v10, :l_5a
    move-object/from16 v10, v6
    const/16 v11, 0x1
    invoke-virtual/range {v10 .. v11}, LX96Panel533;->setClickable(Z)V
    :l_5a
    return-void
.end method
.method public static at(Landroid/view/View;)V
    .locals 15
    move-object/from16 v6, p0
    :l_0
    sget-boolean v8, LX96Panel533;->wait:Z
    if-nez v8, :l_28
    move-object/from16 v8, v6
    if-eqz v8, :l_28
    move-object/from16 v8, v6
    invoke-static/range {v8 .. v8}, LX96Panel533;->there(Landroid/view/View;)Z
    move-result v8
    if-nez v8, :l_28
    move-object/from16 v8, v6
    invoke-virtual/range {v8 .. v8}, Landroid/view/View;->isShown()Z
    move-result v8
    if-eqz v8, :l_28
    move-object/from16 v8, v6
    invoke-virtual/range {v8 .. v8}, Landroid/view/View;->getParent()Landroid/view/ViewParent;
    move-result-object v8
    move-object/from16 v0, v8
    instance-of v2, v0, Landroid/widget/FrameLayout;
    move/from16 v8, v2
    if-eqz v8, :l_28
    invoke-static {}, LX96Look533;->gone()Z
    move-result v8
    if-eqz v8, :l_29
    :l_28
    return-void
    :l_29
    move-object/from16 v8, v6
    new-instance v9, LX96Panel533;
    move-object/from16 v10, v9
    move-object/from16 v11, v6
    invoke-virtual/range {v11 .. v11}, Landroid/view/View;->getContext()Landroid/content/Context;
    move-result-object v11
    move-object/from16 v12, v6
    const/16 v13, 0x0
    invoke-direct/range {v10 .. v13}, LX96Panel533;-><init>(Landroid/content/Context;Landroid/view/View;Landroid/view/View;)V
    invoke-virtual/range {v8 .. v9}, Landroid/view/View;->post(Ljava/lang/Runnable;)Z
    move-result v8
    sput-boolean v8, LX96Panel533;->wait:Z
    :l_3d
    goto/32 :l_57
    :l_40
    move-exception v8
    move-object/from16 v7, v8
    new-instance v8, Ljava/lang/StringBuilder;
    move-object/from16 v9, v8
    invoke-direct/range {v9 .. v9}, Ljava/lang/StringBuilder;-><init>()V
    const-string v9, "button: "
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v8
    move-object/from16 v9, v7
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v8
    invoke-virtual/range {v8 .. v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v8
    invoke-static/range {v8 .. v8}, LX96Look533;->say(Ljava/lang/String;)V
    :l_57
    return-void
    .catch Ljava/lang/Throwable; {:l_0 .. :l_28} :l_40
    .catch Ljava/lang/Throwable; {:l_29 .. :l_3d} :l_40
.end method
.method private static there(Landroid/view/View;)Z
    .locals 11
    move-object/from16 v6, p0
    sget-object v8, LX96Panel533;->knob:LX96Panel533;
    if-eqz v8, :l_1c
    sget-object v8, LX96Panel533;->knob:LX96Panel533;
    invoke-virtual/range {v8 .. v8}, LX96Panel533;->isAttachedToWindow()Z
    move-result v8
    if-eqz v8, :l_1c
    sget-object v8, LX96Panel533;->knob:LX96Panel533;
    invoke-virtual/range {v8 .. v8}, LX96Panel533;->getRootView()Landroid/view/View;
    move-result-object v8
    move-object/from16 v9, v6
    invoke-virtual/range {v9 .. v9}, Landroid/view/View;->getRootView()Landroid/view/View;
    move-result-object v9
    move-object/from16 v0, v8
    move-object/from16 v1, v9
    if-eq v0, v1, :l_1e
    :l_1c
    const/16 v8, 0x0
    return v8
    :l_1e
    sget-object v8, LX96Panel533;->knob:LX96Panel533;
    invoke-virtual/range {v8 .. v8}, LX96Panel533;->getParent()Landroid/view/ViewParent;
    move-result-object v8
    move-object/from16 v7, v8
    move-object/from16 v8, v7
    move-object/from16 v0, v8
    instance-of v2, v0, Landroid/view/View;
    move/from16 v8, v2
    if-eqz v8, :l_3a
    move-object/from16 v8, v7
    check-cast v8, Landroid/view/View;
    invoke-virtual/range {v8 .. v8}, Landroid/view/View;->isShown()Z
    move-result v8
    if-eqz v8, :l_3a
    const/16 v8, 0x1
    goto/32 :l_3b
    :l_3a
    const/16 v8, 0x0
    :l_3b
    return v8
.end method
.method public run()V
    .locals 16
    move-object/from16 v6, p0
    const/16 v9, 0x0
    sput-boolean v9, LX96Panel533;->wait:Z
    :l_4
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget-object v2, v0, LX96Panel533;->aux:Landroid/view/View;
    move-object/from16 v9, v2
    invoke-static/range {v9 .. v9}, LX96Panel533;->there(Landroid/view/View;)Z
    move-result v9
    if-nez v9, :l_1b
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget-object v2, v0, LX96Panel533;->aux:Landroid/view/View;
    move-object/from16 v9, v2
    invoke-virtual/range {v9 .. v9}, Landroid/view/View;->getParent()Landroid/view/ViewParent;
    move-result-object v9
    move-object/from16 v0, v9
    instance-of v2, v0, Landroid/widget/FrameLayout;
    move/from16 v9, v2
    if-nez v9, :l_1c
    :l_1b
    return-void
    :l_1c
    sget-object v9, LX96Panel533;->knob:LX96Panel533;
    if-eqz v9, :l_3d
    sget-object v9, LX96Panel533;->knob:LX96Panel533;
    invoke-virtual/range {v9 .. v9}, LX96Panel533;->getParent()Landroid/view/ViewParent;
    move-result-object v9
    move-object/from16 v0, v9
    instance-of v2, v0, Landroid/view/ViewGroup;
    move/from16 v9, v2
    if-eqz v9, :l_3d
    sget-object v9, LX96Panel533;->knob:LX96Panel533;
    invoke-virtual/range {v9 .. v9}, LX96Panel533;->getParent()Landroid/view/ViewParent;
    move-result-object v9
    check-cast v9, Landroid/view/ViewGroup;
    sget-object v10, LX96Panel533;->knob:LX96Panel533;
    invoke-virtual/range {v9 .. v10}, Landroid/view/ViewGroup;->removeView(Landroid/view/View;)V
    :l_3d
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget-object v2, v0, LX96Panel533;->aux:Landroid/view/View;
    move-object/from16 v9, v2
    invoke-virtual/range {v9 .. v9}, Landroid/view/View;->getLayoutParams()Landroid/view/ViewGroup$LayoutParams;
    move-result-object v9
    move-object/from16 v0, v9
    instance-of v2, v0, Landroid/widget/FrameLayout$LayoutParams;
    move/from16 v9, v2
    if-eqz v9, :l_62
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget-object v2, v0, LX96Panel533;->aux:Landroid/view/View;
    move-object/from16 v9, v2
    invoke-virtual/range {v9 .. v9}, Landroid/view/View;->getLayoutParams()Landroid/view/ViewGroup$LayoutParams;
    move-result-object v9
    check-cast v9, Landroid/widget/FrameLayout$LayoutParams;
    move-object/from16 v0, v9
    iget v2, v0, Landroid/widget/FrameLayout$LayoutParams;->gravity:I
    move/from16 v9, v2
    const/16 v10, 0x7
    and-int v9, v9, v10
    const/16 v10, 0x3
    move/from16 v0, v9
    move/from16 v1, v10
    if-ne v0, v1, :l_62
    const/16 v9, 0x1
    goto/32 :l_63
    :l_62
    const/16 v9, 0x0
    :l_63
    move/from16 v7, v9
    new-instance v9, Landroid/widget/FrameLayout$LayoutParams;
    move-object/from16 v10, v9
    move-object/from16 v11, v6
    const v12, 0x42400000
    invoke-direct/range {v11 .. v12}, LX96Panel533;->px(F)I
    move-result v11
    move-object/from16 v12, v6
    const v13, 0x42400000
    invoke-direct/range {v12 .. v13}, LX96Panel533;->px(F)I
    move-result v12
    move/from16 v13, v7
    if-eqz v13, :l_7c
    const/16 v13, 0x5
    goto/32 :l_7d
    :l_7c
    const/16 v13, 0x3
    :l_7d
    const/16 v14, 0x50
    or-int v13, v13, v14
    invoke-direct/range {v10 .. v13}, Landroid/widget/FrameLayout$LayoutParams;-><init>(III)V
    move-object/from16 v8, v9
    move-object/from16 v9, v8
    move-object/from16 v10, v8
    move-object/from16 v11, v6
    const v12, 0x41e00000
    invoke-direct/range {v11 .. v12}, LX96Panel533;->px(F)I
    move-result v11
    move/from16 v0, v11
    move-object/from16 v2, v10
    move/from16 v10, v0
    move-object/from16 v11, v2
    move/from16 v12, v0
    move-object/from16 v0, v11
    move/from16 v2, v12
    iput v2, v0, Landroid/widget/FrameLayout$LayoutParams;->rightMargin:I
    move-object/from16 v0, v9
    move/from16 v2, v10
    iput v2, v0, Landroid/widget/FrameLayout$LayoutParams;->leftMargin:I
    move-object/from16 v9, v8
    move-object/from16 v10, v6
    const v11, 0x42640000
    invoke-direct/range {v10 .. v11}, LX96Panel533;->px(F)I
    move-result v10
    move-object/from16 v0, v9
    move/from16 v2, v10
    iput v2, v0, Landroid/widget/FrameLayout$LayoutParams;->bottomMargin:I
    move-object/from16 v9, v6
    sput-object v9, LX96Panel533;->knob:LX96Panel533;
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget-object v2, v0, LX96Panel533;->aux:Landroid/view/View;
    move-object/from16 v9, v2
    invoke-virtual/range {v9 .. v9}, Landroid/view/View;->getParent()Landroid/view/ViewParent;
    move-result-object v9
    check-cast v9, Landroid/widget/FrameLayout;
    move-object/from16 v10, v6
    move-object/from16 v11, v8
    invoke-virtual/range {v9 .. v11}, Landroid/widget/FrameLayout;->addView(Landroid/view/View;Landroid/view/ViewGroup$LayoutParams;)V
    new-instance v9, Ljava/lang/StringBuilder;
    move-object/from16 v10, v9
    invoke-direct/range {v10 .. v10}, Ljava/lang/StringBuilder;-><init>()V
    const-string v10, "button is there; sliders: "
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v10
    invoke-static/range {v10 .. v10}, LX96Look533;->text([I)Ljava/lang/String;
    move-result-object v10
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-virtual/range {v9 .. v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v9
    invoke-static/range {v9 .. v9}, LX96Look533;->say(Ljava/lang/String;)V
    :l_cb
    goto/32 :l_e5
    :l_ce
    move-exception v9
    move-object/from16 v7, v9
    new-instance v9, Ljava/lang/StringBuilder;
    move-object/from16 v10, v9
    invoke-direct/range {v10 .. v10}, Ljava/lang/StringBuilder;-><init>()V
    const-string v10, "button: "
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    move-object/from16 v10, v7
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-virtual/range {v9 .. v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v9
    invoke-static/range {v9 .. v9}, LX96Look533;->say(Ljava/lang/String;)V
    :l_e5
    return-void
    .catch Ljava/lang/Throwable; {:l_4 .. :l_1b} :l_ce
    .catch Ljava/lang/Throwable; {:l_1c .. :l_cb} :l_ce
.end method
.method private px(F)I
    .locals 11
    move-object/from16 v6, p0
    move/from16 v7, p1
    move/from16 v8, v7
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v9, v2
    mul-float v8, v8, v9
    const v9, 0x3f000000
    add-float v8, v8, v9
    move/from16 v0, v8
    float-to-int v2, v0
    move/from16 v8, v2
    return v8
.end method
.method private open()V
    .locals 18
    move-object/from16 v6, p0
    move-object/from16 v11, v6
    invoke-virtual/range {v11 .. v11}, LX96Panel533;->getRootView()Landroid/view/View;
    move-result-object v11
    move-object/from16 v7, v11
    move-object/from16 v11, v7
    const v12, 0x1020002
    invoke-virtual/range {v11 .. v12}, Landroid/view/View;->findViewById(I)Landroid/view/View;
    move-result-object v11
    move-object/from16 v8, v11
    move-object/from16 v11, v8
    move-object/from16 v0, v11
    instance-of v2, v0, Landroid/widget/FrameLayout;
    move/from16 v11, v2
    if-nez v11, :l_19
    const-string v11, "no place for the sliders"
    invoke-static/range {v11 .. v11}, LX96Look533;->say(Ljava/lang/String;)V
    return-void
    :l_19
    move-object/from16 v11, v6
    invoke-virtual/range {v11 .. v11}, LX96Panel533;->getResources()Landroid/content/res/Resources;
    move-result-object v11
    const-string v12, "shutter_button"
    const-string v13, "id"
    move-object/from16 v14, v6
    invoke-virtual/range {v14 .. v14}, LX96Panel533;->getContext()Landroid/content/Context;
    move-result-object v14
    invoke-virtual/range {v14 .. v14}, Landroid/content/Context;->getPackageName()Ljava/lang/String;
    move-result-object v14
    invoke-virtual/range {v11 .. v14}, Landroid/content/res/Resources;->getIdentifier(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)I
    move-result v11
    move/from16 v9, v11
    move/from16 v11, v9
    if-eqz v11, :l_38
    move-object/from16 v11, v7
    move/from16 v12, v9
    invoke-virtual/range {v11 .. v12}, Landroid/view/View;->findViewById(I)Landroid/view/View;
    move-result-object v11
    goto/32 :l_39
    :l_38
    const/16 v11, 0x0
    :l_39
    move-object/from16 v10, v11
    new-instance v11, LX96Panel533;
    move-object/from16 v12, v11
    move-object/from16 v13, v6
    invoke-virtual/range {v13 .. v13}, LX96Panel533;->getContext()Landroid/content/Context;
    move-result-object v13
    const/16 v14, 0x0
    move-object/from16 v15, v10
    invoke-direct/range {v12 .. v15}, LX96Panel533;-><init>(Landroid/content/Context;Landroid/view/View;Landroid/view/View;)V
    sput-object v11, LX96Panel533;->card:LX96Panel533;
    move-object/from16 v11, v8
    check-cast v11, Landroid/widget/FrameLayout;
    sget-object v12, LX96Panel533;->card:LX96Panel533;
    new-instance v13, Landroid/widget/FrameLayout$LayoutParams;
    move-object/from16 v14, v13
    const/16 v15, -0x1
    const/16 v16, -0x1
    invoke-direct/range {v14 .. v16}, Landroid/widget/FrameLayout$LayoutParams;-><init>(II)V
    invoke-virtual/range {v11 .. v13}, Landroid/widget/FrameLayout;->addView(Landroid/view/View;Landroid/view/ViewGroup$LayoutParams;)V
    move-object/from16 v11, v6
    invoke-virtual/range {v11 .. v11}, LX96Panel533;->invalidate()V
    return-void
.end method
.method static close()V
    .locals 10
    sget-object v7, LX96Panel533;->card:LX96Panel533;
    move-object/from16 v6, v7
    const/16 v7, 0x0
    sput-object v7, LX96Panel533;->card:LX96Panel533;
    move-object/from16 v7, v6
    if-eqz v7, :l_21
    move-object/from16 v7, v6
    invoke-virtual/range {v7 .. v7}, LX96Panel533;->getParent()Landroid/view/ViewParent;
    move-result-object v7
    move-object/from16 v0, v7
    instance-of v2, v0, Landroid/view/ViewGroup;
    move/from16 v7, v2
    if-eqz v7, :l_21
    move-object/from16 v7, v6
    invoke-virtual/range {v7 .. v7}, LX96Panel533;->getParent()Landroid/view/ViewParent;
    move-result-object v7
    check-cast v7, Landroid/view/ViewGroup;
    move-object/from16 v8, v6
    invoke-virtual/range {v7 .. v8}, Landroid/view/ViewGroup;->removeView(Landroid/view/View;)V
    :l_21
    sget-object v7, LX96Panel533;->knob:LX96Panel533;
    if-eqz v7, :l_2d
    sget-object v7, LX96Panel533;->knob:LX96Panel533;
    invoke-virtual/range {v7 .. v7}, LX96Panel533;->invalidate()V
    :l_2d
    return-void
.end method
.method public performClick()Z
    .locals 11
    move-object/from16 v6, p0
    move-object/from16 v8, v6
    invoke-super/range {v8 .. v8}, Landroid/view/View;->performClick()Z
    move-result v8
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-boolean v2, v0, LX96Panel533;->big:Z
    move/from16 v8, v2
    if-eqz v8, :l_e
    const/16 v8, 0x1
    return v8
    :l_e
    sget-object v8, LX96Panel533;->card:LX96Panel533;
    if-eqz v8, :l_1a
    invoke-static {}, LX96Panel533;->close()V
    goto/32 :l_1e
    :l_1a
    move-object/from16 v8, v6
    invoke-direct/range {v8 .. v8}, LX96Panel533;->open()V
    :l_1e
    goto/32 :l_38
    :l_21
    move-exception v8
    move-object/from16 v7, v8
    new-instance v8, Ljava/lang/StringBuilder;
    move-object/from16 v9, v8
    invoke-direct/range {v9 .. v9}, Ljava/lang/StringBuilder;-><init>()V
    const-string v9, "sliders: "
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v8
    move-object/from16 v9, v7
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v8
    invoke-virtual/range {v8 .. v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v8
    invoke-static/range {v8 .. v8}, LX96Look533;->say(Ljava/lang/String;)V
    :l_38
    const/16 v8, 0x1
    return v8
    .catch Ljava/lang/Throwable; {:l_e .. :l_1e} :l_21
.end method
.method protected onAttachedToWindow()V
    .locals 11
    move-object/from16 v6, p0
    move-object/from16 v8, v6
    invoke-super/range {v8 .. v8}, Landroid/view/View;->onAttachedToWindow()V
    move-object/from16 v8, v6
    move-object/from16 v9, v6
    invoke-virtual/range {v9 .. v9}, LX96Panel533;->getViewTreeObserver()Landroid/view/ViewTreeObserver;
    move-result-object v9
    move-object/from16 v0, v8
    move-object/from16 v2, v9
    iput-object v2, v0, LX96Panel533;->tree:Landroid/view/ViewTreeObserver;
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Panel533;->tree:Landroid/view/ViewTreeObserver;
    move-object/from16 v8, v2
    move-object/from16 v9, v6
    invoke-virtual/range {v8 .. v9}, Landroid/view/ViewTreeObserver;->addOnPreDrawListener(Landroid/view/ViewTreeObserver$OnPreDrawListener;)V
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-boolean v2, v0, LX96Panel533;->big:Z
    move/from16 v8, v2
    if-eqz v8, :l_3e
    :l_1b
    move-object/from16 v8, v6
    move-object/from16 v9, v6
    invoke-static/range {v9 .. v9}, LX96Back533;->on(Landroid/view/View;)LX96Back533;
    move-result-object v9
    move-object/from16 v0, v8
    move-object/from16 v2, v9
    iput-object v2, v0, LX96Panel533;->back:LX96Back533;
    :l_23
    goto/32 :l_3e
    :l_26
    move-exception v8
    move-object/from16 v7, v8
    new-instance v8, Ljava/lang/StringBuilder;
    move-object/from16 v9, v8
    invoke-direct/range {v9 .. v9}, Ljava/lang/StringBuilder;-><init>()V
    const-string v9, "back: "
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v8
    move-object/from16 v9, v7
    invoke-virtual/range {v8 .. v9}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v8
    invoke-virtual/range {v8 .. v8}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v8
    invoke-static/range {v8 .. v8}, LX96Look533;->say(Ljava/lang/String;)V
    :l_3e
    return-void
    .catch Ljava/lang/Throwable; {:l_1b .. :l_23} :l_26
.end method
.method protected onDetachedFromWindow()V
    .locals 11
    move-object/from16 v6, p0
    move-object/from16 v8, v6
    invoke-super/range {v8 .. v8}, Landroid/view/View;->onDetachedFromWindow()V
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Panel533;->tree:Landroid/view/ViewTreeObserver;
    move-object/from16 v8, v2
    if-eqz v8, :l_1c
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Panel533;->tree:Landroid/view/ViewTreeObserver;
    move-object/from16 v8, v2
    invoke-virtual/range {v8 .. v8}, Landroid/view/ViewTreeObserver;->isAlive()Z
    move-result v8
    if-eqz v8, :l_1c
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Panel533;->tree:Landroid/view/ViewTreeObserver;
    move-object/from16 v8, v2
    goto/32 :l_20
    :l_1c
    move-object/from16 v8, v6
    invoke-virtual/range {v8 .. v8}, LX96Panel533;->getViewTreeObserver()Landroid/view/ViewTreeObserver;
    move-result-object v8
    :l_20
    move-object/from16 v7, v8
    move-object/from16 v8, v7
    move-object/from16 v9, v6
    invoke-virtual/range {v8 .. v9}, Landroid/view/ViewTreeObserver;->removeOnPreDrawListener(Landroid/view/ViewTreeObserver$OnPreDrawListener;)V
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Panel533;->back:LX96Back533;
    move-object/from16 v8, v2
    if-eqz v8, :l_34
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Panel533;->back:LX96Back533;
    move-object/from16 v8, v2
    invoke-virtual/range {v8 .. v8}, LX96Back533;->off()V
    :l_34
    move-object/from16 v8, v6
    const/16 v9, 0x0
    move-object/from16 v0, v8
    move-object/from16 v2, v9
    iput-object v2, v0, LX96Panel533;->back:LX96Back533;
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-boolean v2, v0, LX96Panel533;->big:Z
    move/from16 v8, v2
    if-nez v8, :l_4a
    sget-object v8, LX96Panel533;->knob:LX96Panel533;
    move-object/from16 v9, v6
    move-object/from16 v0, v8
    move-object/from16 v1, v9
    if-ne v0, v1, :l_4a
    invoke-static {}, LX96Panel533;->close()V
    :l_4a
    return-void
.end method
.method protected onWindowVisibilityChanged(I)V
    .locals 11
    move-object/from16 v6, p0
    move/from16 v7, p1
    move-object/from16 v8, v6
    move/from16 v9, v7
    invoke-super/range {v8 .. v9}, Landroid/view/View;->onWindowVisibilityChanged(I)V
    move/from16 v8, v7
    if-eqz v8, :l_1a
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-boolean v2, v0, LX96Panel533;->big:Z
    move/from16 v8, v2
    if-nez v8, :l_1a
    sget-object v8, LX96Panel533;->knob:LX96Panel533;
    move-object/from16 v9, v6
    move-object/from16 v0, v8
    move-object/from16 v1, v9
    if-ne v0, v1, :l_1a
    invoke-static {}, LX96Panel533;->close()V
    :l_1a
    return-void
.end method
.method public onPreDraw()Z
    .locals 12
    move-object/from16 v6, p0
    :l_0
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget-boolean v2, v0, LX96Panel533;->big:Z
    move/from16 v9, v2
    if-eqz v9, :l_14
    move-object/from16 v9, v6
    invoke-direct/range {v9 .. v9}, LX96Panel533;->place()Z
    move-result v9
    if-eqz v9, :l_12
    move-object/from16 v9, v6
    invoke-virtual/range {v9 .. v9}, LX96Panel533;->invalidate()V
    :l_12
    const/16 v9, 0x1
    :l_13
    return v9
    :l_14
    invoke-static {}, LX96Lut492;->photo()Z
    move-result v9
    move/from16 v7, v9
    move/from16 v9, v7
    if-eqz v9, :l_20
    const/16 v9, 0x0
    goto/32 :l_21
    :l_20
    const/16 v9, 0x4
    :l_21
    move/from16 v8, v9
    move-object/from16 v9, v6
    invoke-virtual/range {v9 .. v9}, LX96Panel533;->getVisibility()I
    move-result v9
    move/from16 v10, v8
    move/from16 v0, v9
    move/from16 v1, v10
    if-eq v0, v1, :l_2f
    move-object/from16 v9, v6
    move/from16 v10, v8
    invoke-virtual/range {v9 .. v10}, LX96Panel533;->setVisibility(I)V
    :l_2f
    sget-object v9, LX96Panel533;->card:LX96Panel533;
    if-eqz v9, :l_4a
    sget-object v9, LX96Panel533;->knob:LX96Panel533;
    move-object/from16 v10, v6
    move-object/from16 v0, v9
    move-object/from16 v1, v10
    if-ne v0, v1, :l_4a
    move/from16 v9, v7
    if-eqz v9, :l_47
    move-object/from16 v9, v6
    invoke-virtual/range {v9 .. v9}, LX96Panel533;->isShown()Z
    move-result v9
    if-nez v9, :l_4a
    :l_47
    invoke-static {}, LX96Panel533;->close()V
    :l_4a
    goto/32 :l_65
    :l_4d
    move-exception v9
    move-object/from16 v7, v9
    new-instance v9, Ljava/lang/StringBuilder;
    move-object/from16 v10, v9
    invoke-direct/range {v10 .. v10}, Ljava/lang/StringBuilder;-><init>()V
    const-string v10, "place: "
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v9
    move-object/from16 v10, v7
    invoke-virtual/range {v9 .. v10}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v9
    invoke-virtual/range {v9 .. v9}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v9
    invoke-static/range {v9 .. v9}, LX96Look533;->say(Ljava/lang/String;)V
    :l_65
    const/16 v9, 0x1
    return v9
    .catch Ljava/lang/Throwable; {:l_0 .. :l_13} :l_4d
    .catch Ljava/lang/Throwable; {:l_14 .. :l_4a} :l_4d
.end method
.method private place()Z
    .locals 22
    move-object/from16 v6, p0
    move-object/from16 v17, v6
    invoke-virtual/range {v17 .. v17}, LX96Panel533;->getWidth()I
    move-result v17
    move/from16 v7, v17
    move-object/from16 v17, v6
    invoke-virtual/range {v17 .. v17}, LX96Panel533;->getHeight()I
    move-result v17
    move/from16 v8, v17
    move/from16 v17, v7
    if-eqz v17, :l_12
    move/from16 v17, v8
    if-nez v17, :l_14
    :l_12
    const/16 v17, 0x0
    return v17
    :l_14
    move-object/from16 v17, v6
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget-object v2, v0, LX96Panel533;->at:[I
    move-object/from16 v18, v2
    invoke-virtual/range {v17 .. v18}, LX96Panel533;->getLocationInWindow([I)V
    move-object/from16 v17, v6
    move-object/from16 v0, v17
    iget-object v2, v0, LX96Panel533;->at:[I
    move-object/from16 v17, v2
    const/16 v18, 0x1
    aget v17, v17, v18
    move/from16 v9, v17
    move-object/from16 v17, v6
    invoke-virtual/range {v17 .. v17}, LX96Panel533;->getRootWindowInsets()Landroid/view/WindowInsets;
    move-result-object v17
    if-nez v17, :l_2e
    const/16 v17, 0x0
    goto/32 :l_35
    :l_2e
    move-object/from16 v17, v6
    invoke-virtual/range {v17 .. v17}, LX96Panel533;->getRootWindowInsets()Landroid/view/WindowInsets;
    move-result-object v17
    invoke-virtual/range {v17 .. v17}, Landroid/view/WindowInsets;->getSystemWindowInsetBottom()I
    move-result v17
    :l_35
    move/from16 v10, v17
    move/from16 v17, v8
    move/from16 v18, v10
    move-object/from16 v19, v6
    const v20, 0x41400000
    invoke-direct/range {v19 .. v20}, LX96Panel533;->px(F)I
    move-result v19
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->max(II)I
    move-result v18
    sub-int v17, v17, v18
    move/from16 v0, v17
    int-to-float v2, v0
    move/from16 v17, v2
    move/from16 v11, v17
    move/from16 v17, v11
    move-object/from16 v18, v6
    const v19, 0x42d00000
    invoke-direct/range {v18 .. v19}, LX96Panel533;->px(F)I
    move-result v18
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    sub-float v17, v17, v18
    move/from16 v12, v17
    move/from16 v17, v12
    move-object/from16 v18, v6
    const v19, 0x41000000
    invoke-direct/range {v18 .. v19}, LX96Panel533;->px(F)I
    move-result v18
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    sub-float v17, v17, v18
    move/from16 v13, v17
    move-object/from16 v17, v6
    const v18, 0x41000000
    invoke-direct/range {v17 .. v18}, LX96Panel533;->px(F)I
    move-result v17
    move/from16 v0, v17
    int-to-float v2, v0
    move/from16 v17, v2
    move/from16 v14, v17
    move/from16 v17, v7
    move-object/from16 v18, v6
    const v19, 0x41000000
    invoke-direct/range {v18 .. v19}, LX96Panel533;->px(F)I
    move-result v18
    sub-int v17, v17, v18
    move/from16 v0, v17
    int-to-float v2, v0
    move/from16 v17, v2
    move/from16 v15, v17
    move/from16 v17, v7
    move/from16 v18, v8
    move/from16 v0, v17
    move/from16 v1, v18
    if-le v0, v1, :l_9e
    move/from16 v17, v14
    move/from16 v18, v7
    move-object/from16 v19, v6
    const v20, 0x43d20000
    invoke-direct/range {v19 .. v20}, LX96Panel533;->px(F)I
    move-result v19
    sub-int v18, v18, v19
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    const v19, 0x40000000
    div-float v18, v18, v19
    invoke-static/range {v17 .. v18}, Ljava/lang/Math;->max(FF)F
    move-result v17
    move/from16 v14, v17
    move/from16 v17, v7
    move/from16 v0, v17
    int-to-float v2, v0
    move/from16 v17, v2
    move/from16 v18, v14
    sub-float v17, v17, v18
    move/from16 v15, v17
    move/from16 v17, v8
    move/from16 v0, v17
    int-to-float v2, v0
    move/from16 v17, v2
    move/from16 v13, v17
    goto/32 :l_f8
    :l_9e
    move-object/from16 v17, v6
    move-object/from16 v0, v17
    iget-object v2, v0, LX96Panel533;->shut:Landroid/view/View;
    move-object/from16 v17, v2
    if-eqz v17, :l_f8
    move-object/from16 v17, v6
    move-object/from16 v0, v17
    iget-object v2, v0, LX96Panel533;->shut:Landroid/view/View;
    move-object/from16 v17, v2
    invoke-virtual/range {v17 .. v17}, Landroid/view/View;->isAttachedToWindow()Z
    move-result v17
    if-eqz v17, :l_f8
    move-object/from16 v17, v6
    move-object/from16 v0, v17
    iget-object v2, v0, LX96Panel533;->shut:Landroid/view/View;
    move-object/from16 v17, v2
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget-object v2, v0, LX96Panel533;->at:[I
    move-object/from16 v18, v2
    invoke-virtual/range {v17 .. v18}, Landroid/view/View;->getLocationInWindow([I)V
    move-object/from16 v17, v6
    move-object/from16 v0, v17
    iget-object v2, v0, LX96Panel533;->at:[I
    move-object/from16 v17, v2
    const/16 v18, 0x1
    aget v17, v17, v18
    move/from16 v18, v9
    sub-int v17, v17, v18
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget-object v2, v0, LX96Panel533;->shut:Landroid/view/View;
    move-object/from16 v18, v2
    invoke-virtual/range {v18 .. v18}, Landroid/view/View;->getHeight()I
    move-result v18
    add-int v17, v17, v18
    move-object/from16 v18, v6
    const v19, 0x40800000
    invoke-direct/range {v18 .. v19}, LX96Panel533;->px(F)I
    move-result v18
    add-int v17, v17, v18
    move/from16 v0, v17
    int-to-float v2, v0
    move/from16 v17, v2
    move/from16 v16, v17
    move/from16 v17, v16
    move/from16 v18, v8
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    const v19, 0x40000000
    div-float v18, v18, v19
    cmpl-float v17, v17, v18
    if-lez v17, :l_f8
    move/from16 v17, v16
    move/from16 v18, v12
    cmpg-float v17, v17, v18
    if-gtz v17, :l_f8
    move/from16 v17, v16
    move/from16 v13, v17
    move/from16 v17, v16
    move/from16 v18, v12
    move/from16 v19, v16
    sub-float v18, v18, v19
    const v19, 0x3f000000
    mul-float v18, v18, v19
    add-float v17, v17, v18
    move/from16 v12, v17
    :l_f8
    move/from16 v17, v12
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v18, v2
    cmpl-float v17, v17, v18
    if-nez v17, :l_122
    move/from16 v17, v14
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v18, v2
    cmpl-float v17, v17, v18
    if-nez v17, :l_122
    move/from16 v17, v15
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v18, v2
    cmpl-float v17, v17, v18
    if-nez v17, :l_122
    move/from16 v17, v13
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->hide:F
    move/from16 v18, v2
    cmpl-float v17, v17, v18
    if-nez v17, :l_122
    const/16 v17, 0x0
    return v17
    :l_122
    move-object/from16 v17, v6
    move/from16 v18, v12
    move-object/from16 v0, v17
    move/from16 v2, v18
    iput v2, v0, LX96Panel533;->top:F
    move-object/from16 v17, v6
    move/from16 v18, v14
    move-object/from16 v0, v17
    move/from16 v2, v18
    iput v2, v0, LX96Panel533;->x0:F
    move-object/from16 v17, v6
    move/from16 v18, v15
    move-object/from16 v0, v17
    move/from16 v2, v18
    iput v2, v0, LX96Panel533;->x1:F
    move-object/from16 v17, v6
    move/from16 v18, v13
    move-object/from16 v0, v17
    move/from16 v2, v18
    iput v2, v0, LX96Panel533;->hide:F
    const/16 v17, 0x1
    return v17
.end method
.method public onTouchEvent(Landroid/view/MotionEvent;)Z
    .locals 18
    move-object/from16 v6, p0
    move-object/from16 v7, p1
    move-object/from16 v13, v6
    move-object/from16 v0, v13
    iget-boolean v2, v0, LX96Panel533;->big:Z
    move/from16 v13, v2
    if-nez v13, :l_d
    move-object/from16 v13, v6
    move-object/from16 v14, v7
    invoke-super/range {v13 .. v14}, Landroid/view/View;->onTouchEvent(Landroid/view/MotionEvent;)Z
    move-result v13
    return v13
    :l_d
    move-object/from16 v13, v7
    invoke-virtual/range {v13 .. v13}, Landroid/view/MotionEvent;->getX()F
    move-result v13
    move/from16 v8, v13
    move-object/from16 v13, v7
    invoke-virtual/range {v13 .. v13}, Landroid/view/MotionEvent;->getY()F
    move-result v13
    move/from16 v9, v13
    move-object/from16 v13, v7
    invoke-virtual/range {v13 .. v13}, Landroid/view/MotionEvent;->getActionMasked()I
    move-result v13
    move/from16 v10, v13
    move/from16 v13, v10
    if-nez v13, :l_121
    move/from16 v13, v9
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->hide:F
    move/from16 v14, v2
    cmpl-float v13, v13, v14
    if-ltz v13, :l_4d
    move/from16 v13, v9
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v14, v2
    cmpg-float v13, v13, v14
    if-ltz v13, :l_46
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v14, v2
    cmpg-float v13, v13, v14
    if-ltz v13, :l_46
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v14, v2
    cmpl-float v13, v13, v14
    if-lez v13, :l_4d
    :l_46
    move-object/from16 v13, v6
    const/16 v14, 0x0
    move-object/from16 v0, v13
    move/from16 v2, v14
    iput v2, v0, LX96Panel533;->hold:I
    const/16 v13, 0x1
    return v13
    :l_4d
    move/from16 v13, v9
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v14, v2
    cmpg-float v13, v13, v14
    if-ltz v13, :l_68
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v14, v2
    cmpg-float v13, v13, v14
    if-ltz v13, :l_68
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v14, v2
    cmpl-float v13, v13, v14
    if-lez v13, :l_6a
    :l_68
    const/16 v13, 0x0
    return v13
    :l_6a
    move-object/from16 v13, v6
    const/16 v14, 0x1
    move-object/from16 v0, v13
    move/from16 v2, v14
    iput v2, v0, LX96Panel533;->hold:I
    move/from16 v13, v9
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v14, v2
    const v15, 0x42580000
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v16, v2
    mul-float v15, v15, v16
    add-float v14, v14, v15
    cmpg-float v13, v13, v14
    if-gez v13, :l_bb
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v14, v2
    sub-float v13, v13, v14
    const v14, 0x40a00000
    mul-float v13, v13, v14
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v14, v2
    move-object/from16 v15, v6
    move-object/from16 v0, v15
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v15, v2
    sub-float v14, v14, v15
    div-float v13, v13, v14
    move/from16 v0, v13
    float-to-int v2, v0
    move/from16 v13, v2
    move/from16 v11, v13
    move/from16 v13, v11
    if-gez v13, :l_a1
    const/16 v13, 0x0
    goto/32 :l_ad
    :l_a1
    move/from16 v13, v11
    const/16 v14, 0x5
    move/from16 v0, v13
    move/from16 v1, v14
    if-lt v0, v1, :l_ab
    const/16 v13, 0x4
    goto/32 :l_ad
    :l_ab
    move/from16 v13, v11
    :l_ad
    sput v13, LX96Panel533;->pick:I
    move-object/from16 v13, v6
    const/16 v14, 0x3
    move-object/from16 v0, v13
    move/from16 v2, v14
    iput v2, v0, LX96Panel533;->hold:I
    move-object/from16 v13, v6
    invoke-virtual/range {v13 .. v13}, LX96Panel533;->invalidate()V
    const/16 v13, 0x1
    return v13
    :l_bb
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v14, v2
    const v15, 0x429c0000
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v16, v2
    mul-float v15, v15, v16
    sub-float v14, v14, v15
    cmpl-float v13, v13, v14
    if-lez v13, :l_cf
    const/16 v13, 0x1
    return v13
    :l_cf
    move-object/from16 v13, v6
    const/16 v14, 0x2
    move-object/from16 v0, v13
    move/from16 v2, v14
    iput v2, v0, LX96Panel533;->hold:I
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J
    move-result-wide v13
    move-wide/from16 v11, v13
    move-wide/from16 v13, v11
    move-object/from16 v15, v6
    move-object/from16 v0, v15
    iget-wide v2, v0, LX96Panel533;->tap:J
    move-wide/from16 v15, v2
    sub-long v13, v13, v15
    const-wide/16 v15, 0x12c
    cmp-long v13, v13, v15
    if-gez v13, :l_10e
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->tapX:F
    move/from16 v14, v2
    sub-float v13, v13, v14
    invoke-static/range {v13 .. v13}, Ljava/lang/Math;->abs(F)F
    move-result v13
    const v14, 0x41c00000
    move-object/from16 v15, v6
    move-object/from16 v0, v15
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v15, v2
    mul-float v14, v14, v15
    cmpg-float v13, v13, v14
    if-gez v13, :l_10e
    move-object/from16 v13, v6
    const-wide/16 v14, 0x0
    move-object/from16 v0, v13
    move-wide/from16 v2, v14
    iput-wide v2, v0, LX96Panel533;->tap:J
    move-object/from16 v13, v6
    const/16 v14, 0x4
    move-object/from16 v0, v13
    move/from16 v2, v14
    iput v2, v0, LX96Panel533;->hold:I
    move-object/from16 v13, v6
    const/16 v14, 0x0
    invoke-direct/range {v13 .. v14}, LX96Panel533;->put(I)V
    goto/32 :l_11e
    :l_10e
    move-object/from16 v13, v6
    move-wide/from16 v14, v11
    move-object/from16 v0, v13
    move-wide/from16 v2, v14
    iput-wide v2, v0, LX96Panel533;->tap:J
    move-object/from16 v13, v6
    move/from16 v14, v8
    move-object/from16 v0, v13
    move/from16 v2, v14
    iput v2, v0, LX96Panel533;->tapX:F
    move-object/from16 v13, v6
    move/from16 v14, v8
    invoke-direct/range {v13 .. v14}, LX96Panel533;->slide(F)V
    :l_11e
    goto/32 :l_1db
    :l_121
    move/from16 v13, v10
    const/16 v14, 0x2
    move/from16 v0, v13
    move/from16 v1, v14
    if-ne v0, v1, :l_151
    move-object/from16 v13, v6
    move-object/from16 v0, v13
    iget v2, v0, LX96Panel533;->hold:I
    move/from16 v13, v2
    const/16 v14, 0x2
    move/from16 v0, v13
    move/from16 v1, v14
    if-ne v0, v1, :l_1db
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->tapX:F
    move/from16 v14, v2
    sub-float v13, v13, v14
    invoke-static/range {v13 .. v13}, Ljava/lang/Math;->abs(F)F
    move-result v13
    const v14, 0x41400000
    move-object/from16 v15, v6
    move-object/from16 v0, v15
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v15, v2
    mul-float v14, v14, v15
    cmpl-float v13, v13, v14
    if-lez v13, :l_149
    move-object/from16 v13, v6
    const-wide/16 v14, 0x0
    move-object/from16 v0, v13
    move-wide/from16 v2, v14
    iput-wide v2, v0, LX96Panel533;->tap:J
    :l_149
    move-object/from16 v13, v6
    move/from16 v14, v8
    invoke-direct/range {v13 .. v14}, LX96Panel533;->slide(F)V
    goto/32 :l_1db
    :l_151
    move/from16 v13, v10
    const/16 v14, 0x1
    move/from16 v0, v13
    move/from16 v1, v14
    if-eq v0, v1, :l_15d
    move/from16 v13, v10
    const/16 v14, 0x3
    move/from16 v0, v13
    move/from16 v1, v14
    if-ne v0, v1, :l_1db
    :l_15d
    move-object/from16 v13, v6
    move-object/from16 v0, v13
    iget v2, v0, LX96Panel533;->hold:I
    move/from16 v13, v2
    const/16 v14, 0x1
    move/from16 v0, v13
    move/from16 v1, v14
    if-ne v0, v1, :l_1bf
    move/from16 v13, v10
    const/16 v14, 0x1
    move/from16 v0, v13
    move/from16 v1, v14
    if-ne v0, v1, :l_1bf
    move/from16 v13, v8
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v14, v2
    const v15, 0x42a80000
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v16, v2
    mul-float v15, v15, v16
    sub-float v14, v14, v15
    cmpl-float v13, v13, v14
    if-lez v13, :l_1bf
    move/from16 v13, v9
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v14, v2
    const v15, 0x42200000
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v16, v2
    mul-float v15, v15, v16
    add-float v14, v14, v15
    cmpl-float v13, v13, v14
    if-lez v13, :l_1bf
    const/16 v13, 0x0
    move/from16 v11, v13
    const/16 v13, 0x0
    move/from16 v12, v13
    :l_195
    move/from16 v13, v12
    const/16 v14, 0x5
    move/from16 v0, v13
    move/from16 v1, v14
    if-ge v0, v1, :l_1ac
    move/from16 v13, v11
    move/from16 v14, v12
    const/16 v15, 0x0
    invoke-static/range {v14 .. v15}, LX96Look533;->set(II)Z
    move-result v14
    or-int v13, v13, v14
    move/from16 v11, v13
    add-int/lit8 v12, v12, 0x1
    goto/32 :l_195
    :l_1ac
    move/from16 v13, v11
    if-eqz v13, :l_1bc
    move-object/from16 v13, v6
    invoke-direct/range {v13 .. v13}, LX96Panel533;->tick()V
    move-object/from16 v13, v6
    invoke-direct/range {v13 .. v13}, LX96Panel533;->redraw()V
    invoke-static {}, LX96Look533;->keep()V
    :l_1bc
    goto/32 :l_1d2
    :l_1bf
    move-object/from16 v13, v6
    move-object/from16 v0, v13
    iget v2, v0, LX96Panel533;->hold:I
    move/from16 v13, v2
    const/16 v14, 0x2
    move/from16 v0, v13
    move/from16 v1, v14
    if-eq v0, v1, :l_1cf
    move-object/from16 v13, v6
    move-object/from16 v0, v13
    iget v2, v0, LX96Panel533;->hold:I
    move/from16 v13, v2
    const/16 v14, 0x4
    move/from16 v0, v13
    move/from16 v1, v14
    if-ne v0, v1, :l_1d2
    :l_1cf
    invoke-static {}, LX96Look533;->keep()V
    :l_1d2
    move-object/from16 v13, v6
    const/16 v14, 0x0
    move-object/from16 v0, v13
    move/from16 v2, v14
    iput v2, v0, LX96Panel533;->hold:I
    move-object/from16 v13, v6
    invoke-virtual/range {v13 .. v13}, LX96Panel533;->invalidate()V
    :l_1db
    const/16 v13, 0x1
    return v13
.end method
.method private from()F
    .locals 11
    move-object/from16 v6, p0
    move-object/from16 v7, v6
    move-object/from16 v0, v7
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v7, v2
    const v8, 0x41d00000
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v9, v2
    mul-float v8, v8, v9
    add-float v7, v7, v8
    return v7
.end method
.method private to()F
    .locals 11
    move-object/from16 v6, p0
    move-object/from16 v7, v6
    move-object/from16 v0, v7
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v7, v2
    const v8, 0x42b80000
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v9, v2
    mul-float v8, v8, v9
    sub-float v7, v7, v8
    return v7
.end method
.method private slide(F)V
    .locals 13
    move-object/from16 v6, p0
    move/from16 v7, p1
    move/from16 v9, v7
    move-object/from16 v10, v6
    invoke-direct/range {v10 .. v10}, LX96Panel533;->from()F
    move-result v10
    sub-float v9, v9, v10
    move-object/from16 v10, v6
    invoke-direct/range {v10 .. v10}, LX96Panel533;->to()F
    move-result v10
    move-object/from16 v11, v6
    invoke-direct/range {v11 .. v11}, LX96Panel533;->from()F
    move-result v11
    sub-float v10, v10, v11
    div-float v9, v9, v10
    const v10, 0x40000000
    mul-float v9, v9, v10
    const v10, 0x3f800000
    sub-float v9, v9, v10
    const v10, 0x41a00000
    mul-float v9, v9, v10
    move/from16 v8, v9
    move-object/from16 v9, v6
    move/from16 v10, v8
    invoke-static/range {v10 .. v10}, Ljava/lang/Math;->abs(F)F
    move-result v10
    const v11, 0x3f800000
    cmpg-float v10, v10, v11
    if-gez v10, :l_27
    const/16 v10, 0x0
    goto/32 :l_2b
    :l_27
    move/from16 v10, v8
    invoke-static/range {v10 .. v10}, Ljava/lang/Math;->round(F)I
    move-result v10
    :l_2b
    invoke-direct/range {v9 .. v10}, LX96Panel533;->put(I)V
    return-void
.end method
.method private put(I)V
    .locals 11
    move-object/from16 v6, p0
    move/from16 v7, p1
    sget v8, LX96Panel533;->pick:I
    move/from16 v9, v7
    invoke-static/range {v8 .. v9}, LX96Look533;->set(II)Z
    move-result v8
    if-eqz v8, :l_22
    move/from16 v8, v7
    if-eqz v8, :l_1a
    move/from16 v8, v7
    const/16 v9, 0x14
    move/from16 v0, v8
    move/from16 v1, v9
    if-eq v0, v1, :l_1a
    move/from16 v8, v7
    const/16 v9, -0x14
    move/from16 v0, v8
    move/from16 v1, v9
    if-ne v0, v1, :l_1e
    :l_1a
    move-object/from16 v8, v6
    invoke-direct/range {v8 .. v8}, LX96Panel533;->tick()V
    :l_1e
    move-object/from16 v8, v6
    invoke-direct/range {v8 .. v8}, LX96Panel533;->redraw()V
    :l_22
    return-void
.end method
.method private tick()V
    .locals 10
    move-object/from16 v6, p0
    move-object/from16 v7, v6
    const/16 v8, 0x4
    invoke-virtual/range {v7 .. v8}, LX96Panel533;->performHapticFeedback(I)Z
    move-result v7
    return-void
.end method
.method private redraw()V
    .locals 9
    move-object/from16 v6, p0
    move-object/from16 v7, v6
    invoke-virtual/range {v7 .. v7}, LX96Panel533;->invalidate()V
    sget-object v7, LX96Panel533;->knob:LX96Panel533;
    if-eqz v7, :l_10
    sget-object v7, LX96Panel533;->knob:LX96Panel533;
    invoke-virtual/range {v7 .. v7}, LX96Panel533;->invalidate()V
    :l_10
    return-void
.end method
.method protected onDraw(Landroid/graphics/Canvas;)V
    .locals 11
    move-object/from16 v6, p0
    move-object/from16 v7, p1
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-boolean v2, v0, LX96Panel533;->big:Z
    move/from16 v8, v2
    if-nez v8, :l_f
    move-object/from16 v8, v6
    move-object/from16 v9, v7
    invoke-direct/range {v8 .. v9}, LX96Panel533;->button(Landroid/graphics/Canvas;)V
    goto/32 :l_20
    :l_f
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v8, v2
    move-object/from16 v9, v6
    move-object/from16 v0, v9
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v9, v2
    cmpl-float v8, v8, v9
    if-lez v8, :l_20
    move-object/from16 v8, v6
    move-object/from16 v9, v7
    invoke-direct/range {v8 .. v9}, LX96Panel533;->card(Landroid/graphics/Canvas;)V
    :l_20
    return-void
.end method
.method private fill(I)V
    .locals 11
    move-object/from16 v6, p0
    move/from16 v7, p1
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v8, v2
    sget-object v9, Landroid/graphics/Paint$Style;->FILL:Landroid/graphics/Paint$Style;
    invoke-virtual/range {v8 .. v9}, Landroid/graphics/Paint;->setStyle(Landroid/graphics/Paint$Style;)V
    move-object/from16 v8, v6
    move-object/from16 v0, v8
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v8, v2
    move/from16 v9, v7
    invoke-virtual/range {v8 .. v9}, Landroid/graphics/Paint;->setColor(I)V
    return-void
.end method
.method private box(Landroid/graphics/Canvas;FFFFFI)V
    .locals 20
    move-object/from16 v6, p0
    move-object/from16 v7, p1
    move/from16 v8, p2
    move/from16 v9, p3
    move/from16 v10, p4
    move/from16 v11, p5
    move/from16 v12, p6
    move/from16 v13, p7
    move-object/from16 v14, v6
    move/from16 v15, v13
    invoke-direct/range {v14 .. v15}, LX96Panel533;->fill(I)V
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget-object v2, v0, LX96Panel533;->q:Landroid/graphics/RectF;
    move-object/from16 v14, v2
    move/from16 v15, v8
    move/from16 v16, v9
    move/from16 v17, v10
    move/from16 v18, v11
    invoke-virtual/range {v14 .. v18}, Landroid/graphics/RectF;->set(FFFF)V
    move-object/from16 v14, v7
    move-object/from16 v15, v6
    move-object/from16 v0, v15
    iget-object v2, v0, LX96Panel533;->q:Landroid/graphics/RectF;
    move-object/from16 v15, v2
    move/from16 v16, v12
    move/from16 v17, v12
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v18, v2
    invoke-virtual/range {v14 .. v18}, Landroid/graphics/Canvas;->drawRoundRect(Landroid/graphics/RectF;FFLandroid/graphics/Paint;)V
    return-void
.end method
.method private write(Landroid/graphics/Canvas;Ljava/lang/String;FFFIZ)V
    .locals 20
    move-object/from16 v6, p0
    move-object/from16 v7, p1
    move-object/from16 v8, p2
    move/from16 v9, p3
    move/from16 v10, p4
    move/from16 v11, p5
    move/from16 v12, p6
    move/from16 v13, p7
    move-object/from16 v14, v6
    move/from16 v15, v12
    invoke-direct/range {v14 .. v15}, LX96Panel533;->fill(I)V
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v14, v2
    sget-object v15, Landroid/graphics/Paint$Align;->CENTER:Landroid/graphics/Paint$Align;
    invoke-virtual/range {v14 .. v15}, Landroid/graphics/Paint;->setTextAlign(Landroid/graphics/Paint$Align;)V
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v14, v2
    move/from16 v15, v13
    if-eqz v15, :l_1f
    sget-object v15, Landroid/graphics/Typeface;->DEFAULT_BOLD:Landroid/graphics/Typeface;
    goto/32 :l_22
    :l_1f
    sget-object v15, Landroid/graphics/Typeface;->DEFAULT:Landroid/graphics/Typeface;
    :l_22
    invoke-virtual/range {v14 .. v15}, Landroid/graphics/Paint;->setTypeface(Landroid/graphics/Typeface;)Landroid/graphics/Typeface;
    move-result-object v14
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v14, v2
    move/from16 v15, v11
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v16, v2
    mul-float v15, v15, v16
    invoke-virtual/range {v14 .. v15}, Landroid/graphics/Paint;->setTextSize(F)V
    move-object/from16 v14, v7
    move-object/from16 v15, v8
    move/from16 v16, v9
    move/from16 v17, v10
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v18, v2
    invoke-virtual/range {v14 .. v18}, Landroid/graphics/Canvas;->drawText(Ljava/lang/String;FFLandroid/graphics/Paint;)V
    return-void
.end method
.method private button(Landroid/graphics/Canvas;)V
    .locals 19
    move-object/from16 v6, p0
    move-object/from16 v7, p1
    move-object/from16 v12, v6
    invoke-virtual/range {v12 .. v12}, LX96Panel533;->getWidth()I
    move-result v12
    move/from16 v0, v12
    int-to-float v2, v0
    move/from16 v12, v2
    const v13, 0x40000000
    div-float v12, v12, v13
    move/from16 v8, v12
    const v12, 0x40f00000
    move-object/from16 v13, v6
    move-object/from16 v0, v13
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v13, v2
    mul-float v12, v12, v13
    move/from16 v9, v12
    sget-object v12, LX96Panel533;->card:LX96Panel533;
    if-eqz v12, :l_1b
    const/16 v12, 0x1
    goto/32 :l_1c
    :l_1b
    const/16 v12, 0x0
    :l_1c
    move/from16 v10, v12
    move-object/from16 v12, v6
    move/from16 v13, v10
    if-eqz v13, :l_2a
    const v13, -0x443a17
    goto/32 :l_2d
    :l_2a
    const v13, -0x3fcfd3d9
    :l_2d
    invoke-direct/range {v12 .. v13}, LX96Panel533;->fill(I)V
    move-object/from16 v12, v7
    move/from16 v13, v8
    move/from16 v14, v8
    const v15, 0x41900000
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v16, v2
    mul-float v15, v15, v16
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v16, v2
    invoke-virtual/range {v12 .. v16}, Landroid/graphics/Canvas;->drawCircle(FFFLandroid/graphics/Paint;)V
    move/from16 v12, v10
    if-eqz v12, :l_4d
    const v12, -0xddd9d1
    goto/32 :l_4e
    :l_4d
    const/16 v12, -0x1
    :l_4e
    move/from16 v11, v12
    move-object/from16 v12, v6
    move/from16 v13, v11
    invoke-direct/range {v12 .. v13}, LX96Panel533;->fill(I)V
    move-object/from16 v12, v6
    move-object/from16 v0, v12
    iget-object v2, v0, LX96Panel533;->q:Landroid/graphics/RectF;
    move-object/from16 v12, v2
    move/from16 v13, v8
    move/from16 v14, v9
    sub-float v13, v13, v14
    move/from16 v14, v8
    move/from16 v15, v9
    sub-float v14, v14, v15
    move/from16 v15, v8
    move/from16 v16, v9
    add-float v15, v15, v16
    move/from16 v16, v8
    move/from16 v17, v9
    add-float v16, v16, v17
    invoke-virtual/range {v12 .. v16}, Landroid/graphics/RectF;->set(FFFF)V
    move-object/from16 v12, v7
    move-object/from16 v13, v6
    move-object/from16 v0, v13
    iget-object v2, v0, LX96Panel533;->q:Landroid/graphics/RectF;
    move-object/from16 v13, v2
    const v14, 0x42b40000
    const v15, 0x43340000
    const/16 v16, 0x1
    move-object/from16 v17, v6
    move-object/from16 v0, v17
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v17, v2
    invoke-virtual/range {v12 .. v17}, Landroid/graphics/Canvas;->drawArc(Landroid/graphics/RectF;FFZLandroid/graphics/Paint;)V
    move-object/from16 v12, v6
    move-object/from16 v0, v12
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v12, v2
    sget-object v13, Landroid/graphics/Paint$Style;->STROKE:Landroid/graphics/Paint$Style;
    invoke-virtual/range {v12 .. v13}, Landroid/graphics/Paint;->setStyle(Landroid/graphics/Paint$Style;)V
    move-object/from16 v12, v6
    move-object/from16 v0, v12
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v12, v2
    const v13, 0x3fcccccd
    move-object/from16 v14, v6
    move-object/from16 v0, v14
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v14, v2
    mul-float v13, v13, v14
    invoke-virtual/range {v12 .. v13}, Landroid/graphics/Paint;->setStrokeWidth(F)V
    move-object/from16 v12, v7
    move/from16 v13, v8
    move/from16 v14, v8
    move/from16 v15, v9
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v16, v2
    invoke-virtual/range {v12 .. v16}, Landroid/graphics/Canvas;->drawCircle(FFFLandroid/graphics/Paint;)V
    invoke-static {}, LX96Look533;->on()Z
    move-result v12
    if-eqz v12, :l_dc
    move-object/from16 v12, v6
    move/from16 v13, v10
    if-eqz v13, :l_b2
    const v13, -0xddd9d1
    goto/32 :l_b5
    :l_b2
    const v13, -0x443a17
    :l_b5
    invoke-direct/range {v12 .. v13}, LX96Panel533;->fill(I)V
    move-object/from16 v12, v7
    move/from16 v13, v8
    const v14, 0x41380000
    move-object/from16 v15, v6
    move-object/from16 v0, v15
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v15, v2
    mul-float v14, v14, v15
    add-float v13, v13, v14
    move/from16 v14, v8
    const v15, 0x41380000
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v16, v2
    mul-float v15, v15, v16
    sub-float v14, v14, v15
    const v15, 0x40800000
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v16, v2
    mul-float v15, v15, v16
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v16, v2
    invoke-virtual/range {v12 .. v16}, Landroid/graphics/Canvas;->drawCircle(FFFLandroid/graphics/Paint;)V
    :l_dc
    return-void
.end method
.method private card(Landroid/graphics/Canvas;)V
    .locals 26
    move-object/from16 v6, p0
    move-object/from16 v7, p1
    invoke-static {}, LX96Look533;->get()[I
    move-result-object v16
    move-object/from16 v8, v16
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->hide:F
    move/from16 v16, v2
    move-object/from16 v17, v6
    invoke-virtual/range {v17 .. v17}, LX96Panel533;->getHeight()I
    move-result v17
    move/from16 v0, v17
    int-to-float v2, v0
    move/from16 v17, v2
    cmpg-float v16, v16, v17
    if-gez v16, :l_2f
    move-object/from16 v16, v6
    const v17, -0x1000000
    invoke-direct/range {v16 .. v17}, LX96Panel533;->fill(I)V
    move-object/from16 v16, v7
    const/16 v17, 0x0
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->hide:F
    move/from16 v18, v2
    move-object/from16 v19, v6
    invoke-virtual/range {v19 .. v19}, LX96Panel533;->getWidth()I
    move-result v19
    move/from16 v0, v19
    int-to-float v2, v0
    move/from16 v19, v2
    move-object/from16 v20, v6
    invoke-virtual/range {v20 .. v20}, LX96Panel533;->getHeight()I
    move-result v20
    move/from16 v0, v20
    int-to-float v2, v0
    move/from16 v20, v2
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v21, v2
    invoke-virtual/range {v16 .. v21}, Landroid/graphics/Canvas;->drawRect(FFFFLandroid/graphics/Paint;)V
    :l_2f
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v18, v2
    move-object/from16 v19, v6
    move-object/from16 v0, v19
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v19, v2
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v20, v2
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v21, v2
    const v22, 0x42d00000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    add-float v21, v21, v22
    const v22, 0x41a00000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    move-object/from16 v23, v6
    invoke-virtual/range {v23 .. v23}, LX96Panel533;->getWidth()I
    move-result v23
    move-object/from16 v24, v6
    invoke-virtual/range {v24 .. v24}, LX96Panel533;->getHeight()I
    move-result v24
    move/from16 v0, v23
    move/from16 v1, v24
    if-le v0, v1, :l_63
    const v23, -0x2fe4e4e3
    goto/32 :l_66
    :l_63
    const v23, -0xe4e4e3
    :l_66
    invoke-direct/range {v16 .. v23}, LX96Panel533;->box(Landroid/graphics/Canvas;FFFFFI)V
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v16, v2
    move-object/from16 v17, v6
    move-object/from16 v0, v17
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v17, v2
    sub-float v16, v16, v17
    const v17, 0x41000000
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v18, v2
    mul-float v17, v17, v18
    sub-float v16, v16, v17
    const v17, 0x40a00000
    div-float v16, v16, v17
    move/from16 v9, v16
    const/16 v16, 0x0
    move/from16 v10, v16
    :l_83
    move/from16 v16, v10
    const/16 v17, 0x5
    move/from16 v0, v16
    move/from16 v1, v17
    if-ge v0, v1, :l_160
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->x0:F
    move/from16 v16, v2
    const v17, 0x40800000
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v18, v2
    mul-float v17, v17, v18
    add-float v16, v16, v17
    move/from16 v17, v10
    move/from16 v0, v17
    int-to-float v2, v0
    move/from16 v17, v2
    move/from16 v18, v9
    mul-float v17, v17, v18
    add-float v16, v16, v17
    move/from16 v11, v16
    move/from16 v16, v11
    move/from16 v17, v9
    const v18, 0x40000000
    div-float v17, v17, v18
    add-float v16, v16, v17
    move/from16 v12, v16
    move/from16 v16, v10
    sget v17, LX96Panel533;->pick:I
    move/from16 v0, v16
    move/from16 v1, v17
    if-ne v0, v1, :l_b2
    const/16 v16, 0x1
    goto/32 :l_b3
    :l_b2
    const/16 v16, 0x0
    :l_b3
    move/from16 v13, v16
    move/from16 v16, v13
    if-eqz v16, :l_f8
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    move/from16 v18, v11
    const v19, 0x3f800000
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v20, v2
    mul-float v19, v19, v20
    add-float v18, v18, v19
    move-object/from16 v19, v6
    move-object/from16 v0, v19
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v19, v2
    const v20, 0x40800000
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v21, v2
    mul-float v20, v20, v21
    add-float v19, v19, v20
    move/from16 v20, v11
    move/from16 v21, v9
    add-float v20, v20, v21
    const v21, 0x3f800000
    move-object/from16 v22, v6
    move-object/from16 v0, v22
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v22, v2
    mul-float v21, v21, v22
    sub-float v20, v20, v21
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v21, v2
    const v22, 0x42480000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    add-float v21, v21, v22
    const v22, 0x41800000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    const v23, -0xcbc9c3
    invoke-direct/range {v16 .. v23}, LX96Panel533;->box(Landroid/graphics/Canvas;FFFFFI)V
    :l_f8
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    sget-object v18, LX96Look533;->NAME:[Ljava/lang/String;
    move/from16 v19, v10
    aget-object v18, v18, v19
    move/from16 v19, v12
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v20, v2
    const v21, 0x41a80000
    move-object/from16 v22, v6
    move-object/from16 v0, v22
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v22, v2
    mul-float v21, v21, v22
    add-float v20, v20, v21
    const v21, 0x41400000
    move/from16 v22, v13
    if-eqz v22, :l_11b
    const/16 v22, -0x1
    goto/32 :l_11e
    :l_11b
    const v22, -0x565653
    :l_11e
    const/16 v23, 0x0
    invoke-direct/range {v16 .. v23}, LX96Panel533;->write(Landroid/graphics/Canvas;Ljava/lang/String;FFFIZ)V
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    move-object/from16 v18, v8
    move/from16 v19, v10
    aget v18, v18, v19
    invoke-static/range {v18 .. v18}, LX96Look533;->num(I)Ljava/lang/String;
    move-result-object v18
    move/from16 v19, v12
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v20, v2
    const v21, 0x42200000
    move-object/from16 v22, v6
    move-object/from16 v0, v22
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v22, v2
    mul-float v21, v21, v22
    add-float v20, v20, v21
    const v21, 0x41700000
    move-object/from16 v22, v8
    move/from16 v23, v10
    aget v22, v22, v23
    if-eqz v22, :l_14a
    const v22, -0x443a17
    goto/32 :l_156
    :l_14a
    move/from16 v22, v13
    if-eqz v22, :l_153
    const/16 v22, -0x1
    goto/32 :l_156
    :l_153
    const v22, -0x565653
    :l_156
    const/16 v23, 0x1
    invoke-direct/range {v16 .. v23}, LX96Panel533;->write(Landroid/graphics/Canvas;Ljava/lang/String;FFFIZ)V
    add-int/lit8 v10, v10, 0x1
    goto/32 :l_83
    :l_160
    move-object/from16 v16, v6
    move-object/from16 v0, v16
    iget v2, v0, LX96Panel533;->top:F
    move/from16 v16, v2
    const v17, 0x429a0000
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v18, v2
    mul-float v17, v17, v18
    add-float v16, v16, v17
    move/from16 v10, v16
    move-object/from16 v16, v6
    invoke-direct/range {v16 .. v16}, LX96Panel533;->from()F
    move-result v16
    move/from16 v11, v16
    move-object/from16 v16, v6
    invoke-direct/range {v16 .. v16}, LX96Panel533;->to()F
    move-result v16
    move/from16 v12, v16
    move/from16 v16, v11
    move/from16 v17, v12
    add-float v16, v16, v17
    const v17, 0x40000000
    div-float v16, v16, v17
    move/from16 v13, v16
    move/from16 v16, v13
    move/from16 v17, v12
    move/from16 v18, v11
    sub-float v17, v17, v18
    const v18, 0x40000000
    div-float v17, v17, v18
    move-object/from16 v18, v8
    sget v19, LX96Panel533;->pick:I
    aget v18, v18, v19
    move/from16 v0, v18
    int-to-float v2, v0
    move/from16 v18, v2
    mul-float v17, v17, v18
    const v18, 0x41a00000
    div-float v17, v17, v18
    add-float v16, v16, v17
    move/from16 v14, v16
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    move/from16 v18, v11
    move/from16 v19, v10
    const v20, 0x40000000
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v21, v2
    mul-float v20, v20, v21
    sub-float v19, v19, v20
    move/from16 v20, v12
    move/from16 v21, v10
    const v22, 0x40000000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    add-float v21, v21, v22
    const v22, 0x40000000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    const v23, -0xb5b4b0
    invoke-direct/range {v16 .. v23}, LX96Panel533;->box(Landroid/graphics/Canvas;FFFFFI)V
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    move/from16 v18, v13
    const v19, 0x3f800000
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v20, v2
    mul-float v19, v19, v20
    sub-float v18, v18, v19
    move/from16 v19, v10
    const v20, 0x40c00000
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v21, v2
    mul-float v20, v20, v21
    sub-float v19, v19, v20
    move/from16 v20, v13
    const v21, 0x3f800000
    move-object/from16 v22, v6
    move-object/from16 v0, v22
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v22, v2
    mul-float v21, v21, v22
    add-float v20, v20, v21
    move/from16 v21, v10
    const v22, 0x40c00000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    add-float v21, v21, v22
    const v22, 0x3f800000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    const v23, -0x757470
    invoke-direct/range {v16 .. v23}, LX96Panel533;->box(Landroid/graphics/Canvas;FFFFFI)V
    move-object/from16 v16, v8
    sget v17, LX96Panel533;->pick:I
    aget v16, v16, v17
    if-eqz v16, :l_22b
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    move/from16 v18, v14
    move/from16 v19, v13
    invoke-static/range {v18 .. v19}, Ljava/lang/Math;->min(FF)F
    move-result v18
    move/from16 v19, v10
    const v20, 0x40000000
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v21, v2
    mul-float v20, v20, v21
    sub-float v19, v19, v20
    move/from16 v20, v14
    move/from16 v21, v13
    invoke-static/range {v20 .. v21}, Ljava/lang/Math;->max(FF)F
    move-result v20
    move/from16 v21, v10
    const v22, 0x40000000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    add-float v21, v21, v22
    const v22, 0x40000000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    const v23, -0x443a17
    invoke-direct/range {v16 .. v23}, LX96Panel533;->box(Landroid/graphics/Canvas;FFFFFI)V
    :l_22b
    move-object/from16 v16, v6
    const v17, -0x443a17
    invoke-direct/range {v16 .. v17}, LX96Panel533;->fill(I)V
    move-object/from16 v16, v7
    move/from16 v17, v14
    move/from16 v18, v10
    move-object/from16 v19, v6
    move-object/from16 v0, v19
    iget v2, v0, LX96Panel533;->hold:I
    move/from16 v19, v2
    const/16 v20, 0x2
    move/from16 v0, v19
    move/from16 v1, v20
    if-ne v0, v1, :l_245
    const v19, 0x41400000
    goto/32 :l_248
    :l_245
    const v19, 0x41180000
    :l_248
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v20, v2
    mul-float v19, v19, v20
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget-object v2, v0, LX96Panel533;->p:Landroid/graphics/Paint;
    move-object/from16 v20, v2
    invoke-virtual/range {v16 .. v20}, Landroid/graphics/Canvas;->drawCircle(FFFLandroid/graphics/Paint;)V
    invoke-static {}, LX96Look533;->on()Z
    move-result v16
    move/from16 v15, v16
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    move-object/from16 v18, v6
    move-object/from16 v0, v18
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v18, v2
    const v19, 0x42900000
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v20, v2
    mul-float v19, v19, v20
    sub-float v18, v18, v19
    move/from16 v19, v10
    const v20, 0x41700000
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v21, v2
    mul-float v20, v20, v21
    sub-float v19, v19, v20
    move-object/from16 v20, v6
    move-object/from16 v0, v20
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v20, v2
    const v21, 0x41400000
    move-object/from16 v22, v6
    move-object/from16 v0, v22
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v22, v2
    mul-float v21, v21, v22
    sub-float v20, v20, v21
    move/from16 v21, v10
    const v22, 0x41700000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    add-float v21, v21, v22
    const v22, 0x41700000
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v23, v2
    mul-float v22, v22, v23
    move-object/from16 v23, v6
    move-object/from16 v0, v23
    iget v2, v0, LX96Panel533;->hold:I
    move/from16 v23, v2
    const/16 v24, 0x1
    move/from16 v0, v23
    move/from16 v1, v24
    if-ne v0, v1, :l_2a1
    const v23, -0xb5b4b0
    goto/32 :l_2a4
    :l_2a1
    const v23, -0xd4d3cf
    :l_2a4
    invoke-direct/range {v16 .. v23}, LX96Panel533;->box(Landroid/graphics/Canvas;FFFFFI)V
    move-object/from16 v16, v6
    move-object/from16 v17, v7
    const-string v18, "Reset"
    move-object/from16 v19, v6
    move-object/from16 v0, v19
    iget v2, v0, LX96Panel533;->x1:F
    move/from16 v19, v2
    const v20, 0x42280000
    move-object/from16 v21, v6
    move-object/from16 v0, v21
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v21, v2
    mul-float v20, v20, v21
    sub-float v19, v19, v20
    move/from16 v20, v10
    const v21, 0x40900000
    move-object/from16 v22, v6
    move-object/from16 v0, v22
    iget v2, v0, LX96Panel533;->d:F
    move/from16 v22, v2
    mul-float v21, v21, v22
    add-float v20, v20, v21
    const v21, 0x41500000
    move/from16 v22, v15
    if-eqz v22, :l_2d0
    const/16 v22, -0x1
    goto/32 :l_2d3
    :l_2d0
    const v22, -0x93928e
    :l_2d3
    const/16 v23, 0x0
    invoke-direct/range {v16 .. v23}, LX96Panel533;->write(Landroid/graphics/Canvas;Ljava/lang/String;FFFIZ)V
    return-void
.end method

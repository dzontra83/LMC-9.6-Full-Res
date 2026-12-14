# X96_365 / X9U_006: toast "Captured - you can move the phone" when GCam has taken every 50 MP frame it needs.
# exec()'d by build365.py and build_x9u_006.py after their own setup (d, p, A, M, T, S, oldfields, ops, MGET, MPUT,
# GETP, IVO, NRI, TINT, LG in scope). Need = X96PSZ (GCam's payload plan) in HDR+ Enhanced, else LMC ZSL frames + 2
# (cap 28): the numbers 358 logs as "GCam needs N". next150 counts successful takes per shot (generation); at the last
# one it posts a fresh Lacquire; (ae309View null) to the main looper with Handler.postDelayed(r, 0) by reflection, as
# the X96_310 AE guard posts itself. acquire.run() shows the toast only for that case (ae309View null + marker set).
# Off: Download/x96_donetoast365_off.txt.
TOFF, TG, TN, TK = 'x96_donetoast365_off.txt', 'X96T365G', 'X96T365N', 'X96TOAST365'
TMSG = 'Captured - you can move the phone'
TLOG = 'X96_365 all frames GCam needs are in: done toast posted'
TOAST_STRS = [TOFF, TG, TN, TK, TMSG, TLOG]


def toast_apply():
    def F(c, n):
        r = [i for i, (cc, t, nn) in enumerate(oldfields) if d.types[cc] == c and nn == n]; assert len(r) == 1, (c, n); return r[0]
    NEXT, RUN, SPARE = M('Lacquire;', 'next150'), M('Lacquire;', 'run'), M('Lacquire;', 'spare264')
    on, orr = ops(NEXT), ops(RUN)
    assert on[125] == [0x1071, SPARE, 2] and on[128] == [0x0111] and on[63][1] == M('Lacquire;', 'take150')
    assert orr[0] == [0xf154, F('Lacquire;', 'ae309View')] and orr[2][0] == 0x0138
    FLAG, HE, ZSL = M('Lacquire;', 'flag154'), M('Lacquire;', 'he'), M('Lmod/add;', 'setZSLFrames')
    LONGV, LVO = M('Ljava/lang/Long;', 'longValue'), M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
    HINIT, MAINL, GCLS = M('Landroid/os/Handler;', '<init>', '(Landroid/os/Looper;)V'), M('Landroid/os/Looper;', 'getMainLooper'), M('Ljava/lang/Object;', 'getClass')
    GMETH, MINV = M('Ljava/lang/Class;', 'getMethod'), M('Ljava/lang/reflect/Method;', 'invoke')
    AINIT, APP = M('Lacquire;', '<init>', '()V'), M('Landroid/app/ActivityThread;', 'currentApplication')
    MKT, SHOW, MREM = M('Landroid/widget/Toast;', 'makeText'), M('Landroid/widget/Toast;', 'show'), M('Ljava/util/Map;', 'remove')
    LTYPE, AEV = F('Ljava/lang/Long;', 'TYPE'), F('Lacquire;', 'ae309View')
    TACQ, THND, TLNG, TSTR = T('Lacquire;'), T('Landroid/os/Handler;'), T('Ljava/lang/Long;'), T('Ljava/lang/String;')
    TRUN, TCLSA, TOBJA = T('Ljava/lang/Runnable;'), T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;')

    # ---- next150, before spare264(v2): v0 = properties, v1 = the 50 MP frame, v2 = generation (both kept); v3..v9 free
    b = A()
    b.cs(3, TOFF); b.inv(0x71, FLAG, 3); b.mr(3); b.ifz(3, 'out', 0x39)
    b.c(5, 0)
    b.cs(3, TG); b.inv(0x72, MGET, 0, 3); b.mr(4, 2); b.if2(0x33, 4, 2, 'new')                      # other shot: count from 0
    b.cs(3, TN); b.inv(0x72, MGET, 0, 3); b.mr(4, 2); b.ifz(4, 'count'); b.cast(4, TINT); b.inv(0x6e, NRI, 4); b.mr(5)
    b.go('count')
    b.label('new'); b.inv(0x72, MPUT, 0, 3, 2)
    b.label('count')
    b.e(0xd8 | 5 << 8, 5 | 1 << 8); b.cs(3, TN); b.inv(0x71, IVO, 5); b.mr(4, 2); b.inv(0x72, MPUT, 0, 3, 4)
    b.inv(0x71, HE); b.mr(6); b.ifz(6, 'zsl')
    b.cs(3, 'X96PSZ'); b.inv(0x72, MGET, 0, 3); b.mr(4, 2); b.iof(6, 4, TLNG); b.ifz(6, 'out')
    b.cast(4, TLNG); b.inv(0x6e, LONGV, 4); b.mr(6, 1); b.e(0x84 | 6 << 8 | 6 << 12)              # long-to-int v6, v6
    b.go('cmp')
    b.label('zsl'); b.inv(0x71, ZSL); b.mr(6); b.ifz(6, 'out', 0x3d); b.e(0xd8 | 6 << 8, 6 | 2 << 8)
    b.c(7, 28); b.if2(0x37, 6, 7, 'cmp'); b.c(6, 28)                                                # cap 28
    b.label('cmp'); b.if2(0x33, 5, 6, 'out')                                                        # not the last one
    b.cs(3, TK); b.cs(4, TMSG); b.inv(0x72, MPUT, 0, 3, 4)
    b.e(0x22 | 4 << 8, TACQ); b.inv(0x70, AINIT, 4)                                                 # v4 = runnable
    b.e(0x22 | 5 << 8, THND); b.inv(0x71, MAINL); b.mr(6, 2); b.inv(0x70, HINIT, 5, 6)              # v5 = main handler
    b.inv(0x6e, GCLS, 5); b.mr(6, 2); b.cs(7, 'postDelayed')
    b.c(9, 2); b.e(0x23 | 8 << 8 | 9 << 12, TCLSA)
    b.e(0x1c | 9 << 8, TRUN); b.c(3, 0); b.e(0x4d | 9 << 8, 8 | 3 << 8)
    b.e(0x62 | 9 << 8, LTYPE); b.c(3, 1); b.e(0x4d | 9 << 8, 8 | 3 << 8)
    b.inv(0x6e, GMETH, 6, 7, 8); b.mr(6, 2)                                                         # v6 = postDelayed
    b.c(9, 2); b.e(0x23 | 8 << 8 | 9 << 12, TOBJA); b.c(3, 0); b.e(0x4d | 4 << 8, 8 | 3 << 8)
    b.e(0x16 | 3 << 8, 0); b.inv(0x71, LVO, 3, 4); b.mr(9, 2); b.c(3, 1); b.e(0x4d | 9 << 8, 8 | 3 << 8)
    b.inv(0x6e, MINV, 6, 5, 8)
    b.cs(3, TLOG); b.inv(0x71, LG, 3)
    b.label('out')
    p.IN[NEXT] = {125: b}; p.OUTS[NEXT] = 3

    # ---- acquire.run(): a fresh instance (ae309View null) with the marker set shows the toast on the main thread
    r = A()
    r.e(0x54 | 1 << 8 | 15 << 12, AEV); r.ifz(1, 'orig', 0x39)
    r.inv(0x71, GETP); r.mr(0, 2); r.cs(2, TK); r.inv(0x72, MREM, 0, 2); r.mr(3, 2); r.ifz(3, 'orig')
    r.cast(3, TSTR); r.inv(0x71, APP); r.mr(4, 2); r.c(5, 1)                                         # LENGTH_LONG
    r.inv(0x71, MKT, 4, 3, 5); r.mr(6, 2); r.inv(0x6e, SHOW, 6); r.e(0x0e)
    r.label('orig')
    p.IN[RUN] = {0: r}
    return {NEXT, RUN}

// Entry from N.f at 0x17058. Preserve x8,x9 and callee-saved registers.
// w11 RNG seed, w14 multiplier, w15 increment, x19 output, x12 ip[4], x10 row=0, x13=6144.
// Four successive affine LCG steps, modulo 2^32.
.text
.p2align 2
.global pedestal171
pedestal171:
    mov w0, #0x660d
    movk w0, #0x19, lsl #16
    dup v2.4s, w0
    mov w0, #0x5ca9
    movk w0, #0x1738, lsl #16
    ins v2.s[1], w0
    mov w0, #0x0a95
    movk w0, #0xaf49, lsl #16
    ins v2.s[2], w0
    mov w0, #0xe791
    movk w0, #0x0979, lsl #16
    ins v2.s[3], w0
    dup v3.4s, w15
    mov w0, #0x2932
    movk w0, #0x4750, lsl #16
    ins v3.s[1], w0
    mov w0, #0xf6e9
    movk w0, #0xd1cc, lsl #16
    ins v3.s[2], w0
    mov w0, #0x5334
    movk w0, #0xaaf9, lsl #16
    ins v3.s[3], w0
.Lrow:
    and x0, x10, #1
    add x0, x12, x0, lsl #3
    ldp w4, w5, [x0]
    orr w0, w4, w5
    cbz w0, .Lnextrow
    mov x7, x19
    add x6, x19, #4, lsl #12
    cbz w4, .Lmixed
    cbz w5, .Lmixed
    dup v4.4s, w4
    ins v4.s[1], w5
    ins v4.s[3], w5
.Lfast:
    ldr d0, [x7]
    umaxv h1, v0.4h
    umov w0, v1.h[0]
    cmp w0, #1023
    b.hs .Lclip
    dup v16.4s, w11
    mul v16.4s, v16.4s, v2.4s
    add v16.4s, v16.4s, v3.4s
    umov w11, v16.s[3]
    ushr v16.4s, v16.4s, #16
    add v16.4s, v16.4s, v4.4s
    ushr v16.4s, v16.4s, #16
    xtn v16.4h, v16.4s
    uqsub v0.4h, v0.4h, v16.4h
    str d0, [x7], #8
.Lfastnext:
    cmp x7, x6
    b.ne .Lfast
    b .Lnextrow
.Lclip:
    // Same scalar ordering for four samples, including clipped-sample RNG skips.
    mov w3, #0
.Lcliploop:
    tst w3, #1
    csel w0, w4, w5, eq
    ldrh w1, [x7]
    cmp w1, #1023
    b.hs .Lclipskip
    madd w11, w11, w14, w15
    add w0, w0, w11, lsr #16
    sub w0, w1, w0, asr #16
    bic w0, w0, w0, asr #31
    strh w0, [x7]
.Lclipskip:
    add x7, x7, #2
    add w3, w3, #1
    cmp w3, #4
    b.ne .Lcliploop
    b .Lfastnext
.Lmixed:
    // Scalar row if one parity has zero correction. Skip exactly as original.
    mov w3, #0
.Lmixloop:
    tst w3, #1
    csel w0, w4, w5, eq
    cbz w0, .Lmixskip
    ldrh w1, [x7]
    cmp w1, #1023
    b.hs .Lmixskip
    madd w11, w11, w14, w15
    add w0, w0, w11, lsr #16
    sub w0, w1, w0, asr #16
    bic w0, w0, w0, asr #31
    strh w0, [x7]
.Lmixskip:
    add x7, x7, #2
    add w3, w3, #1
    cmp x7, x6
    b.ne .Lmixloop
.Lnextrow:
    add x10, x10, #1
    add x19, x19, #4, lsl #12
    cmp x10, x13
    b.ne .Lrow
    // VA 0x1687c + this instruction's offset -> 0x170c0.
    b . + (0x170c0 - 0x1687c) - (. - pedestal171)

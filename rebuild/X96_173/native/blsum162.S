// Replace scalar 64-pixel row sum, exact unsigned 16-bit sums per CFA parity.
// Entry x4 = tile-row midpoint, x3 = twice row index, x0 = four int64 accumulators.
.text
.p2align 2
.global blsum162
blsum162:
.Lrow:
    sub x7, x4, #64
    movi v4.4s, #0
    movi v5.4s, #0
.rept 4
    ld2 {v2.8h, v3.8h}, [x7], #32
    uadalp v4.4s, v2.8h
    uadalp v5.4s, v3.8h
.endr
    addv s4, v4.4s
    addv s5, v5.4s
    umov w20, v4.s[0]
    umov w21, v5.s[0]
    and w6, w3, #2
    lsl x5, x6, #3
    add x6, x5, #8
    ldr x7, [x0, x5]
    ldr x22, [x0, x6]
    add x7, x7, x20
    add x22, x22, x21
    str x7, [x0, x5]
    str x22, [x0, x6]
    add x3, x3, #2
    add x4, x4, #4, lsl #12
    cmp x3, #128
    b.ne .Lrow
    b .Lexit
    .fill (0x230-(.-blsum162))/4,4,0xd503201f
.Lexit:

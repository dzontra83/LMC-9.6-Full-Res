// Virtual base 0x169e0. All tile values are finite, nonnegative float sums.
// v0/v1/v2 accumulators and x10/x11/x12/x13/x14/x15/x16 untouched.
.text
.p2align 2
min172:
    mov x0, xzr
    lsr x17, x12, #2
    dup v4.4s, w16
    cbz x17, .Ltail
.Lvec:
    ldr q3, [x11, x0, lsl #4]
    fmin v4.4s, v4.4s, v3.4s
    add x0, x0, #1
    cmp x0, x17
    b.ne .Lvec
.Ltail:
    fminv s4, v4.4s
    lsl x0, x0, #2
.Ltailcheck:
    cmp x0, x12
    b.eq .Lfind
    ldr s3, [x11, x0, lsl #2]
    fmin s4, s4, s3
    add x0, x0, #1
    b .Ltailcheck
.Lend:
.org 0x120
.Lentry:
    b min172
.Lfind:
    mov w17, wzr
.Lscan:
    ldr s3, [x11, w17, sxtw #2]
    fcmp s3, s4
    b.eq .Ldone
    add w17, w17, #1
    cmp x17, x12
    b.lo .Lscan
    mov w17, wzr
.Ldone:
    b . + (0x16ac8 - 0x169e0) - (. - min172)

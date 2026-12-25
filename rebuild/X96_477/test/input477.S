// X96_477: replaces the per-pixel loop of GCam's CreateBayerInput (16-bit raw) and the upload after it, 0x34a7a88 .. 0x34a7b78 in libgcastartup.so 9.6. As 476, but the wait for the graphics
// chip comes after the upload of the frame, so the chip works on the last three frames meanwhile.
// In: x19 = raw view (+8 first pixel, +0x18 width, +0x20 step x, +0x30 height, +0x38 step y, all in pixels), x20 = texture, x27 = number of the frame (the caller's).
// x21-x26 are saved by the function and free here; [sp+0x20] = buffer to free or 0; [sp+0x28] is not read any more.
        .text
        .globl input477
input477:
        str     xzr, [sp, #0x20]
        ldr     x21, [x19, #8]
        ldp     x22, x24, [x19, #0x18]
        ldp     x23, x25, [x19, #0x30]
        cmp     x24, #1
        ccmp    x25, x22, #0, eq
        b.eq    up                                      // rows without gaps: upload straight from the frame, as GCam does with 10-bit raw
        mul     x0, x22, x23
        lsl     x0, x0, #1
        bl      input477 + (0x5faed04 - 0x34a7a88)      // operator new
        str     x0, [sp, #0x20]
row:    mov     x1, x21
        mov     x2, x22
        cmp     x24, #1
        b.ne    one
wide:   subs    x3, x2, #32
        b.lt    one
        ldp     q0, q1, [x1], #32
        ldp     q2, q3, [x1], #32
        stp     q0, q1, [x0], #32
        stp     q2, q3, [x0], #32
        mov     x2, x3
        b       wide
one:    cbz     x2, next
        ldrh    w4, [x1]
        add     x1, x1, x24, lsl #1
        strh    w4, [x0], #2
        sub     x2, x2, #1
        b       one
next:   add     x21, x21, x25, lsl #1
        subs    x23, x23, #1
        b.gt    row
        ldr     x21, [sp, #0x20]
up:     mov     x0, x20
        mov     x1, x21
        bl      input477 + (0x387f468 - 0x34a7a88)      // GCam's upload
        tst     x27, #3
        b.ne    0f
        bl      input477 + (0x5fb8860 - 0x34a7a88)      // glFinish at every 4th frame: at most 5 textures of 100 MB are in use
0:      ldr     x0, [sp, #0x20]
        cbz     x0, done + (0x34a7d58 - 0x34a7b78)      // as in the original: nothing to free
        b       done + (0x34a7d54 - 0x34a7b78)          // free the buffer
        .rept   (0xf0 - (. - input477)) / 4
        nop
        .endr
done:

.text
.macro imp name,slot
.global \name
.hidden \name
\name:
 adrp x16, \slot
 ldr x16, [x16, :lo12:\slot]
 br x16
.endm
imp api_iter, got_iter
imp api_open, got_open
imp api_close, got_close
.macro tramp name,word,next
.global \name
.hidden \name
\name:
 .inst \word
 b \next
.endm
tramp old_s,0x53010448,orig_s_next
tramp old_w,0xa9be7bfd,orig_w_next
tramp old_t,0x2a0303e1,orig_t_next
tramp old_er,0xd10683ff,orig_er_next
tramp old_nr,0xfc160fee,orig_nr_next

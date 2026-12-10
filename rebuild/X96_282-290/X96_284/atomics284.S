// AArch64 LSE atomics: compiler-rt outline-atomics ABI. Vivo X300U ARMv9 target.
.arch armv8.1-a+lse
.text
.p2align 4
.global x284_atomic_slots
x284_atomic_slots:
 casal x0,x1,[x2]
 ret
 nop
 nop
 ldaddal w0,w0,[x1]
 ret
 nop
 nop
 casal w0,w1,[x2]
 ret
 nop
 nop
 swpab w0,w0,[x1]
 ret
 nop
 nop
 swpal w0,w0,[x1]
 ret
 nop
 nop
 swpa w0,w0,[x1]
 ret
 nop
 nop
 ldaddal x0,x0,[x1]
 ret
 nop
 nop

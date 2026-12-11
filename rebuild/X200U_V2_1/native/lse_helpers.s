// Exact LSE (ARMv8.1) bodies of the outline-atomics helpers libtbin.so imports (SM8750 has LSE).
// ABI: __aarch64_casN_M(expected, desired, ptr) -> old ; __aarch64_{swp,ldadd}N_M(value, ptr) -> old
.text
cas8_acq_rel:   casal   x0, x1, [x2]
                ret
ldadd4_acq_rel: ldaddal w0, w0, [x1]
                ret
cas4_acq_rel:   casal   w0, w1, [x2]
                ret
swp1_acq:       swpab   w0, w0, [x1]
                ret
swp4_acq_rel:   swpal   w0, w0, [x1]
                ret
swp4_acq:       swpa    w0, w0, [x1]
                ret
ldadd8_acq_rel: ldaddal x0, x0, [x1]
                ret

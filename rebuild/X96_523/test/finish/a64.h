// A small ARM64 user mode interpreter: runs single functions of an unpacked Android library on this computer. Own code, written from the architecture's encoding tables.
#pragma once
#include <stdint.h>
#include <stddef.h>
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64; typedef unsigned __int128 u128;
typedef int8_t i8; typedef int16_t i16; typedef int32_t i32; typedef int64_t i64; typedef __int128 i128;
typedef _Float16 f16; typedef float f32; typedef double f64;
typedef union { u8 b[16]; u16 h[8]; u32 s[4]; u64 d[2]; i8 sb[16]; i16 sh[8]; i32 ss[4]; i64 sd[2]; f16 fh[8]; f32 fs[4]; f64 fd[2]; } V;
typedef struct cpu { u64 x[32]; V v[32]; u64 pc; u64 tls; u32 fpcr, fpsr; u8 n, z, c, o; u64 steps, mon; } cpu;
typedef void (*hook)(cpu *);
void a64_hook(u64 at, hook f);                 // a guest address that is done here instead (returns to x30)
int a64_run(cpu *p, u64 at);                   // calls the guest function at 'at' with the registers in p; comes back when it returns; 0 = fine
u64 a64_call(cpu *p, u64 at);                  // the same from inside a hook, on the same stack; keeps nothing but the ABI's promises; gives x0
extern const char *a64_why; extern u64 a64_where; extern u64 a64_ret;
u8 *elf_load(const char *path, u64 base);      // maps the library at base, does its relocations; imports become trap addresses
u64 elf_import(const char *name, hook f);      // gives a name a function (before elf_load)
const char *elf_name(u64 trap);                // which import a trap address is

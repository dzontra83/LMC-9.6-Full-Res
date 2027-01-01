#include "a64.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <elf.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/stat.h>
#define TRAP 0x100000000ull
static struct { const char *n; hook f; u64 at; } I[4096]; static int nI;
static void missing(cpu *p) { a64_why = elf_name(p->pc); a64_where = p->x[30]; }
u64 elf_import(const char *n, hook f) { for (int i = 0; i < nI; i++) if (!strcmp(I[i].n, n)) { if (f) { I[i].f = f; a64_hook(I[i].at, f); } return I[i].at; } I[nI].n = strdup(n); I[nI].f = f; I[nI].at = TRAP + 16 * nI; a64_hook(I[nI].at, f ? f : missing); return I[nI++].at; }
const char *elf_name(u64 a) { i64 i = (i64)(a - TRAP) / 16; return a >= TRAP && i < nI ? I[i].n : "?"; }
u8 *elf_load(const char *path, u64 base) { int fd = open(path, O_RDONLY); struct stat st; if (fd < 0) return 0; fstat(fd, &st); u8 *d = mmap(0, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0); Elf64_Ehdr *e = (void *)d; Elf64_Phdr *ph = (void *)(d + e->e_phoff); u64 top = 0; Elf64_Dyn *dy = 0;
  for (int i = 0; i < e->e_phnum; i++) { if (ph[i].p_type == PT_LOAD && ph[i].p_vaddr + ph[i].p_memsz > top) top = ph[i].p_vaddr + ph[i].p_memsz; } top = (top + 0xffff) & ~0xffffull; u8 *b = mmap((void *)base, top, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS | MAP_FIXED_NOREPLACE, -1, 0); if (b != (u8 *)base) return 0;
  for (int i = 0; i < e->e_phnum; i++) { if (ph[i].p_type == PT_LOAD) { u64 a = ph[i].p_vaddr & ~4095ull, o = ph[i].p_offset & ~4095ull; if ((ph[i].p_vaddr & 4095) == (ph[i].p_offset & 4095)) { u64 len = ph[i].p_vaddr + ph[i].p_filesz - a; mmap(b + a, len, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_FIXED, fd, o); u64 end = ph[i].p_vaddr + ph[i].p_filesz, pg = (end + 4095) & ~4095ull; if (ph[i].p_memsz > ph[i].p_filesz) memset(b + end, 0, pg - end); } else memcpy(b + ph[i].p_vaddr, d + ph[i].p_offset, ph[i].p_filesz); } if (ph[i].p_type == PT_DYNAMIC) dy = (void *)(d + ph[i].p_offset); }
  u64 T[64] = {0}, relr = 0, relrsz = 0; for (; dy && dy->d_tag; dy++) { if (dy->d_tag < 64) T[dy->d_tag] = dy->d_un.d_val; if (dy->d_tag == 36) relr = dy->d_un.d_ptr; if (dy->d_tag == 35) relrsz = dy->d_un.d_val; }
  Elf64_Sym *sy = (void *)(b + T[DT_SYMTAB]); char *str = (char *)(b + T[DT_STRTAB]); long un = 0, n = 0;
  for (int k = 0; k < 2; k++) { Elf64_Rela *r = (void *)(b + T[k ? DT_JMPREL : DT_RELA]); u64 c = T[k ? DT_PLTRELSZ : DT_RELASZ] / 24; for (u64 i = 0; i < c; i++, n++) { u64 *w = (void *)(b + r[i].r_offset), ty = r[i].r_info & 0xffffffff, s = r[i].r_info >> 32, v; if (ty == 1027) { *w = base + r[i].r_addend; continue; } if (ty == 1031) { w[0] = elf_import("tlsdesc", 0); w[1] = r[i].r_addend; continue; } if (ty != 257 && ty != 1025 && ty != 1026) { un++; continue; }
      if (sy[s].st_shndx) v = base + sy[s].st_value; else if ((sy[s].st_info >> 4) == 2) v = 0; else v = elf_import(str + sy[s].st_name, 0); *w = v + r[i].r_addend; } }
  if (relr) { u64 *r = (void *)(b + relr), *w = 0; for (u64 i = 0; i < relrsz / 8; i++) { if (!(r[i] & 1)) { w = (void *)(b + r[i]); *w++ += base; } else { for (int j = 0; j < 63; j++) if (r[i] >> (j + 1) & 1) w[j] += base; w += 63; } } }
  fprintf(stderr, "loaded %s: %ld relocations, %ld of other kinds, %d imports\n", path, n, un, nI); return b; }

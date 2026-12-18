/* Test-only shared object with a writable page wholly separate from ELF metadata. */
__attribute__((aligned(4096),visibility("default"))) unsigned char test_page[8192];
__attribute__((visibility("default"))) int dummy(void){return 17;}

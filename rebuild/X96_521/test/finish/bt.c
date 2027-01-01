#define _GNU_SOURCE
#include <signal.h>
#include <execinfo.h>
#include <unistd.h>
#include <stdio.h>
void (*bt_more)(void); static void h(int s, siginfo_t *i, void *u) { dprintf(2, "signal %d, address %p\n", s, i->si_addr); if (bt_more) bt_more(); else { void *b[30]; int n = backtrace(b, 30); backtrace_symbols_fd(b, n, 2); } _exit(3); }
__attribute__((constructor)) static void in(void) { static char st[65536]; stack_t ss = {.ss_sp = st, .ss_size = sizeof st}; sigaltstack(&ss, 0); struct sigaction a = {0}; a.sa_sigaction = h; a.sa_flags = SA_SIGINFO | SA_ONSTACK; sigaction(SIGSEGV, &a, 0); sigaction(SIGBUS, &a, 0); sigaction(SIGABRT, &a, 0); sigaction(SIGFPE, &a, 0); }

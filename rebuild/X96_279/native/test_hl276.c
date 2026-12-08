#include <stdio.h>
#include <stdlib.h>
typedef unsigned short u16; typedef long long i64;
#include "../tbin/hl276.h"
int main(int c, char** v){ FILE* f=fopen(v[1],"rb"); size_t n=8192*6144; u16* b=malloc(n*2); fread(b,2,n,f); fclose(f);
 int rc=hl_run((unsigned char*)b,16384,8192,6144); printf("rc=%d\n",rc); f=fopen(v[2],"wb"); fwrite(b,2,n,f); fclose(f); }

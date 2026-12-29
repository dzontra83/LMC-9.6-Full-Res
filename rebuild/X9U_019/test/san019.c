#include "../native/lines019.c"
#include <stdlib.h>
#include <stdio.h>
int main(void){ int S[][4]={{8192,6144,3,0},{8160,6128,3,8},{8160,6144,4,0},{513,512,3,1},{4097,3073,3,0},{640,8191,3,2}}; for(int i=0;i<6;i++){ int w=S[i][0],h=S[i][1],xs=S[i][2],ys=w*xs+S[i][3]; u8*p=malloc((i64)ys*h); u32 z=5; for(i64 k=0;k<(i64)ys*h;k++){z^=z<<13;z^=z>>17;z^=z<<5;p[k]=i&1?z>>24:120+(z>>30)+(k/ys&1);} int r=Java_X96Lines019_start(0,0,(i64)p,w,h,xs,ys,1); if(!r){Java_X96Lines019_step(0,0,0,0);Java_X96Lines019_step(0,0,0,1);int t=Java_X96Lines019_step(0,0,1,0);r=Java_X96Lines019_step(0,0,2,0)+Java_X96Lines019_step(0,0,2,1);printf("%dx%d top %d pieces %d\n",w,h,t,r);} else printf("refused\n"); free(p);} return 0; }

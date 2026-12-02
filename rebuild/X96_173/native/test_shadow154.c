#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include "shadow154.c"
int main(void) {
 int w=8192,h=6144,xs=4,ys=w*xs+64;size_t n=(size_t)ys*h;u8 *p=calloc(n,1);assert(p);
 /* padded rows, non-RGB padding sentinel, black, neutral shadow, bright, saturated, arbitrary color */
 for(int y=0;y<h;y++) {u8 *q=p+(size_t)y*ys;for(int i=0;i<6;i++) q[i*4+3]=213; q[4]=q[5]=q[6]=32;q[8]=q[9]=q[10]=64;q[12]=210;q[13]=80;q[14]=25;q[16]=64;q[17]=32;q[18]=16;q[20]=q[21]=q[22]=255;q[w*xs]=97;}
 assert(shadow154(p,w,h,xs,ys,1,3)==1);
 for(int y=0;y<h;y++) {u8 *q=p+(size_t)y*ys;assert(q[0]==0&&q[1]==0&&q[2]==0);assert(q[4]==41&&q[5]==41&&q[6]==41);assert(q[8]==75&&q[9]==75&&q[10]==75);assert(q[12]==210&&q[13]==80&&q[14]==25);assert(q[16]==75&&q[17]==38&&q[18]==19);assert(q[20]==255&&q[21]==255&&q[22]==255);for(int i=0;i<6;i++)assert(q[i*4+3]==213);assert(q[w*xs]==97);}
 assert(shadow154(p,4080,3064,4,ys,1,3)==-2);assert(shadow154(p,w,h,4,1,1,3)==-3);assert(shadow154(p,w,h,4,ys,2,3)==-1);free(p);puts("Full 50MP padded-stride RGB curve and invalid-layout checks PASS");
}

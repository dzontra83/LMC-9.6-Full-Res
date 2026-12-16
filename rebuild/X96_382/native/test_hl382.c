#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char u8; typedef unsigned short u16;
int hl_raw(u8*,unsigned long,int,int,int,int,int); int hl_rgb(u8*,int,int,int,int,int);
static int fails=0;
#define CHECK(c,msg) do{ if(!(c)){printf("FAIL %s\n",msg);fails++;} else printf("ok   %s\n",msg);}while(0)
int main(){
  int w=4080,h=3064,stride=w*2+64;
  u8 *b=malloc((size_t)stride*h); u16 *row;
  /* background: black 1024 + level, a clipped disc where G clipped, R/B partly */
  for(int y=0;y<h;y++){row=(u16*)(b+(size_t)y*stride);for(int x=0;x<w;x++){
     int cy=y&1,cx=x&1; int base= 3000;
     int dx=x-2000,dy=y-1500; int in=dx*dx+dy*dy<300*300;
     int v;
     if(in){ v = (cy==0&&cx==0)? 6000 : (cy==1&&cx==1)? 7000 : 8696; }
     else v = base + ((x*7+y*3)%50);
     row[x]=(u16)v;}}
  /* keep copy of an outside cell */
  u16 out_before=((u16*)(b+100*stride))[100];
  int n=hl_raw(b,(unsigned long)stride*h,w,h,stride,(int)(2.24*256),(int)(1.59*256));
  printf("cells %d\n",n);
  CHECK(n>60000 && n<80000,"clipped cells ~ disc area/4 (70686)");
  row=(u16*)(b+1500*(size_t)stride);
  int R=row[2000],G=row[2001]; u16 *r1=(u16*)(b+1501*(size_t)stride); int B=r1[2001];
  double rn=(R-1024)*2.24, gn=G-1024, bn=(B-1024)*1.59;
  printf("cell R%d G%d B%d -> post-WB %.0f %.0f %.0f\n",R,G,B,rn,gn,bn);
  CHECK(abs((int)(rn-gn))<15 && abs((int)(bn-gn))<15,"clipped cell neutral after WB");
  CHECK(((u16*)(b+100*stride))[100]==out_before,"unclipped pixel untouched");
  /* not clipped frame: nothing */
  for(int y=0;y<h;y++){row=(u16*)(b+(size_t)y*stride);for(int x=0;x<w;x++) row[x]=(u16)(2000+((x+y)%300));}
  CHECK(hl_raw(b,(unsigned long)stride*h,w,h,stride,573,407)==0,"no clip -> 0");
  /* dark frame with few bright samples: no action */
  row=(u16*)(b+800*(size_t)stride); row[10]=9000;
  CHECK(hl_raw(b,(unsigned long)stride*h,w,h,stride,573,407)==0,"single hot sample -> 0");
  /* cap check */
  CHECK(hl_raw(b,1000,w,h,stride,573,407)==-3,"capacity guard");
  /* 10-bit frame */
  for(int y=0;y<h;y++){row=(u16*)(b+(size_t)y*stride);for(int x=0;x<w;x++){int in=(x-500)*(x-500)+(y-500)*(y-500)<100*100; row[x]=(u16)(in? ((x&1)^(y&1)?1023:800):(64+(x+y)%40));}}
  n=hl_raw(b,(unsigned long)stride*h,w,h,stride,573,407); printf("10-bit cells %d\n",n); CHECK(n>5000,"10-bit clip handled");
  free(b);
  /* RGB */
  int W=4080,H=3064; u8 *p=malloc((size_t)W*H*3);
  for(int i=0;i<W*H;i++){p[3*i]=120;p[3*i+1]=130;p[3*i+2]=140;}
  for(int y=1000;y<1300;y++)for(int x=1000;x<1300;x++){u8*q=p+((size_t)y*W+x)*3;q[0]=252;q[1]=236;q[2]=234;}
  for(int y=2000;y<2100;y++)for(int x=2000;x<2100;x++){u8*q=p+((size_t)y*W+x)*3;q[0]=250;q[1]=200;q[2]=120;} /* warm lamp, keep */
  for(int y=2200;y<2300;y++)for(int x=2200;x<2300;x++){u8*q=p+((size_t)y*W+x)*3;q[0]=230;q[1]=245;q[2]=235;} /* greenish white, keep */
  n=hl_rgb(p,W,H,3,W*3,1); printf("rgb fixed %d\n",n);
  u8*q=p+((size_t)1100*W+1100)*3; printf("pink -> %d %d %d\n",q[0],q[1],q[2]);
  CHECK(q[1]>=250&&q[2]>=250,"pink highlight -> white");
  q=p+((size_t)2050*W+2050)*3; CHECK(q[0]==250&&q[1]==200&&q[2]==120,"warm lamp untouched");
  q=p+((size_t)2250*W+2250)*3; CHECK(q[0]==230&&q[1]==245&&q[2]==235,"greenish white untouched");
  q=p; CHECK(q[0]==120,"midtone untouched");
  /* few pink pixels -> check says no */
  for(int i=0;i<W*H;i++){p[3*i]=120;p[3*i+1]=130;p[3*i+2]=140;}
  for(int y=10;y<20;y++)for(int x=10;x<20;x++){u8*q2=p+((size_t)y*W+x)*3;q2[0]=252;q2[1]=236;q2[2]=234;}
  n=hl_rgb(p,W,H,3,W*3,1); printf("small %d\n",n); CHECK(n<=0,"tiny pink area -> no action");
  printf(fails?"FAILED %d\n":"ALL PASS\n",fails); return fails;
}

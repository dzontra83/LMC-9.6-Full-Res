#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
#include <math.h>
#include "stripe283.h"
#define W 1024
#define H 768
#define S 1056
static unsigned short b[S*H], orig[S*H];
static unsigned rng=123456789;
static int noise(void){rng=rng*1664525u+1013904223u;return (int)((rng>>16)%9)-4;}
static int scene(int x,int y,int p,int kind){
 int z=150+p*100+x/9+y/17;
 if(kind==1 && x>W/2)z+=160; /* genuine strong edge */
 return z;
}
static void make(int mode){
 for(int y=0;y<H;y++)for(int x=0;x<S;x++){
  int p=(y&2)+((x&2)>>1);int s=scene(x,y,p,1);int sign=(x&1)?1:-1;int delta[]={24,-17,0,31};
  if(mode==1 || (mode==2 && x<W/4 && y<H/4))s=s+(s*sign*delta[p]+(sign*delta[p]>0?500:-500))/1000;
  b[y*S+x]=x>=W?0xfedc:(unsigned short)(64+s+noise());
 }
 memcpy(orig,b,sizeof b);
}
static double bias(int p){long long d=0,s=0;for(int y=0;y<H;y++)for(int x=0;x<W;x+=2){if(((y&2)+((x&2)>>1))!=p)continue;int a=b[y*S+x]-64,c=b[y*S+x+1]-64;d+=c-a;s+=a+c;}return (double)d/s;}
int main(void){
 make(0);assert(stripe283(b,W,H,S*2)==0 && !memcmp(b,orig,sizeof b));puts("PASS clean noisy gradient and edge bit-exact");
 make(1);double bef[4];for(int i=0;i<4;i++)bef[i]=bias(i); b[0]=1023;b[1]=64;b[2]=0;
 int mask=stripe283(b,W,H,S*2);printf("mask %d\n",mask);assert(mask==11);
 for(int p=0;p<4;p++){double aft=bias(p);printf("phase %d: %+.5f -> %+.5f\n",p,bef[p],aft);if(p!=2)assert(fabs(aft)<0.0015 && fabs(aft)<fabs(bef[p])/8);}
 assert(b[0]==1023 && b[1]==64 && b[2]==0);for(int y=0;y<H;y++)for(int x=W;x<S;x++)assert(b[y*S+x]==0xfedc);puts("PASS correction of 3 independent phases; black, saturation, stride padding unchanged");
 assert(stripe283(b,W,H,S*2)==0);puts("PASS second invocation no further correction");
 make(2);assert(stripe283(b,W,H,S*2)==0 && !memcmp(b,orig,sizeof b));puts("PASS localized pattern rejected");
 for(int i=0;i<S*H;i++)b[i]=64;memcpy(orig,b,sizeof b);assert(stripe283(b,W,H,S*2)==0&&!memcmp(b,orig,sizeof b));puts("PASS dark frame unchanged");
 assert(stripe283(0,W,H,S*2)<0);assert(stripe283(b,W,H,W*2-2)<0);assert(stripe283(b,W,H,S*2+1)<0);puts("PASS invalid geometry rejected");
}

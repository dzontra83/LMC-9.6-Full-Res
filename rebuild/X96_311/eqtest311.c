/* Compare 289 reference vs 311 on several inputs and all split modes. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define DECL(s) int local285##s(unsigned short*,int,int,int,int);int row289##s(unsigned short*,int,int,int,int);int combined289##s(unsigned short*,int,int,int,int);
DECL(_ref) DECL(_new)
static unsigned st=1;static unsigned rnd(){st^=st<<13;st^=st>>17;st^=st<<5;return st;}
int main(int argc,char**argv){
 size_t n=8192*6144;unsigned short*o=malloc(n*2),*A=malloc(n*2),*B=malloc(n*2);int fails=0,cases=0;
 for(int src=0;src<6;src++){
  if(src<2){FILE*f=fopen(argv[1+src],"rb");fread(o,2,n,f);fclose(f);}
  else for(size_t i=0;i<n;i++){
   if(src==2)o[i]=500; else if(src==3)o[i]=64; else if(src==4)o[i]=rnd()%1100; else o[i]=300+(i&1)*15+(((i/8192)&1)*12)+rnd()%9;
  }
  for(int sp=-1;sp<=1;sp++){
   int ra,rb;
   memcpy(A,o,n*2);memcpy(B,o,n*2);ra=combined289_ref(A,8192,6144,16384,sp);rb=combined289_new(B,8192,6144,16384,sp);
   int eq=ra==rb&&!memcmp(A,B,n*2);cases++;fails+=!eq;printf("src%d split%2d ref=%d new=%d %s\n",src,sp,ra,rb,eq?"EXACT":"DIFF");
  }
 }
 /* invalid geometry */
 int bad=0;bad|=combined289_new(o,8160,6128,16384,-1)!=-1;bad|=combined289_new(o,8192,6144,16320,-1)!=-1;bad|=combined289_new(0,8192,6144,16384,-1)!=-1;
 printf("invalid geometry rejected: %s\n",bad?"NO":"yes");
 printf("%d/%d exact\n",cases-fails,cases);return fails||bad;
}

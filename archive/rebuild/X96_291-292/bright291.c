/* Original positive-stride interface preserved; negative stride requests bright area. */
typedef unsigned short u16;
typedef long long i64;
typedef void *(*GetAddr)(void*,void*);
typedef i64 (*GetCap)(void*,void*);
int bright291_count(const unsigned char *p,int rs,int w,int h,int bright) {
 i64 n=0,c=0; int step=bright?8:4;
 for(int y=0;y<h;y+=step){
  const u16 *r=(const u16*)(p+(i64)y*rs);
  if(!bright){for(int x=0;x<w;x+=4){n++;c+=r[x]>=1000;}}
  else if(y+1<h){const u16 *r1=(const u16*)(p+(i64)(y+1)*rs);
   for(int x=0;x+1<w;x+=8){unsigned a=r[x],b=r[x+1],d=r1[x],e=r1[x+1];if((a|b|d|e)>1023)return -1;
    n+=4;c+=(a>=688)+(b>=688)+(d>=688)+(e>=688);}}
 }
 return n?(int)(c*100000/n):0;
}
__attribute__((visibility("default"))) int Java_TemporalBinning_00024N_lf(void **env,void *cls,void *buf,int rs,int w,int h){
 (void)cls;int bright=rs<0;if(rs==(-2147483647-1))return -1;if(bright)rs=-rs;
 if(!buf||w<16||h<16||w>32768||h>32768||rs<w*2||rs&1)return -1;
 void **tab=(void**)*env;const unsigned char *p=((GetAddr)tab[230])(env,buf);
 if(!p||((GetCap)tab[231])(env,buf)<(i64)rs*(h-1)+(i64)w*2)return -1;
 return bright291_count(p,rs,w,h,bright);
}

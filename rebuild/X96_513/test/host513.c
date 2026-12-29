/* cell513.c for this machine, for native513.py: the parts on n threads, in any order */
#include "../native/cell513.c"
#include <pthread.h>
i64 x_need(i32 w,i32 h,i32 t){return need(w,h,t);} i32 x_set(u8*f,i64 rs,i32 w,i32 h,u8*r,i64 n,i32 t,float a,float b){return set(f,rs,w,h,r,n,t,a,b);} i32 x_step(i32 a,i32 b,i32 c){return step(a,b,c);} float *x_gain(void){return S.gain;} u16*x_u(void){return S.u;}
static volatile i32 nx_; static i32 what_; static void *run(void*a){ i32 t=(i32)(i64)a,k; while((k=__sync_fetch_and_add(&nx_,1))<(what_==1?24:96)) step(what_,k,t); return 0; }
void x_all(i32 n){ pthread_t p[8]; for(i32 w=1;w<4;w++){ if(w==2){step(2,0,0);continue;} what_=w; nx_=0; for(i32 i=1;i<n;i++)pthread_create(p+i,0,run,(void*)(i64)i); run(0); for(i32 i=1;i<n;i++)pthread_join(p[i],0);} }

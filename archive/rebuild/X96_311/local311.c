/* X96_311 (from 289): per-frame, spatially varying Quad Bayer column balancing.
 * Only dispatched for 8192x6144 UW GR1 by the existing X96_283 JNI hook.
 * Four CFA groups, 128px tiles. Estimate pair contrast after removing local
 * horizontal gradient. No cross-colour averaging, temporal filtering or allocation.
 * Apply an antisymmetric transfer (preserves each same-colour pair sum exactly).
 */
/* Held-out evaluation (training_split 0/1) is a host-test feature only. On the
 * device the JNI hook always passes -1, so the split paths compile out there. */
#ifdef X96_HOST_SPLIT
#define X96_SPLIT(t) ((t)>=0)
#else
#define X96_SPLIT(t) 0
#endif
#define NX 64
#define NY 48
#define T 128
#define Q 32768
static inline int ab(int a){return a<0?-a:a;}
static inline int mn(int a,int b){return a<b?a:b;}
static inline int mx(int a,int b){return a>b?a:b;}
static inline int clamp(int v,int a,int b){return mn(mx(v,a),b);}
static inline unsigned hash285(unsigned x){x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;return x^(x>>16);}
/* training_split=-1 full; 0 or 1 sample only one subrow of each same-CFA pair. */
__attribute__((visibility("default"))) int local285(unsigned short *base,int w,int h,int rs,int training_split){
 if(!base||w!=8192||h!=6144||rs!=16384)return -1;
 short field[NY][NX][4], smooth[NY][NX][4];
 unsigned char conf[NY][NX][4];
 int valid=0, mask=0;
 for(int ty=0;ty<NY;ty++)for(int tx=0;tx<NX;tx++){
  long long num[4]={0,0,0,0},den[4]={0,0,0,0};int count[4]={0,0,0,0};
  for(int y=ty*T;y<(ty+1)*T;y+=4)for(int dy=0;dy<4;dy++){
   if(X96_SPLIT(training_split)&&(dy&1)!=training_split)continue;
   const unsigned short *r=base+(long long)(y+dy)*w;
   int x0=tx*T+(((y>>2)&1)*4);if(x0<4)x0+=8;
   /* X96_311: same samples and tests as 285, evaluated without branches. */
   for(int dx=0;dx<4;dx+=2){
    int sn=0,sd=0,sc=0,p=(dy&2)+(dx>>1);
    for(int x=x0;x<(tx+1)*T&&x+7<w;x+=8){
     int k=x+dx,a=r[k],b=r[k+1],l=r[k-4],l2=r[k-3],u=r[k+4],u2=r[k+5];
     int s=a+b-128,ls=l+l2-128,us=u+u2-128;
     int ok=(a<990)&(b<990)&(l<990)&(l2<990)&(u<990)&(u2<990)&(s>=4)&(ls>=0)&(us>=0)
      &(ab(us-ls)<=s/2+24)&(ab(ls+us-2*s)<=s/3+24)&(ab(b-a)<=s/3+24);
     sn+=ok?16*(b-a)-(us-ls):0;sd+=ok?16*s:0;sc+=ok;
    }
    num[p]+=sn;den[p]+=sd;count[p]+=sc;
   }
  }
  for(int p=0;p<4;p++){
   int ok=count[p]>=80&&den[p]>=24000;
   int d=ok?(int)(num[p]*Q/den[p]):0;
   if(ab(d)>Q/5)ok=0;
   field[ty][tx][p]=(short)clamp(d,-Q/12,Q/12);
   conf[ty][tx][p]=ok?(unsigned char)mn(255,(int)(den[p]/2000)):0;
   valid+=ok;
  }
 }
 if(valid<64)return 0;
 /* Smooth only calibration estimates, never the RAW image. Confidence-weighted
  * 3x3 neighbourhood plus centre weight; weak/dark measurements borrow support. */
 for(int ty=0;ty<NY;ty++)for(int tx=0;tx<NX;tx++)for(int p=0;p<4;p++){
  int sum=0,wt=0;
    for(int j=mx(0,ty-1);j<=mn(NY-1,ty+1);j++)
   _Pragma("clang loop vectorize(disable)") /* 3-tap; avoids vector code bloat */
   for(int i=mx(0,tx-1);i<=mn(NX-1,tx+1);i++){
   int weight=(i==tx?2:1)*(j==ty?2:1)*conf[j][i][p];sum+=weight*field[j][i][p];wt+=weight;
  }
  int d=wt>=20?sum/(wt+12):0; if(ab(d)<64)d=0;
  smooth[ty][tx][p]=(short)d;if(d)mask|=1<<p;
 }
 if(!mask)return 0;
 for(int y=0;y<h;y++){
  if(X96_SPLIT(training_split)&&(y&1)==training_split)continue; /* held-out evaluation */
  unsigned short *r=base+(long long)y*w;
  int yy=y-64,iy=yy<0?0:yy>>7,fy=yy<0?0:yy&127;
  if(iy>=NY-1){iy=NY-1;fy=0;} int jy=mn(iy+1,NY-1),p=y&2;
  int vals[NX][2];
  for(int i=0;i<NX;i++)for(int c=0;c<2;c++)vals[i][c]=((128-fy)*smooth[iy][i][p+c]+fy*smooth[jy][i][p+c]+64)>>7;
  /* X96_311: tabulate the per-pair gain for this row, then apply it with the
   * same arithmetic as 285 in a branch-free (vectorizable) loop. */
  short *dd=&field[0][0][0]; /* field is no longer needed after smoothing */
  for(int x=0;x<w;x+=4){
   int xx=x-64,ix=xx<0?0:xx>>7,fx=xx<0?0:xx&127;
   if(ix>=NX-1){ix=NX-1;fx=0;}int jx=mn(ix+1,NX-1);
   for(int c=0;c<2;c++)dd[(x>>1)+c]=(short)(((128-fx)*vals[ix][c]+fx*vals[jx][c]+64)>>7);
  }
  unsigned hb=(unsigned)(y*w);
  for(int j=0;j<4096;j++){
   int k=2*j,d=dd[j],a=r[k],b=r[k+1];
   int delta=d*(a+b-128),ad=delta<0?-delta:delta;
   unsigned rand=hash285((hb+(unsigned)k)^((unsigned)a<<12)^((unsigned)b<<22))&65535;
   int m=(int)((unsigned)ad+rand)>>16;int t=delta<0?-m:m;
   int lo=mx(64-a,b-1023),hi=mn(1023-a,b-64);t=clamp(t,lo,hi);
   int skip=(d==0)|(a<=64)|(b<=64)|(a>=1023)|(b>=1023);
   if(skip)t=0;
   r[k]=(unsigned short)(a+t);r[k+1]=(unsigned short)(b-t);
  }
 }
 return mask;
}

#define RX 48
#define CH 128
#define RY 64
/* training_split=-1 full; 0 or 1 sample only one subrow of each same-CFA pair. */
__attribute__((visibility("default"))) int row289(unsigned short *base,int w,int h,int rs,int training_split){
 if(!base||w!=6144||h!=8192||rs!=16384)return -1;
 short field[RY][RX][4], smooth[RY][RX][4];
 unsigned char conf[RY][RX][4];
 int valid=0, mask=0;
 /* X96_311: same samples and integer sums as 289, visited in physical row-major
  * order (one row band at a time) instead of down physical columns. */
 for(int tx=0;tx<RX;tx++){
  long long num[RY][4],den[RY][4];int count[RY][4];
    _Pragma("clang loop vectorize(disable)")
  for(int ty=0;ty<RY;ty++)for(int p=0;p<4;p++){num[ty][p]=0;den[ty][p]=0;count[ty][p]=0;}
  for(int q=0;q<2;q++){
   int x0=tx*T+q*4;if(x0<4)x0+=8;
   for(int x=x0;x<(tx+1)*T&&x+7<w;x+=8)for(int dx=0;dx<4;dx+=2){
    int k=x+dx;
    const unsigned short *ra=base+(long long)k*8192,*rb=ra+8192,*rl=ra-4*8192,*rl2=ra-3*8192,*ru=ra+4*8192,*ru2=ra+5*8192;
    for(int ty=0;ty<RY;ty++){
     long long *nm=num[ty],*dn=den[ty];int *ct=count[ty];
     for(int dy=0;dy<4;dy++){
      if(X96_SPLIT(training_split)&&(dy&1)!=training_split)continue;
      int sn=0,sd=0,sc=0,p=(dy&2)+(dx>>1);
      for(int Y=ty*T+q*4;Y<(ty+1)*T;Y+=8){
       int i=Y+dy,a=ra[i],b=rb[i],l=rl[i],l2=rl2[i],u=ru[i],u2=ru2[i];
       int s=a+b-128,ls=l+l2-128,us=u+u2-128;
       int ok=(a<990)&(b<990)&(l<990)&(l2<990)&(u<990)&(u2<990)&(s>=4)&(ls>=0)&(us>=0)
        &(ab(us-ls)<=s/2+24)&(ab(ls+us-2*s)<=s/3+24)&(ab(b-a)<=s/3+24);
       sn+=ok?16*(b-a)-(us-ls):0;sd+=ok?16*s:0;sc+=ok;
      }
      nm[p]+=sn;dn[p]+=sd;ct[p]+=sc;
     }
    }
   }
  }
  for(int ty=0;ty<RY;ty++)for(int p=0;p<4;p++){
   int ok=count[ty][p]>=80&&den[ty][p]>=24000;
   int d=ok?(int)(num[ty][p]*Q/den[ty][p]):0;
   if(ab(d)>Q/5)ok=0;
   field[ty][tx][p]=(short)clamp(d,-Q/12,Q/12);
   conf[ty][tx][p]=ok?(unsigned char)mn(255,(int)(den[ty][p]/2000)):0;
   valid+=ok;
  }
 }
 if(valid<64)return 0;
 /* Smooth only calibration estimates, never the RAW image. Confidence-weighted
  * 3x3 neighbourhood plus centre weight; weak/dark measurements borrow support. */
 for(int ty=0;ty<RY;ty++)for(int tx=0;tx<RX;tx++)for(int p=0;p<4;p++){
  int sum=0,wt=0;
    for(int j=mx(0,ty-1);j<=mn(RY-1,ty+1);j++)
   _Pragma("clang loop vectorize(disable)") /* 3-tap; avoids vector code bloat */
   for(int i=mx(0,tx-1);i<=mn(RX-1,tx+1);i++){
   int weight=(i==tx?2:1)*(j==ty?2:1)*conf[j][i][p];sum+=weight*field[j][i][p];wt+=weight;
  }
  int d=wt>=20?sum/(wt+12):0; if(ab(d)<64)d=0;
  smooth[ty][tx][p]=(short)d;if(d)mask|=1<<p;
 }
 if(!mask)return 0;
 /* Apply row balancing. X96_311: identical per-pixel arithmetic and rounding to
  * 289; the y-interpolated calibration values are tabulated once per 128-column
  * chunk for every tile column, and pixels are visited chunk by chunk. */
 short (*U)[2][CH]=(short (*)[2][CH])&field[0][0][0]; /* reuse field (exactly RY*RX*4 shorts) */
 _Static_assert(RX*2*CH==RY*RX*4,"U fits field");
 for(int y0=0;y0<h;y0+=CH){
  for(int yo=0;yo<CH;yo++){
   int y=y0+yo,yy=y-64,iy=yy<0?0:yy>>7,fy=yy<0?0:yy&127;
   if(iy>=RY-1){iy=RY-1;fy=0;}int jy=mn(iy+1,RY-1);
   for(int i=0;i<RX;i++)for(int c=0;c<2;c++){int p=(y&2)+c;
    U[i][c][yo]=(short)(((128-fy)*smooth[iy][i][p]+fy*smooth[jy][i][p]+64)>>7);}
  }
  for(int x=0;x<w;x+=4){
   int xx=x-64,ix=xx<0?0:xx>>7,fx=xx<0?0:xx&127;
   if(ix>=RX-1){ix=RX-1;fx=0;}int jx=mn(ix+1,RX-1);
   for(int c=0;c<2;c++){
    int k=x+2*c;unsigned short *r0=base+(long long)k*8192+y0,*r1=r0+8192;
    const short *u0=U[ix][c],*u1=U[jx][c];
    unsigned hb=(unsigned)(y0*w+k);
    if(!X96_SPLIT(training_split)){
     /* Branch-free form of the loop below (same result) so it vectorizes. */
     for(int yo=0;yo<CH;yo++){
      int d=((128-fx)*u0[yo]+fx*u1[yo]+64)>>7;
      int a=r0[yo],b=r1[yo];
      int delta=d*(a+b-128),ad=delta<0?-delta:delta;
      unsigned rand=hash285((hb+(unsigned)(yo*w))^((unsigned)a<<12)^((unsigned)b<<22))&65535;
      int m=(int)((unsigned)ad+rand)>>16;int t=delta<0?-m:m;
      int lo=mx(64-a,b-1023),hi=mn(1023-a,b-64);t=clamp(t,lo,hi);
      int skip=(d==0)|(a<=64)|(b<=64)|(a>=1023)|(b>=1023);
      if(skip)t=0;
      r0[yo]=(unsigned short)(a+t);r1[yo]=(unsigned short)(b-t);
     }
     continue;
    }
    for(int yo=0;yo<CH;yo++){
     if(X96_SPLIT(training_split)&&((y0+yo)&1)==training_split)continue;
     int d=((128-fx)*u0[yo]+fx*u1[yo]+64)>>7;
     int a=r0[yo],b=r1[yo];
     if(!d||a<=64||b<=64||a>=1023||b>=1023)continue;
     int delta=d*(a+b-128),sign=delta<0?-1:1;
     unsigned rand=hash285((hb+(unsigned)(yo*w))^((unsigned)a<<12)^((unsigned)b<<22))&65535;
     int t=(int)((ab(delta)+rand)>>16)*sign;
     t=clamp(t,mx(64-a,b-1023),mn(1023-a,b-64));
     r0[yo]=(unsigned short)(a+t);r1[yo]=(unsigned short)(b-t);
    }
   }
  }
 }
 return mask;
}

__attribute__((visibility("default"))) int combined289(unsigned short *base,int w,int h,int rs,int split){
 if(!base||w!=8192||h!=6144||rs!=16384)return -1;
 int c=local285(base,w,h,rs,split);if(c<0)return c;
 int r=row289(base,h,w,rs,split);if(r<0)return r;
 return c|(r<<4);
}
#ifdef __aarch64__
extern int old_z(void*,void*,long long,int,int,int);
__attribute__((visibility("default"),section(".text.entry"))) int dispatch289(void *e,void *c,long long a,int w,int h,int rs){
 if(rs<0){rs=-rs;if(w==8192&&h==6144)return combined289((unsigned short *)(__UINTPTR_TYPE__)a,w,h,rs,-1);}
 return old_z(e,c,a,w,h,rs);
}
#endif

// merge of N made-up frames (flat grey, noise only, green), one fault per picture; out[V][H][W]
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
enum {W=560,H=560,N=17,V=8}; static float fr[N][H+24][W+24]; static float out[V][H][W];
static float u(void){return rand()/(RAND_MAX+1.f);} static float gn(void){return sqrtf(-2*logf(u()+1e-9f))*cosf(6.2831853f*u());}
static int col(int v){return ((v>>1)&1);}
int main(int c,char**av){ float K=atof(av[1]); float sx[N],sy[N]; srand(atoi(av[2])); int still=c>3?atoi(av[3]):0; for(int f=0;f<N;f++){sx[f]=f&&!still?6*u():0;sy[f]=f&&!still?6*u():0;}
 for(int f=0;f<N;f++)for(int y=0;y<H+24;y++)for(int x=0;x<W+24;x++) fr[f][y][x]=.3f+.01f*gn();
 for(int m=0;m<V;m++)
 #pragma omp parallel for schedule(dynamic,8)
 for(int Y=8;Y<H-8;Y++)for(int X=8;X<W-8;X++){double S=0,T=0; for(int f=0;f<N;f++){ float tx=X-.5f+sx[f],ty=Y-.5f+sy[f]; int cx=floorf(tx),cy=floorf(ty);
   double w=0,s=0,mx=0,my=0,xx=0,yy=0,xy=0,xv=0,yv=0,vv=0,lo=1e30,hi=-1e30; int zx=(cx-1)>>1,zy=(cy-1)>>1;
   for(int j=0;j<3;j++){ int qy=zy+j, s_=qy&1, fy=qy; 
     if(m==1&&j==2)continue;
     
     if(m==2&&j==2)fy=qy-1; int qp=qy; if(m==3&&j==2)qp=qy-1; if(m==4&&j>0)qp=zy+1; if(m==5&&j==2){qp=qy-1;s_=qp&1;} if(m==6&&j==2){qp=qy-1;fy=qp;s_=qp&1;} if(m==7&&j==2){qp=zy;s_=qp&1;}
     for(int r=0;r<2;r++){ int ry=r?2*qp-1+s_:2*qp-s_;                    // position used
       int s2=fy&1, ty_=r?2*fy-1+s2:2*fy-s2;                              // row really read
       if(abs(ry-cy)>=3)continue;
       for(int i=-2;i<=2;i++){int px=cx+i; if(col(px)==col(ty_))continue;
         double dx=px+.5-tx,dy=ry+.5-ty,k=exp2(-.5*K*(dx*dx+dy*dy))+5e-5,a=fr[f][ty_+4][px+4]; w+=k;s+=k*a;mx+=k*dx;my+=k*dy;xx+=k*dx*dx;yy+=k*dy*dy;xy+=k*dx*dy;xv+=k*dx*a;yv+=k*dy*a;vv+=k*a*a;if(a<lo)lo=a;if(a>hi)hi=a;} } }
   if(w<=0)continue; double M=s/w,A=mx/w,B=my/w,cx2=xx-w*A*A,cy2=yy-w*B*B,cz=xy-w*A*B,dx=xv-w*A*M,dy=yv-w*B*M,d=cx2*cy2-cz*cz,gx=0,gy=0; if(d>1e-4*w*w){gx=(cy2*dx-cz*dy)/d;gy=(cx2*dy-cz*dx)/d;double t=(gx*dx+gy*dy)/fmax(vv-w*M*M,1e-12);t=t<0?0:t>1?1:t;gx*=t;gy*=t;}
   double r=M-gx*A-gy*B; r=r<lo?lo:r>hi?hi:r; S+=r*w;T+=w;} out[m][Y][X]=T>0?S/T:0;}
 FILE*o=fopen(av[c-1],"wb");fwrite(out,1,sizeof out,o);fclose(o);}

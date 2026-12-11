#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
int local285(unsigned short*,int,int,int,int);
int row289(unsigned short*,int,int,int,int);
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
int main(int c,char**v){
 size_t n=8192*6144; unsigned short*b=malloc(n*2),*o=malloc(n*2),*mid=malloc(n*2);
 FILE*f=fopen(v[1],"rb");fread(o,2,n,f);fclose(f);
 double bc=9,br=9;
 for(int it=0;it<7;it++){
  memcpy(b,o,n*2);double t=now();local285(b,8192,6144,16384,-1);double t1=now();if(t1-t<bc)bc=t1-t;
  if(!it)memcpy(mid,b,n*2);
  memcpy(b,mid,n*2);t=now();row289(b,6144,8192,16384,-1);t1=now();if(t1-t<br)br=t1-t;
 }
 printf("min col %.3fs row %.3fs total %.3fs\n",bc,br,bc+br);
}

#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl3.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char*rd(const char*f,long*n){FILE*h=fopen(f,"rb");if(!h){perror(f);exit(1);}fseek(h,0,2);long l=ftell(h);rewind(h);char*b=malloc(l+1);fread(b,1,l,h);b[l]=0;fclose(h);if(n)*n=l;return b;}
static GLuint prog(const char*v,const char*f,const char*nm){GLuint p=glCreateProgram();for(int i=0;i<2;i++){GLuint s=glCreateShader(i?GL_FRAGMENT_SHADER:GL_VERTEX_SHADER);const char*c=i?f:v;glShaderSource(s,1,&c,0);glCompileShader(s);GLint k;glGetShaderiv(s,GL_COMPILE_STATUS,&k);char l[2000]="";glGetShaderInfoLog(s,2000,0,l);if(!k)printf("%s shader %d FAILED: %s\n",nm,i,l);glAttachShader(p,s);}glLinkProgram(p);GLint k;glGetProgramiv(p,GL_LINK_STATUS,&k);printf("%s linked %d\n",nm,k);return p;}
static GLuint tex(int unit,GLenum t){GLuint x;glGenTextures(1,&x);glActiveTexture(GL_TEXTURE0+unit);glBindTexture(t,x);glTexParameteri(t,GL_TEXTURE_MIN_FILTER,GL_LINEAR);glTexParameteri(t,GL_TEXTURE_MAG_FILTER,GL_LINEAR);for(int i=0;i<3;i++)glTexParameteri(t,i==0?GL_TEXTURE_WRAP_S:i==1?GL_TEXTURE_WRAP_T:GL_TEXTURE_WRAP_R,GL_CLAMP_TO_EDGE);return x;}
int main(int c,char**a){ // W H img.rgba lut2d.rgba lut3d.rgba amount out_prefix
 int W=atoi(a[1]),H=atoi(a[2]);float am=atof(a[6]);PFNEGLGETPLATFORMDISPLAYEXTPROC g=(void*)eglGetProcAddress("eglGetPlatformDisplayEXT");EGLDisplay d=g(EGL_PLATFORM_SURFACELESS_MESA,0,0);eglInitialize(d,0,0);eglBindAPI(EGL_OPENGL_ES_API);
 EGLint ca[]={EGL_RENDERABLE_TYPE,0x40,EGL_SURFACE_TYPE,EGL_PBUFFER_BIT,EGL_NONE};EGLConfig cf;EGLint n;eglChooseConfig(d,ca,&cf,1,&n);EGLint xa[]={EGL_CONTEXT_CLIENT_VERSION,3,EGL_NONE};EGLContext x=eglCreateContext(d,cf,0,xa);eglMakeCurrent(d,0,0,x);printf("%s | external essl3: %s\n",glGetString(GL_VERSION),strstr((char*)glGetString(GL_EXTENSIONS),"GL_OES_EGL_image_external_essl3")?"yes":"no");
 prog(rd("vs.txt",0),rd("fs_orig.txt",0),"original with external texture");
 GLuint A=prog(rd("vs.txt",0),rd("fs_2d.txt",0),"viewfinder"),B=prog("attribute vec2 q;varying highp vec2 textureCoordinate;varying highp vec2 textureCoordinate2;void main(){textureCoordinate=q;textureCoordinate2=q;gl_Position=vec4(q*2.-1.,0.,1.);}",rd("gpuimage.txt",0),"saved photo");
 glPixelStorei(GL_UNPACK_ALIGNMENT,4);
 GLuint ti=tex(0,GL_TEXTURE_2D);glTexImage2D(GL_TEXTURE_2D,0,GL_RGBA8,W,H,0,GL_RGBA,GL_UNSIGNED_BYTE,rd(a[3],0));
 GLuint t3=tex(1,GL_TEXTURE_3D);glTexImage3D(GL_TEXTURE_3D,0,GL_RGBA8,64,64,64,0,GL_RGBA,GL_UNSIGNED_BYTE,rd(a[5],0));
 GLuint t2=tex(2,GL_TEXTURE_2D);glTexImage2D(GL_TEXTURE_2D,0,GL_RGBA8,512,512,0,GL_RGBA,GL_UNSIGNED_BYTE,rd(a[4],0));
 GLuint o,f;glGenTextures(1,&o);glActiveTexture(GL_TEXTURE3);glBindTexture(GL_TEXTURE_2D,o);glTexStorage2D(GL_TEXTURE_2D,1,GL_RGBA8,W,H);glGenFramebuffers(1,&f);glBindFramebuffer(GL_FRAMEBUFFER,f);glFramebufferTexture2D(GL_FRAMEBUFFER,GL_COLOR_ATTACHMENT0,GL_TEXTURE_2D,o,0);glViewport(0,0,W,H);
 unsigned char*r=malloc(W*H*4);char nm[200];float m[16]={1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1};if(c>8){float t[16]={0,1,0,0,-1,0,0,0,0,0,1,0,1,0,0,1};memcpy(m,t,64);}
 glUseProgram(A);glUniform1i(glGetUniformLocation(A,"cam"),0);glUniform1i(glGetUniformLocation(A,"lut"),1);glUniform1f(glGetUniformLocation(A,"amount"),am);glUniformMatrix4fv(glGetUniformLocation(A,"m"),1,0,m);glDrawArrays(GL_TRIANGLE_STRIP,0,4);glReadPixels(0,0,W,H,GL_RGBA,GL_UNSIGNED_BYTE,r);sprintf(nm,"%sA",a[7]);FILE*h=fopen(nm,"wb");fwrite(r,1,W*H*4,h);fclose(h);
 glUseProgram(B);glUniform1i(glGetUniformLocation(B,"inputImageTexture"),0);glUniform1i(glGetUniformLocation(B,"inputImageTexture2"),2);glUniform1f(glGetUniformLocation(B,"intensity"),am);static float q[]={0,0,1,0,0,1,1,1};GLint l=glGetAttribLocation(B,"q");glEnableVertexAttribArray(l);glVertexAttribPointer(l,2,GL_FLOAT,0,0,q);glDrawArrays(GL_TRIANGLE_STRIP,0,4);glReadPixels(0,0,W,H,GL_RGBA,GL_UNSIGNED_BYTE,r);sprintf(nm,"%sB",a[7]);h=fopen(nm,"wb");fwrite(r,1,W*H*4,h);fclose(h);printf("GL error %x\n",glGetError());return 0;}

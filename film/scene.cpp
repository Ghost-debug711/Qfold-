#include <cmath>
#include <algorithm>
#include <cstdio>
using namespace std;
struct RGB{
 float r,g,b;
 RGB operator+(RGB a)const{return {r+a.r,g+a.g,b+a.b};}
 RGB operator*(float x)const{return {r*x,g*x,b*x};}
};
#include "design.h"
float sat(float x){return clamp(x,0.f,1.f);}
float ease(float x){x=sat(x);return x*x*x*(10+x*(-15+6*x));}
float gauss(float x){return fabs(x)>3?0:expf(-x*x);}
float noise(unsigned x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return (x&65535)/65535.f-.5;}
unsigned char dataRGB[1920*1080*3],mask[1920*1080];
int main(int argc,char**argv){
 int w=atoi(argv[1]),h=w*16/9;
 fread(mask,1,w*h,fopen("title.raw","rb"));
 for(int f=0;f<600;f++){
 float t=f/30.f;
 auto E=[&](float a,float b){return ease((t-a)/(b-a));};
 float open=E(pull,5.85)-E(rebuild,impact);
 float spread=E(2.65,5.7)-E(12.45,impact);
 float snap=.68*(1-E(-.57,.64))+.32*(1-E(click-.2,click));
 float hang=E(timing,10.63)-E(seat-.2,seat);
 float lock=E(13.6,14.85)-E(impact-.23,impact);
 float tilt=.19+.81*open, yaw=-.21+open*(-.48+1.22*E(camera,light));
 float twist=-.37*snap+.19*hang-.092*lock;
 float ct=cos(tilt),st=sin(tilt),cy=cos(yaw),sy=sin(yaw),cr=cos(twist),sr=sin(twist);
 float size=.345-.137*open+.012*snap;
 float beam=-1.28+1.92*E(-.32,1.36)-1.72*E(3,5.9)+2.21*E(light,9.92)-1.94*E(12,13.8)+1.45*E(13.8,15.65);
 float fade=E(card,card+.32),out=1-E(card-.24,card);
 for(int j=0;j<h;j++)for(int i=0;i<w;i++){
 int k=j*w+i; if(t>=card){ RGB col=(coal+ivory*(noise(k)*2.25+mask[k]*.96))*fade;int idx=3*k;for(float ch:{col.r,col.g,col.b})dataRGB[idx++]=clamp(ch,0.f,255.f);continue;}
 float X=(i+.5f)/w-.48,Y=(j+.5f)/w-.82;
 float x=X/size,y=Y/size+.12*open;
 float diagonal=X+.53*Y;
 float haze=gauss((diagonal-.08)*3)*gauss((Y+.45)*1.55);
 float grain=noise(k)*5;
 RGB c=coal+ivory*(19*gauss(X*2)*gauss(Y*1.5)+grain)+amber*(67*haze+15*gauss(diagonal*9));
 c=c*(1-.65*gauss(x*.96)*gauss((y-1.53*spread-.38)*1.44));
 // perspective intersection of camera ray with parallel layers
 for(int layer=0;layer<3;layer++){
 if(layer && spread<.001)break;
 float z=layer==0?-1.66*spread+.46*snap+.64*hang+.18*lock:layer==1?.08*spread:1.43*spread;
 int count=layer?1:28;
 for(int n=count-1;n>=0;){
 float depth=z-n*.006f;
 float q=(ct-depth/24)/(ct-y*st/24);
 float u=x*q,v=(y*q+st*depth)/ct;
 float a=u*cy+v*sy,b=v*cy-u*sy;
 if(!layer){float tmp=a*cr+b*sr;b=b*cr-a*sr;a=tmp;}
 float A=fabs(a),B=fabs(b),d=max(A,B);
 float edge=1-d;
 float l=a+.48*b-beam;
 if(layer==2){
 float r=fabs(d-1.09);
 float alpha=sat((.011-r)*w*size)*sat(spread*4);
 if(min(A,B)>.84)alpha=sat((.018-r)*w*size)*sat(spread*4);
 else alpha*=.47;
 c=c*(1-alpha)+ivory*(alpha*239);
 break;
 }
 if(layer==1){
 if(d<1.055){
 float gl=gauss(l*8);
 float alpha=spread*(.075+.39*gl);
 c=c*(1-alpha)+amber*(alpha*190+spread*(65*gauss(l*28)+42*gauss((d-1.05)*140)));
 }
 break;
 }
 if(edge>=0){
 float shine=gauss(l*5.5),hot=gauss(l*17);
 float grit=noise(unsigned((a+2)*560)+2213*unsigned((b+2)*560));
 float bevel=gauss((edge-.009)*104);
 float side=n?1:0;
 float base=n?26+5*a+9*(n<5)+25*(n==23):26-10*b-7*a+grit*9+9*gauss((a+b*.4+.73)*3);
 float rim=(A>B?(a<0?97:53):(b<0?153:44));
 c=coal*.42+ivory*(base+bevel*rim+grain*.65)
 +amber*((1-.57*spread)*(shine*(92+grit*21)+hot*71)*(1-.77*side)+shine*bevel*206+shine*side*57)
 +ivory*(hot*(41+bevel*169)*(1-side));
 if(!n)break;
 }
 // test front directly for interior pixels
 if(n==27 && (d<.72||d>1.42)){n=0;continue;}
 if(n>0 && (d<.97||d>1.32))n=0;else n--;
 }
 }
 c=c*out+(coal+ivory*(grain*.45)+ivory*(mask[k]*.96))*fade;
 int idx=3*k;for(float ch:{c.r,c.g,c.b})dataRGB[idx++]=clamp(ch,0.f,255.f);
 }
 fwrite(dataRGB,3,w*h,stdout);
 }
}

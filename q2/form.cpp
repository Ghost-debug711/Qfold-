// QFold | studio stills. Sweep a ribbed tube through space with soft occlusion from adjacent turns.
#include <bits/stdc++.h>
using namespace std;
struct V{
 double x,y,z;
 V operator*(double k)const{return{x*k,y*k,z*k};}
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V cross(V b)const{return{y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V unit()const{return *this*(1/sqrt(dot(*this)+1e-12));}
 V rz(double a)const{return{x*cos(a)-y*sin(a),y*cos(a)+x*sin(a),z};}
 V rx(double a)const{return{x,y*cos(a)-z*sin(a),z*cos(a)+y*sin(a)};}
};
const double tau=M_PI*2; int mode,N; double phase,S;
V shape(double a){
 V p={sin(a)+2*sin(2*a),cos(a)-2*cos(2*a),-1.02*sin(3*a)};
 if(mode==1)p=V{2.32*cos(a),2.32*sin(a),1.3*cos(5*a)}.rx(.53);
 if(mode==2)p=V{2.22*cos(a),2.22*sin(a),1.6*sin(2*a)}.rx(.79);
 return p.rz(.34+phase*.55).rx(-.18+.83*sin(phase)).rz(-.52+phase);
}
double sat(double x){return clamp(x,0.,1.);}
const int R=120; V ring[R];
struct F{V p,col;}; vector<double>Z;vector<unsigned char> pixels;
void tri(F a,F b,F d){
 V u=b.p-a.p,v=d.p-a.p;double k=1./(u.x*v.y-u.y*v.x);
 int x1=max(0,int(min({a.p.x,b.p.x,d.p.x}))),x2=min(N-1,int(max({a.p.x,b.p.x,d.p.x})));
 int y1=max(0,int(min({a.p.y,b.p.y,d.p.y}))),y2=min(N-1,int(max({a.p.y,b.p.y,d.p.y})));
 for(int y=y1;y<=y2;y++)for(int x=x1;x<=x2;x++){
  double l=((x-a.p.x)*v.y-(y-a.p.y)*v.x)*k,m=(u.x*(y-a.p.y)-u.y*(x-a.p.x))*k;
  if(l<0||m<0||l+m>1)continue;
  double z=a.p.z+u.z*l+v.z*m;int i=y*N+x;
  if(z<Z[i])continue; Z[i]=z;
  V C=a.col*(1-l-m)+b.col*l+d.col*m;
  pixels[i*3]=clamp(C.x,0.,255.);pixels[i*3+1]=clamp(C.y,0.,255.);pixels[i*3+2]=clamp(C.z,0.,255.);
 }
}
int main(int argc,char**v){
 mode=atoi(v[1]);phase=atof(v[2]);N=atoi(v[3]);S=N/8.7;
 Z.assign(N*N,-100);pixels.resize(N*N*3);
 for(int i=0;i<R;i++)ring[i]=shape(tau*i/R);
 for(int y=0;y<N;y++)for(int x=0;x<N;x++){
  double u=double(x)/N-.5,w=double(y)/N-.5;
  double sh=.22*exp(-pow((w-.398)*24,2)-pow((u-.04)*3.8,2))+.19*exp(-pow((w-.365)*8,2)-pow((u-.1)*3.4,2));
  V bg=(mode==0?V{241,230,207}:mode==1?V{28,24,69}:V{185,196,254})*(1-sh-.11*u-.06*w-.11*(u*u+w*w));
  int j=3*(y*N+x);
  pixels[j]=min(255.,bg.x);pixels[j+1]=min(255.,bg.y);pixels[j+2]=min(255.,bg.z);
 }
 const int B=136,K=mode==1?95:160,L=K*10; F last[B+1],cur[B+1];
 V white{255,249,237},light=V{-.51,-.76,.45}.unit(),halfv=(light+V{0,0,1}).unit();
 for(int j=0;j<=L;j++){
  double a=tau*j/L, q=a*K;
  V p=shape(a),t=(shape(a+.0001)-shape(a-.0001)).unit(),b=t.cross({0,0,1}).unit(),h=t.cross(b);
  double radius=mode==0?.865:mode==1?.96:1.18;
  double rr=radius+(mode==2?.01:.028)*cos(q);
  for(int i=0;i<=B;i++){
   double u=tau*i/B;
   V n=b*cos(u)+h*sin(u),P=p+n*rr;
   V D=(n+t*((mode==2?.08:.71)*sin(q))).unit();
   double oc=0,shade=0;
   for(int r=0;r<R;r+=2){
    V delta=ring[r]-P;double z=delta.dot(n);if(z<0)continue;double dd=delta.dot(delta);
    oc+=z/(dd*dd+.001);
    if(delta.dot(light)>0)shade+=exp(-max(0.,dd-pow(delta.dot(light),2))/.98)/(.8+dd*.2);
   }
   double ao=1/(1+oc*.88),key=1/(1+shade*1.3);
   double fres=pow(1-sat(n.z),3),k=sat(.45+.55*n.dot(light)),l=sat(D.dot(light));
   double val=(.16+.60*k+.32*l*key+.10*cos(q))*ao;
   V col=mode==0?V{310,96,16}:mode==1?V{182,150,255}:V{35,63,247};
   V C=col*val+V{64,6,1}*((1-val)*(mode==0?.59:0));
   C=C+white*(pow(sat(D.dot(halfv)),22)*.58*key*ao+pow(sat(n.dot(halfv)),10)*.19*ao);
   C=C+(mode==0?V{255,176,67}:V{177,232,255})*((fres*.66+.6*pow(sat(n.dot({.88,-.45,.13})),7))*ao);
   C=C+white*(.23*pow(sat(D.dot({.31,.93,.21})),9)*ao);
   cur[i]={{N*.5+S*P.x,N*.515+S*P.y,P.z},C};
   if(i&&j){tri(last[i-1],last[i],cur[i]);tri(cur[i-1],last[i-1],cur[i]);}
  }
  copy(cur,cur+B+1,last);
 }
 printf("P6\n%d %d\n255\n",N,N);fwrite(pixels.data(),1,pixels.size(),stdout);
}

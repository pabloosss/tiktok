#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;
struct V{
 float x,y,z;
 float& operator[](int i){return (&x)[i];}
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(float s)const{return{x*s,y*s,z*s};}
 V operator*(V s)const{return{x*s.x,y*s.y,z*s.z};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V norm()const{return *this*(1.f/sqrtf(dot(*this)+1e-16f));}
 V cross(V b)const{return {y*b.z-b.y*z,z*b.x-b.z*x,x*b.y-b.x*y};}
};
float clip(float x){return min(1.f,max(0.f,x));}
struct O{float type,a,b,c,r;V col;float emit;float m[3][4];};
struct A{V p,n;};
struct VP{V p,n,s,eye;};
struct P{V n,c;float e;};
const int S=768;
// Periodic cellular map. Store the distance to the nearest plate boundary
// and two noise octaves. The surface drifts and deforms in world space.
struct MoltenMap{
 static constexpr int side=512, grid=16;
 struct Cell{ float line,n,rock; };
 Cell map[side][side];
 static float random(int x,int y,int seed){
    uint32_t v=uint32_t(x & (grid-1))*22193u+uint32_t(y & (grid-1))*1039913u+seed;
    v ^= v >> 16; v*=0x7feb352du; v^=v >> 15;v*=0x846ca68bu;v^=v >> 16;
    return float(v>>8)*(1.f/16777216);
 }
 MoltenMap(){
   for(int iz=0;iz<side;iz++) for(int ix=0;ix<side;ix++){
     float x=ix*float(grid)/side, z=iz*float(grid)/side;
     int a=int(x),b=int(z);float first=9,second=9,rock=0;
     for(int j=b-1;j<=b+1;j++)for(int i=a-1;i<=a+1;i++){
       float u=i+.11f+.78f*random(i,j,1133)-x,v=j+.11f+.78f*random(i,j,563)-z;
       float d=u*u+v*v;
       if(d<first){second=first;first=d;rock=random(i,j,783);}
       else if(d<second)second=d;
     }
     float u=x-a,v=z-b;u=u*u*(3-2*u);v=v*v*(3-2*v);
     float n=((1-u)*random(a,b,704)+u*random(a+1,b,704))*(1-v)
             +((1-u)*random(a,b+1,704)+u*random(a+1,b+1,704))*v;
     map[iz][ix]={sqrtf(second)-sqrtf(first),n-.5f,rock};
   }
 }
 inline float noise(float x,float z)const{
   float a=x*32.f,b=z*32.f;
   int i=int(floorf(a)),j=int(floorf(b));
   float u=a-i,v=b-j;
   return ((1.f-u)*map[j&511][i&511].n+u*map[j&511][(i+1)&511].n)*(1.f-v)
         +((1.f-u)*map[(j+1)&511][i&511].n+u*map[(j+1)&511][(i+1)&511].n)*v;
 }
 inline Cell sample(float x,float z)const{
   float a=x*32.f,b=z*32.f;
   int i=int(floorf(a)),j=int(floorf(b));
   float u=a-i,v=b-j;
   Cell A=map[j&511][i&511],B=map[j&511][(i+1)&511];
   Cell C=map[(j+1)&511][i&511],D=map[(j+1)&511][(i+1)&511];
   A.line=((1-u)*A.line+u*B.line)*(1-v)+v*((1-u)*C.line+u*D.line);
   A.n=((1-u)*A.n+u*B.n)*(1-v)+v*((1-u)*C.n+u*D.n);
   return A;
 }
};
struct Magma{
 float time,water,level=0;
 inline bool surface(float x,float z,float distance,V& c)const{
   static const MoltenMap lut;
   const float t=time;
   x+=.088f*t;z-=.13f*t;
   float n=lut.noise(x*1.28f-.20f*t,z*1.28f+.14f*t);
   float b=lut.noise(-z*1.33f+.23f*t, x*1.33f+.16f*t);
   float f=lut.noise(4.5f*x+.19f*t,-4.5f*z+.33f*t);
   float u=1.18f*x+.43f*n+.106f*f;
   float v=1.27f*z+.41f*b+.112f*f;
   auto cell=lut.sample(u,v);
   float shimmer=lut.noise(9*x-.52f*t,9*z+.59f*t);
   float h=cell.line-.30f*cell.n-.065f*f+.046f*shimmer;
   if(level < 1.f){
     float remaining=level-(.50f+.77f*n+.22f*b);
     if(remaining<=0.f)return false;
     h=min(h,remaining*6.f);
   }
   float yellow=clip(1.0f-5.8f*h+f*.42f);
   float ruby=clip((h-.19f)*4.45f);
   float crust=clip((h-.34f-.16f*cell.rock)*23.f);
   float heat=clip(1.0f-h*3.1f+.24f*b);
   float flares=clip((yellow-.72f)*3.9f);
   float plate=clip(2.4f*(h-.43f));
   c={255-44*ruby-60*crust-38*plate+cell.rock*25,
      52+69*heat+77*yellow+42*flares-26*ruby-7*crust+13*f,
      5+14*yellow+71*flares+21*ruby+12*crust};
   float haze=clip((distance-6.f)*.038f);
   c=c*(1-haze)+V{248,135,90}*haze;
   return true;
 }
};

struct Frame{
 Magma lava;
 int W,H;
 V cam,r,u,d,light,lr,lu,center,col;
 float foc,emit;
 P *gb;
 float *depth;
 vector<float> sm;
 bool shadow;
 VP vv[2048];
 int nv;
 VP push(V p,V n){
   V v=p-cam;float z=v.dot(d),k=1.f/max(z,0.06f);
   V a=p-center;
   return {{W*.5f+foc*k*v.dot(r),H*.5f-foc*k*v.dot(u),k},n,{S/2+a.dot(lr),S/2+a.dot(lu),10.f+a.dot(light)},{v.dot(r),v.dot(u),z}};
 }
 template<bool sh> inline void raster(const VP&va,const VP&vb,const VP&vc){
   const V &a=sh?va.s:va.p,&b=sh?vb.s:vb.p,&c=sh?vc.s:vc.p;
   const int w=sh?S:W,h=sh?S:H;
   const int x0=max(0,(int)ceilf(min({a.x,b.x,c.x}))),x1=min(w-1,(int)floorf(max({a.x,b.x,c.x})));
   if(x1<x0)return;
   const int y0=max(0,(int)ceilf(min({a.y,b.y,c.y}))),y1=min(h-1,(int)floorf(max({a.y,b.y,c.y})));
   if(y1<y0)return;
   V f=b-a,g=c-a;
   float det=f.x*g.y-f.y*g.x;
   if(fabsf(det)<1e-5f)return;
   float du=g.y/det,dv=-f.y/det,eu=-g.x/det,ev=f.x/det;
   float *D=sh?sm.data():depth;
   for(int y=y0;y<=y1;++y){
     float v0=(y-a.y)*ev,u0=(y-a.y)*eu;
     int idx=y*w+x0;
     for(int x=x0;x<=x1;++x,++idx){
       float m=(x-a.x)*du+u0,n=(x-a.x)*dv+v0;
       if(m<-.00001f||n<-.00001f||m+n>1.00001f)continue;
       float iz=a.z+m*f.z+n*g.z;
       if(iz<=D[idx])continue;
       D[idx]=iz;
       if(!sh)gb[idx]={va.n+(vb.n-va.n)*m+(vc.n-va.n)*n,col,emit};
     }
   }
 }
 inline void triangle(int a,int b,int c){
   if(shadow)raster<true>(vv[a],vv[b],vv[c]);
   constexpr float zn=.095f;
   if(vv[a].eye.z<zn||vv[b].eye.z<zn||vv[c].eye.z<zn){
     if(vv[a].eye.z<zn&&vv[b].eye.z<zn&&vv[c].eye.z<zn)return;
     VP poly[5];int n=0,idx[]={a,b,c,a};
     for(int i=0;i<3;i++){
       const VP &p=vv[idx[i]],&q=vv[idx[i+1]];
       bool ok=p.eye.z>=zn;
       if(ok)poly[n++]=p;
       if(ok!=(q.eye.z>=zn)){
         float s=(zn-p.eye.z)/(q.eye.z-p.eye.z);
         V pt=p.eye+(q.eye-p.eye)*s;
         poly[n++]={{W*.5f+foc*pt.x/zn,H*.5f-foc*pt.y/zn,1.f/zn},p.n+(q.n-p.n)*s,{},pt};
       }
     }
     for(int k=2;k<n;k++)raster<false>(poly[0],poly[k-1],poly[k]);
     return;
   }
   raster<false>(vv[a],vv[b],vv[c]);
 }
 void strip(int j0,int w,int h){
   for(int j=0;j<h-1;j++)for(int i=0;i<w-1;i++){
     int a=j0+j*w+i;triangle(a,a+w,a+1);triangle(a+w,a+1,a+w+1);
   }
 }
 void draw(const O& o){
    if(o.type==3){lava={o.a,o.b,o.c};return;}
    auto m=o.m;
    col=o.col;emit=o.emit;nv=0;
    V H0={o.a*.5f,o.b*.5f,o.c*.5f},T={m[0][3],m[1][3],m[2][3]};
    V X={m[0][0],m[1][0],m[2][0]},Y={m[0][1],m[1][1],m[2][1]},Z={m[0][2],m[1][2],m[2][2]};
    V ix=X*(1.f/(X.dot(X)+1e-16f)),iy=Y*(1.f/(Y.dot(Y)+1e-16f)),iz=Z*(1.f/(Z.dot(Z)+1e-16f));
    float diam=max({o.a,o.b,o.c})*sqrtf(max({X.dot(X),Y.dot(Y),Z.dot(Z)}));
    float z=(T-cam).dot(d);
    if(z< -diam)return;
    shadow=!emit&&T.y<5.8f&&diam<10.5f&&T.z>-2.96f;
    float px=diam*foc/max(z,.1f);
    if(diam<1.e-6)return;
    auto put=[&](V p,V n){
      vv[nv++]=push(T+X*p.x+Y*p.y+Z*p.z,(ix*n.x+iy*n.y+iz*n.z).norm());
    };
    if(o.type==0){
      float b=max(0.f,min({o.r,H0.x,H0.y,H0.z}));
      int steps=b<.0002?0:px<55?1:px<170?2:4;
      for(int f=0;f<3;f++)for(int sg=-1;sg<=1;sg+=2){
        int l=(f+1)%3,k=(f+2)%3,wd=2*steps+2,base=nv;
        V a={};a[f]=sg;
        for(int i=0;i<wd;i++)for(int j=0;j<wd;j++){
          V n=a,pt={};pt[f]=sg*(H0[f]-b);
          auto place=[&](int h,int q){
            int s=q<=steps?-1:1;
            pt[h]=s*(H0[h]-b);
            if(steps)n[h]=s*(1.f-(float)min(q,wd-1-q)/steps);
          };
          place(l,i);place(k,j);
          n=n.norm();put(pt+n*b,n);
        }strip(base,wd,wd);
      }
    }else{
      int L=px<15?8:px<45?12:px<120?16:px<270?24:px<500?32:44;
      float sn[64],cs[64];for(int i=0;i<=L;i++){float a=(2*M_PI*i)/L;sn[i]=sinf(a);cs[i]=cosf(a);}
      if(o.type==1){
        int M=L/2;
        for(int j=0;j<=M;j++){
          float a=M_PI*(float(j)/M-.5f),y=sinf(a),k=cosf(a);
          for(int i=0;i<=L;i++){
            V n={k*cs[i],y,k*sn[i]};
            put(n*H0,{n.x/(o.a+1e-9f),n.y/(o.b+1e-9f),n.z/(o.c+1e-9f)});
          }
        }strip(0,L+1,M+1);
      }else{
        for(int j=0;j<2;j++)for(int i=0;i<=L;i++){
          float rd=j?o.c:o.a;
          put({cs[i]*rd,(j-.5f)*o.b,sn[i]*rd},{cs[i],(o.a-o.c)/max(o.b,.0001f),sn[i]});
        }strip(0,L+1,2);
        for(int j=0;j<2;j++){
          float rd=j?o.c:o.a;if(rd<1e-6)continue;
          V n={0.f,float(j*2-1),0.f};int b=nv;
          put({0,(j-.5f)*o.b,0},n);
          for(int i=0;i<=L;i++)put({cs[i]*rd,(j-.5f)*o.b,sn[i]*rd},n);
          for(int i=0;i<L;i++)triangle(b,b+i+1,b+i+2);
        }
      }
    }
 }
 void render(int w,int h,const float *c,const O*o,int count,unsigned char *out){
   W=w;H=h;cam={c[0],c[1],c[2]};center={c[3],c[4],c[5]};d=(center-cam).norm();r=d.cross({0,1,0}).norm();u=r.cross(d);
   float cr=cosf(c[7]),sr=sinf(c[7]);V rr=r*cr+u*sr;u=u*cr-r*sr;r=rr;
   foc=c[6];float focus=c[8],night=c[9],dof=c[10];
   if(night<-10){lava.time=-night-11.f; lava.water=-1.05f; lava.level=1.0f; night=.035f;}
   light=V{-.55f,.89f,.52f}.norm();lr=light.cross({0,1,0}).norm()*(S/8.f);lu=lr.cross(light);
   sm.assign(S*S,0.f);int n=W*H;
   gb=new P[n];depth=new float[n]();
   for(int k=0;k<count;k++)draw(o[k]);
   V *tmp=new V[n];
   float *radius=new float[n];float factor=H/1280.f;
   int sx[]={4,2,-4,-1,7,9,-7,-12,16,19,-12,-23,34,-29,-38,12};
   int sy[]={1,-4,-2,5,7,-6,-10,5,15,-18,-20,11,6,36,-25,-42};
   for(int i=0;i<16;i++){sx[i]=round(sx[i]*factor);sy[i]=round(sy[i]*factor);}
   V sky={112,199,251};
   V key=V{1,1,1}*(1-night)+V{.61f,.76f,.99f}*night;
   V rim=V{.26f,.75f,1.f}*night+V{1.f,.88f,.58f}*(1-night);
   V frontRim=V{.76f,.64f,1}.norm();
   for(int y=0;y<H;y++)for(int x=0;x<W;x++){
     int i=y*W+x;
     float iz=depth[i],ux=(x-.5f*W)/foc,uy=(H*.5f-y)/foc;
     V v=d+r*ux+u*uy;
     if(lava.level>0.f && v.y<-.00001f && cam.y>lava.water){
       float k=(lava.water-cam.y)/v.y;
       if(k*iz<1.f&&k<34.f){
         V p=cam+v*k,c;
         if(lava.surface(p.x,p.z,k,c)){
            // The liquid brightens where objects pierce the surface.
            float rim=iz&&gb[i].n.y<.76f&&(cam.y-lava.water)*iz+v.y>-.025f*iz?clip(1.f-(1.f-k*iz)*k*5.4f):0.f;
            if(y>=8&&x>=8&&x+8<W){
              for(int j:{-8,-4,-1}){
                if((cam.y-lava.water)*depth[i+W*j]+v.y-j*u.y/foc <= 0.f) continue;
                float contact=clip(1.f-fabsf(1.f-k*depth[i+W*j])*k*4.f);
                rim=max(rim,contact*(1.f+j*.093f));
              }
            }
            c=c+V{125,109,26}*rim;
            tmp[i]=c*(1.f-.095f*(ux*ux+uy*uy));
            radius[i]=min(4.5f,max(0.f,(abs(1.f-focus/k)-.19f)*dof*.62f))*factor;
            continue;
         }
       }
     }
     if(!iz){tmp[i]=sky*key;radius[i]=4*factor; continue;}
     float z=1.f/iz;
     radius[i]=min(7.f,max(.0f,(abs(1.f-iz*focus)-.12f)*dof))*factor;
     auto &q=gb[i];V N=q.n.norm();
     V C=q.c;
     if(!q.e){
       V view=v.norm()*-1;
       float f=max(0.f,N.dot(view)),diff=N.dot(light);
       V rel=cam-center+v*z;
       int tx=roundf(S*.5f+rel.dot(lr)),ty=roundf(S*.5f+rel.dot(lu));
       float tz=10.f+rel.dot(light)+.018f+.025f*(1.f-clip(diff));
       float shadow=0;
       if(tx>2&&ty>2&&tx<S-3&&ty<S-3&&diff>0){
         float *s=&sm[ty*S+tx];
         for(int l=-2;l<=2;l++)for(int j=-2;j<=2;j++)shadow+=s[S*l+j]>tz?.04f:0;
       }
       float ao=0;
       float nx=N.dot(r),ny=-N.dot(u),nz=-N.dot(v);
       for(int l=0;l<16;l++){
         int xx=x+sx[l],yy=y+sy[l];if(xx<0||xx>=W||yy<0||yy>=H)continue;
         float k=depth[yy*W+xx];if(k<.0001f)continue;
         float dz=(z*k-1.f)*foc;float dist=dz*dz+sx[l]*sx[l]+sy[l]*sy[l]+.01f;
         float da=(nx*sx[l]+ny*sy[l]+nz*dz)*1.f/sqrtf(dist);
         ao+=max(0.f,da-.085f)*max(0.f,1.f-dist/(14500*factor*factor));
       }
       ao=max(.47f,1.f-ao*.063f);
       float lam=clip(diff*.78f+.22f)*(1.f-.70f*shadow);
       float fres=1.f-f;fres*=fres;
       float sheen=clip(N.dot((view+light).norm()));sheen*=sheen;sheen*=sheen;sheen*=sheen;sheen*=sheen;sheen*=sheen;
       float back=clip(N.dot(frontRim)*.8f+.17f);
       float edge=clip(N.y*.62f+N.x*.62f+.25f);
       float base=.735f+.095f*N.y+.072f*back;
       C=(C*(base+.32f*lam)+V{18,13,9}*(lam*.65f+sheen*(1.f-shadow))+V{3,5,12}*(1-lam))*key;
       C=(C+rim*(fres*(12+edge*65)))*ao;
       if(lava.level>0.f){
         float height=cam.y+v.y*z-lava.water;
         float k=clip(1.f-height*.68f);
         float glow=k*k*(.53f-N.y*.42f)*lava.level;
         C=C+V{94.f,31.f,3.f}*glow;
       }
       float fog=min(.21f,max(0.f,(z-focus-1)*.025f));
       C=C*(1-fog)+V{169,190,224}*key*fog;
     }
     float vignette=1.f-.19f*(ux*ux+uy*uy);
     tmp[i]=C*vignette;
   }
   delete[] gb;delete[] depth;
   V *tmp2=new V[n];
   for(int pass=0;pass<2;pass++){
     int st=pass?W:1;
     for(int y=0;y<H;y++)for(int x=0;x<W;x++){
       int i=y*W+x;
       int bw=roundf(radius[i]);V col=tmp[i];
       if(bw){
         int a=pass?y:x,b=(pass?H:W)-a-1;
         a=min(bw,a);b=min(bw,b);
         for(int j=1;j<=a;j++)col=col+tmp[i-j*st];
         for(int j=1;j<=b;j++)col=col+tmp[i+j*st];
         col=col*(1.f/(a+b+1));
       }tmp2[i]=col;
     }swap(tmp,tmp2);
   }
   for(int i=0;i<n;i++)for(int j=0;j<3;j++)out[i*3+j]=(unsigned char)min(255.f,max(0.f,tmp[i][j]*1.042f-3.5f));
   delete[] tmp;delete[] tmp2;delete[] radius;
 }
};
extern "C" void drawframe(int w,int h,float*c,O*o,int n,unsigned char *out){Frame f;f.render(w,h,c,o,n,out);}

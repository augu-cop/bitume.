// Passe « cinéma » : reflets écran (route mouillée, Seine, flaques), rayons de soleil,
// diffusion de la lumière dans l'air, flou de mouvement caméra. Tout en HDR, avant le bloom.
import {THREE} from './util.js';import {Pass,FullScreenQuad} from 'three/addons/postprocessing/Pass.js';
const VS='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const LIN=`uniform sampler2D dT;uniform mat4 iP,P,vW;uniform vec2 nf;
float lz(vec2 q){float d=texture2D(dT,q).x;return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}
vec3 vp(vec2 q){float z=lz(q);return vec3((q*2.-1.)*vec2(iP[0][0],iP[1][1])*z,-z);}
float hh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+1.),f.x),f.y);}`;
export class CinePass extends Pass{
 constructor(cam,w,h,q){super();this.cam=cam;this.q=q;const o={minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false,type:THREE.HalfFloatType};
  this.s=new THREE.WebGLRenderTarget(1,1,o);this.a=new THREE.WebGLRenderTarget(1,1,o);this.setSize(w,h);
  const U=this.U={dT:{value:null},cT:{value:null},iP:{value:new THREE.Matrix4()},P:{value:new THREE.Matrix4()},vW:{value:new THREE.Matrix4()},nf:{value:new THREE.Vector2()},px:{value:new THREE.Vector2()},tt:{value:0},wet:{value:0},sun:{value:new THREE.Vector3(0,1,0)},sunUV:{value:new THREE.Vector3()},sunC:{value:new THREE.Color()},shaft:{value:0},ins:{value:0},pVP:{value:new THREE.Matrix4()},mb:{value:0},sT:{value:null},aT:{value:null},hpx:{value:new THREE.Vector2()},ssr:{value:q>1?1:0},dbg:{value:0},oT:{value:null},fl:{value:0},cover:{value:0},Lv:{value:1},useAO:{value:0}};
  const mk=f=>new THREE.ShaderMaterial({uniforms:U,vertexShader:VS,fragmentShader:'varying vec2 u;uniform vec2 px,hpx;uniform float dbg,tt,wet,shaft,ins,mb,ssr;uniform vec3 sun,sunUV,sunC;uniform sampler2D cT,sT,aT,oT;uniform float useAO,fl,cover,Lv;uniform mat4 pVP;'+LIN+f,depthTest:false,depthWrite:false});
  const N=[0,0,28,40][q]||28;
  // 1) reflets : on suit le rayon réfléchi dans l'image jusqu'à toucher quelque chose
  this.mS=mk(`void main(){gl_FragColor=vec4(0.);float d0=texture2D(dT,u).x;if(d0>.99999)return;vec3 p=vp(u);float dist=-p.z;if(dist>320.){gl_FragColor.a=.05;return;}
  vec3 wp=(vW*vec4(p,1.)).xyz;float water=step(wp.y,-3.2);
  vec3 r_=vp(u+vec2(px.x,0.))-p,l_=p-vp(u-vec2(px.x,0.)),t_=vp(u+vec2(0.,px.y))-p,b_=p-vp(u-vec2(0.,px.y));vec3 X=abs(r_.z)<abs(l_.z)?r_:l_,Y=abs(t_.z)<abs(b_.z)?t_:b_;vec3 n=normalize(cross(X,Y));vec3 nw=(vW*vec4(n,0.)).xyz;
  float up=smoothstep(.86,.97,nw.y);if(up<.01){gl_FragColor.a=.1;return;}
  float k=water>.5?.92:mix(.09,.95,wet)*(1.-cover)*(1.-smoothstep(.35,.9,wp.y));if(k<.01){gl_FragColor.a=.15;return;}
  // petites vagues sur l'eau, grain de l'enrobé ailleurs
  vec2 g=wp.xz;vec2 wv=water>.5?vec2(sin(g.x*.9+tt*1.3)+sin(g.y*1.7-tt*1.1+g.x*.4),cos(g.y*.8+tt*1.2)+sin(g.x*1.9+g.y*.6+tt*1.6))*.035:((vec2(vn(g*.9),vn(g*.9+17.))-.5)*.7+(vec2(vn(g*3.1+5.),vn(g*3.1+29.))-.5)*.5)*mix(.05,.018,wet);
  nw=normalize(vec3(wv.x,1.,wv.y));n=(vec4(nw,0.)*vW).xyz;n=normalize(n);
  vec3 v=normalize(p),r=reflect(v,n);float fr=.04+.96*pow(1.-max(dot(-v,n),0.),5.);
  float j=hh(gl_FragCoord.xy),t=.15+.25*j,st=.22,hit=0.;vec2 s=u;float tH=0.;
  for(int i=0;i<${N};i++){vec3 q=p+r*t;if(q.z>-nf.x)break;vec4 c=P*vec4(q,1.);s=c.xy/c.w*.5+.5;if(s.x<0.||s.x>1.||s.y<0.||s.y>1.)break;float zs=lz(s),dz=-q.z-zs;
   if(dz>0.&&dz<max(.6,t*.09)){float a=t-st,b=t;for(int k=0;k<5;k++){float m=(a+b)*.5;vec3 qm=p+r*m;vec4 cm=P*vec4(qm,1.);vec2 sm=cm.xy/cm.w*.5+.5;if(-qm.z-lz(sm)>0.)b=m;else a=m;s=sm;}hit=1.;tH=b;break;}
   t+=st;st*=${q>2?'1.11':'1.15'};}
  if(hit<.5){gl_FragColor.a=.2;return;}if(texture2D(dT,s).x>.99999){gl_FragColor.a=.25;return;}
  vec2 e=min(s,1.-s);float f=smoothstep(0.,.07,min(e.x,e.y))*(1.-smoothstep(60.,110.,tH))*smoothstep(-.2,.15,-r.z+.3)*up*(1.-smoothstep(220.,320.,dist));
  vec3 col=min(texture2D(cT,s).rgb,vec3(12.));float A=clamp(k*fr*f*1.15,0.,.95);gl_FragColor=vec4(col*A,A);}`);
  // 2) rayons de soleil : le ciel autour du soleil est étiré vers le soleil
  this.mA=mk(`void main(){vec2 dl=(sunUV.xy-u);float L=length(dl);vec2 st=dl/40.;vec2 q=u+st*hh(gl_FragCoord.xy+fract(tt*3.)*57.);float s=0.,w=1.;
  for(int i=0;i<40;i++){float sky=step(.99999,texture2D(dT,q).x);vec2 o=(q-sunUV.xy)*vec2(px.y/px.x,1.);float c=exp(-dot(o,o)*55.);s+=sky*c*w;w*=.965;q+=st;}
  gl_FragColor=vec4(sunC*s/40.*shaft*smoothstep(1.6,.2,L),1.);}`);
  // 3) assemblage : flou de mouvement, reflets, diffusion, rayons
  this.mC=mk(`void main(){float d=texture2D(dT,u).x;vec3 p=vp(u);float dist=d>.99999?3000.:-p.z;vec3 c=texture2D(cT,u).rgb;
  if(mb>0.){vec3 w=(vW*vec4(p,1.)).xyz;vec4 pc=pVP*vec4(w,1.);vec2 pu=pc.xy/pc.w*.5+.5;vec2 vel=(u-pu)*mb*smoothstep(7.,16.,dist);float l=length(vel);if(l>.035)vel*=.035/l;
   if(l>.0012&&pc.w>0.){vec3 a=c;float ws=1.;for(int i=1;i<8;i++){vec2 q=u-vel*(float(i)/7.-.35);float dq=texture2D(dT,q).x;float zq=nf.x*nf.y/(nf.y-dq*(nf.y-nf.x));float k=dq>.99999||zq>8.?1.:0.;a+=texture2D(cT,q).rgb*k;ws+=k;}c=a/ws;}}
  if(useAO>.5){float a=texture2D(oT,u).x;a=a*a*.55+a*.45;float l=dot(c,vec3(.3,.6,.1));a=mix(a,1.,smoothstep(1.1,2.6,l));c*=mix(vec3(a),vec3(1.)-(1.-a)*vec3(.96,1.,1.04),.5);}
  if(cover>.01&&d<.99999&&dist<600.){vec3 r_=vp(u+vec2(px.x,0.))-p,l_=p-vp(u-vec2(px.x,0.)),t_=vp(u+vec2(0.,px.y))-p,b_=p-vp(u-vec2(0.,px.y));vec3 X=abs(r_.z)<abs(l_.z)?r_:l_,Y=abs(t_.z)<abs(b_.z)?t_:b_;vec3 nw=(vW*vec4(normalize(cross(X,Y)),0.)).xyz;vec3 wq=(vW*vec4(p,1.)).xyz;
   float nz=vn(wq.xz*.7)*.6+vn(wq.xz*3.3)*.4;float k=smoothstep(.55,.85,nw.y)*smoothstep(.15+.6*(1.-cover),.35+.6*(1.-cover),nz+cover*.35)*step(-3.,wq.y);float l=dot(c,vec3(.3,.59,.11));vec3 sn=vec3(.88,.9,.96)*Lv*mix(.32,1.,smoothstep(.015,.11,l));c=mix(c,sn+c*.18,k*min(cover*1.4,1.)*(.82+.18*vn(wq.xz*1.9+3.)));}
  if(ssr>.5){vec4 s=texture2D(sT,u)*.2;for(int i=1;i<5;i++){float f=float(i),w=.2*exp(-f*f*.09);s+=(texture2D(sT,u+hpx*vec2(.35,1.7)*f)+texture2D(sT,u-hpx*vec2(.35,1.7)*f))*w;}s/=.2+.4*(exp(-.09)+exp(-.36)+exp(-.81)+exp(-1.44));c=mix(c,s.rgb/max(s.a,1e-3)*step(.001,s.a),clamp(s.a,0.,.95));}
  if(d<.99999){vec3 vd=normalize((vW*vec4(p,0.)).xyz);float mu=dot(vd,sun);float g=.72,ph=(1.-g*g)/pow(1.+g*g-2.*g*mu,1.5)*.08;c+=sunC*(ph+.035)*ins*(1.-exp(-dist*.0022));}
  if(shaft>.001)c+=texture2D(aT,u).rgb; if(fl>.001&&sunUV.z>0.&&sunUV.x>-.05&&sunUV.x<1.05&&sunUV.y>-.05&&sunUV.y<1.05){float as=px.y/px.x,v=0.;for(int i=0;i<9;i++){vec2 o=vec2(mod(float(i),3.)-1.,floor(float(i)/3.)-1.)*.012;v+=step(.99999,texture2D(dT,clamp(sunUV.xy+o,0.,1.)).x);}v=v/9.*fl;vec2 ax=.5-sunUV.xy;vec3 f=vec3(0.);
  for(int i=0;i<5;i++){float g=float(i)*.45+.55;vec2 o=(u-(sunUV.xy+ax*g*2.))*vec2(as,1.);float r=length(o),R=.02+.035*fract(float(i)*.37+.2);vec3 col=mix(vec3(1.,.55,.25),vec3(.35,.6,1.),fract(float(i)*.61));f+=col*smoothstep(R,R*.55,r)*.05+col*smoothstep(R*1.08,R,r)*smoothstep(R*.8,R,r)*.035;}
  vec2 o=(u-sunUV.xy)*vec2(as,1.);float r=length(o),an=atan(o.y,o.x);f+=vec3(1.,.86,.66)*(exp(-r*r*60.)*.35+pow(abs(cos(an*3.)),60.)*exp(-r*7.)*.22+pow(abs(cos(an*7.+.4)),90.)*exp(-r*10.)*.12);
  vec2 hp=(u-.5)*vec2(as,1.);float hr=length((u-(sunUV.xy+ax*2.))*vec2(as,1.));f+=vec3(.6,.75,1.)*smoothstep(.04,0.,abs(hr-.42))*.016;c+=f*v*2.2;}
 c=max(c,0.);if(c.r!=c.r||c.g!=c.g)c=vec3(0.);if(dbg>2.5)c=vec3(fract(lz(u)/20.));else if(dbg>.5)c=dbg>1.5?texture2D(sT,u).rgb:vec3(texture2D(sT,u).a);gl_FragColor=vec4(c,1.);}`);
  this.fq=new FullScreenQuad(this.mS);this.prev=new THREE.Matrix4();this.pp=new THREE.Vector3(1e9,0,0);this.dT=null}
 setSize(w,h){this.w=w;this.h=h;const a=Math.max(1,w>>1),b=Math.max(1,h>>1);this.s.setSize(a,b);this.a.setSize(a,b);if(this.U){this.U.hpx.value.set(1/a,1/b)}}
 render(ren,wb,rb){const U=this.U,c=this.cam,D=this.dT||rb.depthTexture;if(!D)return;U.dT.value=D;U.cT.value=rb.texture;U.iP.value.copy(c.projectionMatrixInverse);U.P.value.copy(c.projectionMatrix);U.vW.value.copy(c.matrixWorld);U.nf.value.set(c.near,c.far);U.px.value.set(1/this.w,1/this.h);
  const VP=new THREE.Matrix4().multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse);if(c.position.distanceTo(this.pp)>6)this.prev.copy(VP);this.pp.copy(c.position);U.pVP.value.copy(this.prev);this.prev.copy(VP);
  const go=(m,t)=>{this.fq.material=m;ren.setRenderTarget(t);this.fq.render(ren)};
  if(U.ssr.value>.5)go(this.mS,this.s);U.sT.value=this.s.texture;
  if(U.shaft.value>.001)go(this.mA,this.a);U.aT.value=this.a.texture;
  go(this.mC,this.renderToScreen?null:wb)}
 // soleil à l'écran
 sunScreen(dir){const c=this.cam,v=new THREE.Vector3().copy(c.position).addScaledVector(dir,2000).project(c);const fw=c.getWorldDirection(new THREE.Vector3()).dot(dir);this.U.sunUV.value.set(v.x*.5+.5,v.y*.5+.5,fw);return fw}
 dispose(){this.s.dispose();this.a.dispose();for(const m of[this.mS,this.mA,this.mC])m.dispose();this.fq.dispose()}}

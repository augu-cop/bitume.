import * as THREE from 'three';
export {THREE};
// garde-fou : aucune matière ne peut écrire une valeur invalide ou infinie (un seul pixel suffisait à noircir l'écran)
export const SAFE=v=>`if(any(equal((floatBitsToUint(${v})>>23)&uvec3(255u),uvec3(255u))))${v}=vec3(0.);${v}=min(max(${v},vec3(0.)),vec3(60.));`;
THREE.ShaderChunk.opaque_fragment+='\n{vec3 sf=gl_FragColor.rgb;'+SAFE('sf')+'gl_FragColor.rgb=sf;}';
export const G={time:0,hour:18.6,night:0,wet:0,rain:0,cars:[],peds:[],lamps:[],cols:[],q:2,money:150,shake:0};
export function RNG(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const clamp=(v,a,b)=>v<a?a:v>b?b:v, lerp=(a,b,t)=>a+(b-a)*t, rand=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a), pick=a=>a[Math.random()*a.length|0];
export const ad=(a,b)=>{let d=(b-a)%(Math.PI*2);if(d>Math.PI)d-=Math.PI*2;if(d<-Math.PI)d+=Math.PI*2;return d};
export const dist=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z), V=(x,z)=>({x,z}), damp=(a,b,k,dt)=>lerp(a,b,1-Math.exp(-k*dt));
export const smooth=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const _c=new THREE.Color();
export const col=h=>{_c.set(h);return[_c.r,_c.g,_c.b]};
// constructeur de géométrie fusionnée
export class GB{
 constructor(){this.p=[];this.n=[];this.u=[];this.c=[];this.i=[]}
 quad(a,b,c,d,uv,k){const s=this.p.length/3,x1=b[0]-a[0],y1=b[1]-a[1],z1=b[2]-a[2],x2=d[0]-a[0],y2=d[1]-a[1],z2=d[2]-a[2];
  let nx=y1*z2-z1*y2,ny=z1*x2-x1*z2,nz=x1*y2-y1*x2;const l=Math.hypot(nx,ny,nz)||1;nx/=l;ny/=l;nz/=l;
  for(const q of[a,b,c,d]){this.p.push(q[0],q[1],q[2]);this.n.push(nx,ny,nz);this.c.push(k[0],k[1],k[2])}
  this.u.push(uv[0],uv[1],uv[2],uv[1],uv[2],uv[3],uv[0],uv[3]);this.i.push(s,s+1,s+2,s,s+2,s+3)}
 tri(a,b,c,k){this.quad(a,b,c,c,[0,0,1,1],k)}
 // mur : normale = droite de p->q
 wall(p,q,y0,y1,uv,k,y0b){this.quad([p.x,y0,p.z],[q.x,y0,q.z],[q.x,y1,q.z],[p.x,y1,p.z],uv,k)}
 poly(P,y,k,s=.1){const b=this.p.length/3;for(const q of P){this.p.push(q.x,y,q.z);this.n.push(0,1,0);this.c.push(k[0],k[1],k[2]);this.u.push(q.x*s,q.z*s)}
  for(let i=1;i<P.length-1;i++)this.i.push(b,b+i+1,b+i)}
 // boite orientée : centre, demi-tailles, angle a (axe local x = (cos,sin))
 box(x,y0,z,hx,y1,hz,a,k,s=0){const c=Math.cos(a),n=Math.sin(a),P=[[-hx,-hz],[hx,-hz],[hx,hz],[-hx,hz]].map(([u,v])=>V(x+u*c-v*n,z+u*n+v*c));
  for(let i=0;i<4;i++){const A=P[i],B=P[(i+1)%4],L=dist(A,B);this.wall(B,A,y0,y1,s?[0,y0*s,L*s,y1*s]:[0,0,1,1],k)}
  this.quad([P[3].x,y1,P[3].z],[P[2].x,y1,P[2].z],[P[1].x,y1,P[1].z],[P[0].x,y1,P[0].z],[0,0,s?hx*2*s:1,s?hz*2*s:1],k);
  if(y0>1)this.quad([P[0].x,y0,P[0].z],[P[1].x,y0,P[1].z],[P[2].x,y0,P[2].z],[P[3].x,y0,P[3].z],[0,0,1,1],k)}
 // tronc de pyramide / cône à n côtés
 cone(x,y0,z,r0,y1,r1,n,k,a0=0){for(let i=0;i<n;i++){const a=a0+i/n*6.28318,b=a0+(i+1)/n*6.28318,ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b);
  this.quad([x+cb*r0,y0,z+sb*r0],[x+ca*r0,y0,z+sa*r0],[x+ca*r1,y1,z+sa*r1],[x+cb*r1,y1,z+sb*r1],[i/n,0,(i+1)/n,1],k)}
  if(n>=7){const st=this.n.length-n*12,h=y1-y0||1e-6,sl=(r0-r1)/h;for(let i=st;i<this.n.length;i+=3){const X=this.p[i]-x,Z=this.p[i+2]-z,l=Math.hypot(X,Z)||1,m=Math.hypot(1,sl);this.n[i]=X/l/m;this.n[i+1]=sl/m;this.n[i+2]=Z/l/m}}
  if(r1>.05){const P=[];for(let i=0;i<n;i++){const a=a0+i/n*6.28318;P.push(V(x+Math.cos(a)*r1,z+Math.sin(a)*r1))}this.poly(P,y1,k)}}
 dome(x,y,z,r,h,n,k){const st=this.n.length;for(let j=0;j<6;j++){const a=j/6*1.5708,b=(j+1)/6*1.5708;this.cone(x,y+Math.sin(a)*h,z,Math.cos(a)*r,y+Math.sin(b)*h,Math.max(.04,Math.cos(b)*r),n,k)}if(n>=7)for(let i=st;i<this.n.length;i+=3){const X=(this.p[i]-x)/(r*r),Y=(this.p[i+1]-y)/(h*h),Z=(this.p[i+2]-z)/(r*r),l=Math.hypot(X,Y,Z)||1;this.n[i]=X/l;this.n[i+1]=Y/l;this.n[i+2]=Z/l}}
 beam(a,b,w,k){const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),d=B.clone().sub(A).normalize(),u=(Math.abs(d.y)>.9?new THREE.Vector3(1,0,0):new THREE.Vector3(0,1,0)).cross(d).normalize().multiplyScalar(w/2),v=d.clone().cross(u);
  const q=(o,s,t)=>[o.x+u.x*s+v.x*t,o.y+u.y*s+v.y*t,o.z+u.z*s+v.z*t],S=[[-1,-1],[1,-1],[1,1],[-1,1]];
  for(let i=0;i<4;i++){const m=S[i],n=S[(i+1)%4];this.quad(q(A,...m),q(A,...n),q(B,...n),q(B,...m),[0,0,1,1],k)}
  this.quad(q(B,-1,-1),q(B,1,-1),q(B,1,1),q(B,-1,1),[0,0,1,1],k)}
 geo(){const n=this.n;for(let i=0;i<n.length;i+=3)if(!(Math.abs(n[i])+Math.abs(n[i+1])+Math.abs(n[i+2])>.01)){n[i]=0;n[i+1]=1;n[i+2]=0}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(this.n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(this.u,2));g.setAttribute('color',new THREE.Float32BufferAttribute(this.c,3));g.setIndex(this.i);return g}
 // version compacte pour la ville (jamais fusionnée ensuite)
 geoC(){const n=this.n;for(let i=0;i<n.length;i+=3)if(!(Math.abs(n[i])+Math.abs(n[i+1])+Math.abs(n[i+2])>.01)){n[i]=0;n[i+1]=1;n[i+2]=0}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(this.p,3));const nv=n.length/3,N8=new Int8Array(nv*4);for(let i=0;i<nv;i++)for(let j=0;j<3;j++)N8[i*4+j]=Math.round(n[i*3+j]*127);g.setAttribute('normal',new THREE.BufferAttribute(N8,4,true));g.setAttribute('uv',new THREE.Float32BufferAttribute(this.u,2));{const c=this.c;let m=0;for(let i=0;i<c.length;i++)if(c[i]>m)m=c[i];if(m<=1){const U=new Uint16Array(nv*4);for(let i=0;i<nv;i++){for(let j=0;j<3;j++)U[i*4+j]=Math.max(0,Math.round(c[i*3+j]*65535));U[i*4+3]=65535}g.setAttribute('color',new THREE.BufferAttribute(U,4,true))}else g.setAttribute('color',new THREE.Float32BufferAttribute(c,3))}g.setIndex(nv<65536?new THREE.BufferAttribute(new Uint16Array(this.i),1):new THREE.BufferAttribute(new Uint32Array(this.i),1));this.p=this.n=this.u=this.c=this.i=[];return g}
}
export function canvas(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]}
// une fois la texture envoyée à la carte graphique, la copie en mémoire est libérée
const refs=new Map();
export function tex(c,srgb=true,rep=true){const t=new THREE.CanvasTexture(c);refs.set(c,(refs.get(c)||0)+1);t.onUpdate=()=>{t.onUpdate=null;const n=refs.get(c)-1;refs.set(c,n);if(n<=0){refs.delete(c);c.width=c.height=1}};if(srgb)t.colorSpace=THREE.SRGBColorSpace;if(rep)t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;return t}

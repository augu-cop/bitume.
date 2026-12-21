// Halo des réverbères dans l'air humide : chaque lampadaire de la ville devient un point lumineux la nuit
import {THREE,G,clamp} from './util.js';
let pts=null;const U={n:{value:0},h:{value:300}};
export function initGlow(scene,lamps){const n=lamps.length,p=new Float32Array(n*3),s=new Float32Array(n);lamps.forEach((l,i)=>{p.set([l.x,4.35,l.z],i*3);s[i]=Math.random()});
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('sd',new THREE.BufferAttribute(s,1));
 pts=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:U,
  vertexShader:'attribute float sd;uniform float n,h;varying float a;void main(){vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;float d=-m.z;a=n*smoothstep(6.,30.,d)*(1.-smoothstep(1400.,2600.,d))*(.8+.4*sd);gl_PointSize=a>0.?clamp(h*2.6/d,1.5,40.):0.;}',
  fragmentShader:'varying float a;void main(){float r=length(gl_PointCoord-.5)*2.;float k=exp(-r*r*5.)*.55+exp(-r*r*40.)*1.4;gl_FragColor=vec4(vec3(1.,.62,.3)*k*a,1.);}'}));pts.frustumCulled=false;pts.renderOrder=5;scene.add(pts)}
export function glowTick(inside){if(!pts)return;U.n.value=inside?0:clamp((G.night-.3)*1.6,0,1)*(1+G.wet*.4);pts.visible=U.n.value>.01;U.h.value=innerHeight*.5*Math.min(2,devicePixelRatio||1)}

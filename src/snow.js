// Flocons de neige autour de la caméra (l'hiver, par mauvais temps)
import {THREE,G} from './util.js';
let pts=null;const U={t:{value:0},c:{value:new THREE.Vector3()},a:{value:0},h:{value:300}};
export function initSnow(scene){const n=9000,p=new Float32Array(n*3),s=new Float32Array(n);for(let i=0;i<n;i++){p[i*3]=Math.random()*70;p[i*3+1]=Math.random()*36;p[i*3+2]=Math.random()*70;s[i]=Math.random()}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('sd',new THREE.BufferAttribute(s,1));
 pts=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:U,
  vertexShader:`attribute float sd;uniform float t,a,h;uniform vec3 c;varying float al;void main(){vec3 p=position;p.y-=t*(.9+sd*.7);p.x+=sin(t*.7+sd*40.)*.6+t*.35;p.z+=cos(t*.5+sd*23.)*.5;
   p=mod(p-c+vec3(35.,8.,35.),vec3(70.,36.,70.))+c-vec3(35.,8.,35.);vec4 m=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*m;float d=-m.z;al=a*step(sd,a*1.05)*smoothstep(.3,1.5,d)*(1.-smoothstep(25.,34.,d));gl_PointSize=al>0.?clamp(h*(.08+sd*.07)/d,1.5,18.):0.;}`,
  fragmentShader:'varying float al;void main(){float r=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(.92,.94,1.),al*smoothstep(1.,.3,r)*.85);}'}));pts.frustumCulled=false;pts.renderOrder=6;scene.add(pts)}
export function snowTick(cam){if(!pts)return;const a=G.inside?0:G.snow||0;U.a.value=a;pts.visible=a>.02;if(!pts.visible)return;U.t.value=G.time%3000;U.c.value.copy(cam.position);U.h.value=innerHeight*.5*Math.min(2,devicePixelRatio||1)}

// Chiens promenés en laisse par certains passants (modèle animé CC0 / CC-BY 4.0, voir crédits)
import {THREE,G,dist} from './util.js';import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';import * as SU from 'three/addons/utils/SkeletonUtils.js';
let src=null,clips=null,scene=null;export const D=[];const TEINTES=[0x8a5a32,0x2a2420,0xd8c6a2,0x6b6660,0xb07840,0x4a3020,0xefe6d6];
export async function initDogs(s){scene=s;try{const j=await(await fetch('props/chien.json')).json(),bin=Uint8Array.from(atob(j.glb),c=>c.charCodeAt(0));const g=await new GLTFLoader().parseAsync(bin.buffer,'');src=g.scene;clips=g.animations;const b=new THREE.Box3().setFromObject(src),h=b.max.y-b.min.y;src.userData.k=.5/h;
 for(let i=0;i<14;i++){const m=SU.clone(src);m.scale.setScalar(src.userData.k*(.8+Math.random()*.5));const t=TEINTES[i%TEINTES.length];m.traverse(o=>{if(o.isMesh){o.material=o.material.clone();o.material.color.setHex(t);o.material.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n{float l=dot(diffuseColor.rgb,vec3(.3,.59,.11));diffuseColor.rgb=vec3(smoothstep(.0,.5,l))*diffuse*1.6;}')};o.material.customProgramCacheKey=()=>'chien';o.material.roughness=.85;o.castShadow=true;o.frustumCulled=false}});
  const mx=new THREE.AnimationMixer(m),A={};for(const c of clips)A[c.name]=mx.clipAction(c);const lg=new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(),new THREE.Vector3()]);const ls=new THREE.Line(lg,new THREE.LineBasicMaterial({color:0x1a1a1a}));ls.frustumCulled=false;
  m.visible=ls.visible=false;scene.add(m,ls);D.push({m,mx,A,ls,o:null,cur:null,x:0,z:0,h:0,px:0,pz:0})}}catch(e){console.warn('chiens indisponibles')}}
function play(d,n){if(d.cur==n)return;const a=d.A[n]||d.A.Walk;if(!a)return;a.reset().fadeIn(.25).play();if(d.cur&&d.A[d.cur])d.A[d.cur].fadeOut(.25);d.cur=n}
export function dogTick(dt){if(!src)return;const pl=G.player,ins=!!G.inside;for(const d of D){
 if(ins){d.m.visible=d.ls.visible=false;continue}
 const o=d.o;if(!o||o.dead||o.st=='still'||o.st=='flee'||G.peds.indexOf(o)<0||dist(o,pl)>70){d.o=null;d.m.visible=d.ls.visible=false;
  // nouveau maître : un passant qui marche, pas trop près du joueur
  if(Math.random()<.05){const c=G.peds[Math.random()*G.peds.length|0];if(c&&!c.dead&&c.st=='walk'&&!c.role&&!c.dog&&dist(c,pl)>7&&dist(c,pl)<60){d.o=c;c.dog=d;d.x=c.x+Math.cos(c.h)*.8;d.z=c.z-Math.sin(c.h)*.8;d.h=c.h;d.px=d.x;d.pz=d.z}}if(!d.o)continue}
 const w=d.o;const tx=w.x+Math.cos(w.h)*.75+Math.sin(w.h)*.5,tz=w.z-Math.sin(w.h)*.75+Math.cos(w.h)*.5;const dx=tx-d.x,dz=tz-d.z,L=Math.hypot(dx,dz);
 const v=Math.min(L*2.2,4.5);if(L>.05){d.x+=dx/L*v*dt;d.z+=dz/L*v*dt;const hh=Math.atan2(dx,dz);let dh=hh-d.h;dh=Math.atan2(Math.sin(dh),Math.cos(dh));d.h+=dh*Math.min(1,dt*6)}
 if(L>6){d.x=tx;d.z=tz}const sp=Math.hypot(d.x-d.px,d.z-d.pz)/Math.max(dt,1e-3);d.px=d.x;d.pz=d.z;play(d,sp>3?'Run':sp>.25?'Walk':'Survey');d.mx.timeScale=sp>3?1:sp>.25?Math.max(.6,sp/1.1):1;d.mx.update(dt);
 d.m.position.set(d.x,w.y??.14,d.z);d.m.rotation.y=d.h;d.m.visible=d.ls.visible=true;const p=d.ls.geometry.attributes.position;p.setXYZ(0,w.x+Math.cos(w.h)*.28,(w.y||.14)+.85,w.z-Math.sin(w.h)*.28);p.setXYZ(1,d.x+Math.sin(d.h)*.28,(w.y||.14)+.32,d.z+Math.cos(d.h)*.28);p.needsUpdate=true}}

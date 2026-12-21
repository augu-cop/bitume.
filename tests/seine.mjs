// Captures de la Seine depuis les quais : node tests/seine.mjs nom
import {p,end} from './tm.mjs';import fs from 'fs';
const tag=process.argv[2]||'seine';
await p.evaluate(()=>{localStorage.clear();const B=BITUME;B.G.manual=true;B.quality(3);B.go(true);B.G.voices=false;for(let k=0;k<10;k++)B.step(.033)});
const spots=await p.evaluate(()=>{const B=BITUME,W=B.W,o=[];for(const k of['arts','alma','hdv','concorde']){const t=W.T[k];if(!t)continue;let best=null;for(let r=10;r<400&&!best;r+=6)for(let a=0;a<32;a++){const x=t.x+Math.cos(a/32*6.283)*r,z=t.z+Math.sin(a/32*6.283)*r;if(W.isWater(x,z)&&W.isWater(x+30,z)&&W.isWater(x-30,z+30)&&W.ttype(x,z)==0){const dx=x-t.x,dz=z-t.z,L=Math.hypot(dx,dz);best=[x-dx/L*18,z-dz/L*18,Math.atan2(dx,dz)];break}}if(best)o.push(best)}return o.slice(0,3)});
console.log(JSON.stringify(spots));
let i=0;
for(const [x,z,h] of spots)for(const H of [11,19]){
 const u=await p.evaluate(([x,z,h,H])=>{const B=BITUME,G=B.G;B.tp(x,z,h);for(let k=0;k<20;k++){G.hour=H;G.weather=G.cloud=.2;G.snow=0;G.cover=0;G.mist=0;B.step(.033)}B.render(.05);
  const c=B.cam;c.position.set(x,6,z);c.lookAt(x+Math.sin(h)*40,-4,z+Math.cos(h)*40);c.updateMatrixWorld(true);B.W.cull(c.position,900);for(let k=0;k<3;k++)B.comp().render(.01);return document.querySelector('#gl').toDataURL('image/jpeg',.9)},[x,z,h,H]);
 fs.writeFileSync(`shots/${tag}${i++}.jpg`,Buffer.from(u.split(',')[1],'base64'))}
await end();

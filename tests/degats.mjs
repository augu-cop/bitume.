// Captures des dégâts : node tests/degats.mjs
import {p,frame,end} from './tm.mjs';import fs from 'fs';
await p.evaluate(()=>{localStorage.clear();const B=BITUME;B.G.manual=true;B.quality(3);B.go(true);B.G.voices=false;for(let i=0;i<10;i++)B.step(.033)});
console.log(await p.evaluate(()=>{const B=BITUME,G=B.G,K=B.K;const s=B.farRoad(B.W.T.republique);for(const c of[...G.cars])c.remove();B.tp(s.x+Math.sin(s.h)*7,s.z+Math.cos(s.h)*7,s.h+Math.PI);
 const a=new K.Car(B.scene,'v4',s.x,s.z,s.h,{col:'#1f4e8c'});a.mode='parked';const b=new K.Car(B.scene,'v26',s.x+Math.cos(s.h)*4,s.z-Math.sin(s.h)*4,s.h,{});b.mode='parked';
 for(const c of[a,b]){c.near=1;c.lod(false);c.sync&&c.sync(0)}
 const S=Math.sin(s.h),C=Math.cos(s.h);for(const[k,h] of[[1,8],[-.3,7.5],[.6,5]])a.crash(a.x+S*2.4+C*k,a.z+C*2.4-S*k,h);a.crash(a.x+C*1.1,a.z-S*1.1,7);
 b.explode();b.wreckT=1e9;for(let i=0;i<40;i++){G.hour=13;B.step(.033)}b.burn=0;b.fire=0;
 B.tp(s.x+S*7+C*2,s.z+C*7-S*2,s.h+Math.PI);B.view(s.h+Math.PI+.25,.12);for(let i=0;i<5;i++){G.hour=13;B.step(.033)}for(let i=0;i<3;i++)B.render(.05);return 'ok dents='+a.dents+' crk='+!!a.crk+' br='+b.dmgM.userData.u.uBr.value}));
await frame('degats');
await p.evaluate(()=>{const B=BITUME,G=B.G;const a=G.cars.find(c=>c.dents);const S=Math.sin(a.h),C=Math.cos(a.h);B.tp(a.x+S*4.2+C*1.6,a.z+C*4.2-S*1.6,a.h+Math.PI);B.view(a.h+Math.PI+.35,.25);for(let i=0;i<4;i++){G.hour=13;B.step(.033)}const cam=B.cam;cam.position.set(a.x+S*3.4+C*1.4,a.y+1.3,a.z+C*3.4-S*1.4);cam.lookAt(a.x+S*1.2,a.y+.7,a.z+C*1.2);cam.updateMatrixWorld(true);B.comp().render(.01);return document.querySelector('#gl').toDataURL('image/jpeg',.9)}).then(u=>fs.writeFileSync('shots/degats2.jpg',Buffer.from(u.split(',')[1],'base64')));
await end();

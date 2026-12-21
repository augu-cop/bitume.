// planche de véhicules : node v5.mjs "type[:angle[:heure[:dist[:haut]]]],..."
import {p,end} from './tm.mjs';import {execSync} from 'child_process';import fs from 'fs';
p.on('console',m=>m.type()=='log'&&console.log(m.text()));
await p.evaluate(()=>{localStorage.clear();BITUME.G.manual=true;BITUME.quality(2);BITUME.go(true);BITUME.G.voices=false;for(let i=0;i<20;i++)BITUME.step(.033)});await p.waitForTimeout(500);
const A=process.argv[2].split(',');let i=0;for(const a of A){const[k,an=.7,h=14,d=5.6,y=1.5,col='']=a.split(':');const u=await p.evaluate(v=>{const B=BITUME,G=B.G,K=B.K;const C=K.CATALOG;const id=K.TY[v.k]?v.k:C.filter(i=>K.TY[i].cls==v.k.split('#')[0])[+(v.k.split('#')[1]||0)];const s=B.farRoad(B.W.T.republique||B.W.T.troca);B.tp(s.x+14,s.z,0);for(const c of[...G.cars])c.remove();const c=new K.Car(B.scene,id,s.x,s.z,s.h,v.col?{col:v.col}:{});c.mode='parked';for(let i=0;i<10;i++){G.hour=v.h;G.rain=0;G.weather=G.cloud=.2;G.wet=0;B.step(.03)}for(const q of[...G.cars])if(q!=c)q.remove();c.lod(false);c.near=1;c.sync(0);const t=K.TY[id];for(let i=0;i<6;i++)B.render(.04);const cam=B.cam,D=v.d*Math.max(1,t.L/4.3),q=s.h+v.an;cam.position.set(s.x+Math.sin(q)*D,c.y+v.y,s.z+Math.cos(q)*D);cam.lookAt(s.x,c.y+.62*Math.max(1,t.roof/1.5),s.z);cam.fov=42;cam.updateProjectionMatrix();cam.updateMatrixWorld(true);B.W.cull(cam.position,900);B.comp().render(.01);console.log(id,t.n,t.cls,t.b,t.w,t.L.toFixed(2),t.W.toFixed(2),t.roof.toFixed(2),c.pm.geometry.index?c.pm.geometry.index.count/3:0);return document.querySelector('#gl').toDataURL('image/jpeg',.9)},{k,an:+an,h:+h,d:+d,y:+y,col});fs.writeFileSync(`shots/v${i++}.jpg`,Buffer.from(u.split(',')[1],'base64'))}
await end();execSync(`python3 -c "
from PIL import Image
n=${A.length};c=2 if n<7 else 3
W=Image.new('RGB',(c*840,((n+c-1)//c)*472))
for i in range(n): W.paste(Image.open(f'shots/v{i}.jpg').resize((840,472)),(i%c*840,i//c*472))
W.save('shots/z.jpg',quality=88)"`);

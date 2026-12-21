import {p,end} from './ts.mjs';
await p.evaluate(()=>{localStorage.clear();BITUME.G.manual=true;BITUME.quality(0);BITUME.go(true);BITUME.G.voices=false;for(let i=0;i<20;i++)BITUME.step(.033)});
const S=n=>p.evaluate(n=>{for(let i=0;i<n;i++)BITUME.step(.033)},n);
const cas={normal:()=>{},cour:()=>{const B=BITUME,pl=B.G.player;for(let i=0;i<40000;i++){const x=-1200+Math.random()*2400,z=-1000+Math.random()*2000;if(B.W.enclos(x,z)){pl.x=x;pl.z=z;return}}},mur:()=>{const pl=BITUME.G.player,l=BITUME.W.lots[500],P=l.P||l.p||l.poly;pl.x=(P[0].x+P[2].x)/2;pl.z=(P[0].z+P[2].z)/2},nan:()=>{BITUME.G.player.x=NaN},tombe:()=>{const pl=BITUME.G.player;pl.kv={x:0,z:0,t:1e9};pl.fall=1e9;pl.dead=true;pl.hp=0},touches:()=>{BITUME.keys.KeyS=1;BITUME.G.player.air=true;BITUME.G.player.y=50},pedcasse:()=>{BITUME.G.peds.forEach(p=>p.tp=null)},voiture:()=>{const B=BITUME,c=B.G.cars[0];B.enterCar&&B.enterCar(c)}};
for(const[k,f]of Object.entries(cas)){await p.evaluate(f);await S(3);const a=await p.evaluate(()=>[BITUME.G.player.x,BITUME.G.player.z]);
 await p.evaluate(()=>{if(BITUME.st()!='pause')dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape',bubbles:true}))});const st=await p.evaluate(()=>BITUME.st());
 await p.evaluate(()=>document.querySelector('#unst').click());for(let i=0;i<12;i++){await S(5);await p.waitForTimeout(120)}
 const r=await p.evaluate(()=>{const B=BITUME,pl=B.G.player,b=[pl.x,pl.z];let m=0;for(const y of[0,1.57,3.14,4.71]){if(pl.car)break;const x=pl.x,z=pl.z;B.view(y,0);B.keys.KeyW=1;for(let i=0;i<60;i++)B.step(.033);B.keys.KeyW=0;m=Math.max(m,Math.hypot(pl.x-x,pl.z-z))}return{b,m:+m.toFixed(1),st:B.st(),dead:pl.dead,car:!!pl.car}});
 console.log(k,st,'déplacé de',Math.hypot(r.b[0]-a[0],r.b[1]-a[1]).toFixed(0),JSON.stringify(r))}
await end();

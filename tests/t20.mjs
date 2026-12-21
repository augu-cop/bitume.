import {p,end} from './ts.mjs';
p.on('console',m=>m.type()=='log'&&console.log(m.text()));
await p.evaluate(()=>{localStorage.clear();BITUME.G.manual=true;BITUME.quality(0);BITUME.go(true);BITUME.G.voices=false;for(let i=0;i<20;i++)BITUME.step(.033)});await p.waitForTimeout(500);
const only=process.argv[2]?process.argv[2].split(',').map(Number):[8,9,10,11,12,13,14,15];
for(const m of only){const r=await p.evaluate(async m=>{const B=BITUME,G=B.G,pl=G.player,M=B.MISSIONS[m],c=B.ctx;B.SV().m=m;const log=[];let lo='';if(G.inside||pl.plat)B.tp(0,0);if(pl.car)B.leaveCar(1);pl.kv=null;pl.hp=100;pl.dead=false;B.setHeat(0);B.tp(M.pos.x,M.pos.z,0);for(let i=0;i<40;i++)B.step(.033);const a=B.act();log.push(M.n+' marqueur: '+(a&&a.l)+' ttype'+B.W.ttype(M.pos.x,M.pos.z));if(!a||!/Commencer/.test(a.l)){B.startM(M)}else a.f();
 let i=0;for(;c.on&&i<30000;i++){try{B.step(.033)}catch(e){log.push('ERR '+e.stack.slice(0,200));break}pl.hp=100;pl.dead=false;const o=document.querySelector('#obj span')?.textContent||'',k=o.replace(/\d+/g,'#');if(k!=lo){lo=k;log.push(o)}if(c.skip&&i%10==0)c.skip();if(i%12)continue;if(i%600==0)await new Promise(r=>setTimeout(r,1));
 if(/sème|Sème|Quitte/.test(o))B.setHeat(0);
 if(/^(Prends|Monte)/.test(o)&&!pl.car){const L=/camion kaki/.test(o)?G.cars.filter(q=>q.mission&&!q.noEnter):G.crafts.filter(q=>!q.dead&&!q.scr&&c.tgt);const q=L.sort((a,b)=>Math.hypot(a.x-c.tgt.x,a.z-c.tgt.z)-Math.hypot(b.x-c.tgt.x,b.z-c.tgt.z))[0];if(q){if(q.craft){if(/bateau/.test(o)&&!['vedette','moustique2','yacht'].includes(q.kind))continue;pl.x=q.x;pl.z=q.z;B.enterCraft(q)}else{pl.x=q.x;pl.z=q.z;B.enterCar(q)}}continue}
 if(/ravisseurs|gardes/.test(o)){const f=c.foes.find(f=>!f.dead);if(f&&f.hurt)f.hurt(500,pl,'gun');continue}
 if(/Détruis|barrages/.test(o)){const f=c.foes.find(f=>!f.dead);if(f)f.damage(500,'player');continue}
 if(/Arrête la limousine/.test(o)){const f=G.cars.find(f=>f.mission&&f.t.cls=='limo');if(i%240==0&&f)f.damage(12);continue}
 if(/Pose-toi/.test(o)){pl.car&&B.leaveCar(1);continue}
 if(c.tgt){const q=c.tgt,R=B.scene.children.filter(o=>o.children?.length==2&&o.children[0].geometry?.type=='TorusGeometry'&&o.visible)[0],y=R&&/repères/.test(o)?R.position.y:null;if(pl.car){const v=pl.car;v.x=q.x;v.z=q.z;v.vx=v.vz=0;v.hp=100;if(y!=null){v.y=y;v.gnd=false}else if(!v.craft)v.y=.1}else{pl.x=q.x;pl.z=q.z;pl.y=.14;pl.air=false}}}
 log.push(`fin ${(i*.033)|0}s`+(c.on?' BLOQUÉE':'')+' → '+B.SV().m+' | '+document.querySelector('#big').textContent+' ERR '+JSON.stringify(B.getErrs()).slice(0,200));if(c.on)c.fail('x');for(let j=0;j<5;j++)B.step(.033);return log},m);console.log(m+1,r.join(' / '));await p.waitForTimeout(200)}
await end();

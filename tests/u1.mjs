import {p,end} from './t.mjs';
// marche réelle : jeu piloté au clavier, pas de téléportation au seuil
await p.evaluate(()=>{BITUME.G.manual=true;BITUME.quality(0);BITUME.go(false);BITUME.G.voices=false;for(let i=0;i<20;i++)BITUME.step(.033)});
const r=await p.evaluate(()=>{const B=BITUME,G=B.G,W=B.W,out={};const D=W.doors;let n=0,ok=0,fail=[];const K=(t,c)=>dispatchEvent(new KeyboardEvent(t,{code:c,key:c=='KeyE'?'e':'z',bubbles:true}));
 for(let i=0;i<D.length&&n<150;i+=33){const l=D[i],s=B.spotNear({x:l.dx,z:l.dz},0);const ln=Math.hypot(s.side.x-l.dx,s.side.z-l.dz);if(ln>40)continue;n++;B.setHeat(0);B.tp(s.side.x,s.side.z);B.G.player.hp=100;let best=99,a=null,lab=null;for(let k=0;k<400;k++){const q=G.player,d=Math.hypot(l.dx-q.x,l.dz-q.z);best=Math.min(best,d);a=B.act();if(a&&/Entrer/.test(a.l)){lab=a.l;break}B.view(Math.atan2(l.dx-q.x,l.dz-q.z),.1);if(k==0)K('keydown','KeyW');B.step(.033)}K('keyup','KeyW');if(lab)ok++;else fail.push([i,l.kind||'',l.shop,ln.toFixed(1),best.toFixed(1),a&&a.l])}
 return {total:D.length,n,ok,fail:fail.slice(0,40)}});
console.log(JSON.stringify(r));await end();

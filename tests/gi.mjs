import {p,frame,end} from './tm.mjs';
const tag=process.argv[2]||'i';const K=(process.argv[3]||'bar,shop,apt,mode').split(',');
await p.evaluate(()=>{localStorage.clear();const B=BITUME;B.G.manual=true;B.quality(3);B.go(true);B.G.voices=false;B.G.hour=15;for(let i=0;i<10;i++)B.step(.033)});
for(const k of K){await p.evaluate(async k=>{const B=BITUME;B.inside(k,7);for(let i=0;i<40;i++){B.step(.033)}for(let t=0;t<40&&!(B.G.inside&&B.I.room&&B.I.room.kind==k);t++){await new Promise(r=>setTimeout(r,300));B.step(.033)}if(!B.I.room)throw new Error('no room '+JSON.stringify(B.G.inside&&B.G.inside.kind)+' '+B.getErrs().join('|'));for(let i=0;i<20;i++)B.step(.033);const pl=B.G.player;B.view(Math.PI,.02);for(let i=0;i<6;i++)B.step(.033);for(let i=0;i<3;i++)B.render(.05)},k);await frame(tag+'_'+k)}
await end();

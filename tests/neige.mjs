// Captures sous la neige et dans la brume du matin : node tests/neige.mjs
import {p,frame,end} from './tm.mjs';
await p.evaluate(()=>{localStorage.clear();const B=BITUME;B.G.manual=true;B.quality(3);B.go(true);B.G.voices=false;for(let i=0;i<10;i++)B.step(.033)});
for(const[n,k,h,y,sn] of [['neige','republique',11,0,1],['neige2','odeon',15,1.2,1],['brume','etoile',7.6,.3,0]]){await p.evaluate(([k,h,y,sn])=>{const B=BITUME,G=B.G;G.hiver=true;const s=B.farRoad(B.W.T[k]);B.tp(s.x,s.z,s.h);B.view(s.h+y,.08);for(let i=0;i<30;i++){G.hour=h;G.weather=sn?1:.1;G.cloud=sn?1:.2;G.snow=sn;G.cover=sn?.8:0;G.mist=sn?0:.85;B.step(.033)}for(let i=0;i<4;i++)B.render(.05)},[k,h,y,sn]);await frame(n)}
await end();

import {p,frame,end} from './tm.mjs';
const tag=process.argv[2]||'a';
await p.evaluate((WET)=>{localStorage.clear();const B=BITUME;B.G.manual=true;B.quality(3);B.go(true);B.G.voices=false;B.G.rain=0;B.G.wet=WET;B.G.cloud=.25;for(let i=0;i<10;i++)B.step(.033)},+(process.env.WET||0));
const V=[['rue','republique',10,0],['gold','etoile',18.6,.3],['seine','odeon',13,1.2],['nuit','pigalle',22.5,2]];
for(const[n,k,h,yaw] of V){await p.evaluate(([k,h,y])=>{const B=BITUME;B.G.hour=h;B.G.wet=h>21.5?.5:B.G.wet;const s=B.farRoad(B.W.T[k]);B.tp(s.x,s.z,s.h);B.view(s.h+y,.05);for(let i=0;i<30;i++)B.step(.033);for(let i=0;i<4;i++)B.render(.05)},[k,h,yaw]);await frame(tag+'_'+n);}
await end();

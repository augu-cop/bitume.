// Clients aux terrasses : des passants s'assoient sur les chaises des tables de café existantes, selon l'heure et la météo
import {G,dist} from './util.js';import {RUE} from './photo.js';import {Ped} from './people.js';
const chairs=[];let seated=[],built=false;
const hs=(a,b)=>{const x=Math.sin(a*127.1+b*311.7)*43758.5453;return x-Math.floor(x)};
function build(){if(built||!RUE.list||!RUE.list.length)return;built=true;let i=0;
 for(const[k,x,z,e]of RUE.list){if(k!='table')continue;const th=Math.atan2(e[8],e[10]);i++;
  // deux chaises pliantes de part et d'autre de la table (axe local z)
  for(const[lz,hd]of[[.58,th+Math.PI],[-.5,th]])chairs.push({x:x+Math.sin(th)*lz,z:z+Math.cos(th)*lz,h:hd,seed:hs(i,lz*10)})}}
let tk=0;export function terrTick(dt){if(!built)build();if((tk-=dt)>0)return;tk=.7;const pl=G.player;if(!pl)return;const ins=!!G.inside,h=G.hour,open=h>8&&h<24,cold=(G.snow||0)>.3||(G.rain||0)>.3,fill=open&&!cold?(h>12&&h<14.5||h>18&&h<22.5?.6:.32):0;
 seated=seated.filter(p=>{if(p.st!='still'&&!p.dead){p.sit=0;p.keep=0;if(p.chair)p.chair.p=null;return false}const keep=!p.dead&&G.peds.includes(p)&&dist(p,pl)<55&&!ins&&p.chair.seed<=fill+.05;if(!keep){const i=G.peds.indexOf(p);if(i>=0)G.peds.splice(i,1);if(p.chair)p.chair.p=null}return keep});
 if(ins||seated.length>=16)return;for(const c of chairs){if(seated.length>=16)break;if(c.p||c.seed>fill)continue;const d=dist(c,pl);if(d>38||d<7)continue;
  const n=new Ped(c.x,c.z,{st:'still',keep:1,sit:1,drink:c.seed<.15});n.h=c.h;n.y=.14;n.terr=1;n.chair=c;c.p=n;seated.push(n)}}
window.__terr=()=>({seated:seated.length,chairs:chairs.length});

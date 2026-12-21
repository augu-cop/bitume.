// Contacts : node tests/rel.mjs
import {p,end} from './tm.mjs';
console.log(await p.evaluate(async()=>{const B=BITUME,G=B.G;B.G.manual=true;B.go(true);for(let k=0;k<10;k++)B.step(.033);const SV=B.SV();SV.rel={Rachid:50,Mado:22};
 document.querySelector('#pause').hidden=false;document.querySelector('#relb').click();const e=document.querySelector('#rel');return [e.hidden,e.querySelectorAll('.relc').length,e.querySelectorAll('button').length,e.textContent.slice(0,160)].join(' | ')}));
await end();

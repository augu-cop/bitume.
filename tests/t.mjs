import fs0 from 'fs';fs0.mkdirSync('shots',{recursive:true});import {chromium} from 'playwright';import http from 'http';import fs from 'fs';
const srv=http.createServer((q,r)=>{const f='dist/'+(q.url=='/'?'index.html':q.url.slice(1).split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('js')?'text/javascript':f.endsWith('html')?'text/html; charset=utf-8':f.endsWith('json')?'application/json':f.endsWith('webp')?'image/webp':'image/jpeg'});r.end(fs.readFileSync(f))}).listen(8123);
export const b=await chromium.launch({executablePath:fs.existsSync('/opt/pw-browsers/chromium')&&fs.statSync('/opt/pw-browsers/chromium').isFile()?'/opt/pw-browsers/chromium':undefined,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
export const p=await b.newPage({viewport:{width:1120,height:630}});const errs=[];p.on('console',m=>{if(m.type()=='error'&&!/ERR_|Failed to load/.test(m.text()))errs.push(m.text().slice(0,400))});p.on('pageerror',e=>errs.push('PE '+e.stack.slice(0,500)));
await p.route(/fonts\./,r=>r.abort());
const t0=Date.now();await p.goto('http://localhost:8123/');await p.waitForFunction(()=>window.BITUME||/pas pu/.test(document.querySelector('#lt').textContent),null,{timeout:240000});console.log('chargement',Date.now()-t0,await p.textContent('#lt'));
export const shot=n=>p.locator('body').screenshot({path:`shots/${n}.jpg`,type:'jpeg',quality:82,timeout:120000}).catch(e=>console.log(n,e.message.slice(0,100)));
// image rendue à la demande
export const frame=(n,f,a)=>p.evaluate(f||(()=>{}),a).then(()=>p.evaluate(()=>{const B=BITUME;B.render(.016);B.hud(.016);return document.querySelector('#gl').toDataURL('image/jpeg',.88)})).then(d=>fs.writeFileSync(`shots/${n}.jpg`,Buffer.from(d.split(',')[1],'base64')));
export const end=async()=>{console.log('erreurs',errs.length,[...new Set(errs)].slice(0,6).join('\n'));await b.close();srv.close()};

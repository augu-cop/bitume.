import {chromium} from 'playwright';import http from 'http';import fs from 'fs';
export const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url);if(u=='/')return r.end('<script src="/page.js"></script>');const f=u=='/page.js'?'conv/page.out.js':'/home/claude/ext/av'+u;if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.end(fs.readFileSync(f))}).listen(8124);
export const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});export const p=await b.newPage();p.on('pageerror',e=>console.log('PE',e.message));await p.goto('http://localhost:8124/');

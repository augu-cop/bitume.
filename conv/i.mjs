import {p,b,srv} from './srv.mjs';for(const u of['/nino.fbx','/w15.fbx','/an/m_walk_neutral_01.fbx','/an/m_run_neutral.fbx']){const r=await p.evaluate(u=>info(u),u);console.log(u,JSON.stringify(r).slice(0,2600))}
await b.close();srv.close()

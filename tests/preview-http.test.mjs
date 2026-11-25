import test from 'node:test';
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {routes} from '../src/lib/data.mjs';
// HTTP smoke test of the dependency-free preview; not a substitute for Next deployment.
test('HTTP preview serves all routes, assets and 404',async()=>{
 const port=Number(process.env.MELLOW_TEST_PORT||4189), base=`http://127.0.0.1:${port}`;
 const child=spawn(process.execPath,['scripts/preview.mjs'],{env:{...process.env,PORT:String(port)},stdio:['ignore','pipe','pipe']});
 try{
  await new Promise((resolve,reject)=>{const timer=setTimeout(()=>reject(new Error('Preview startup timeout')),5000);child.stdout.on('data',d=>{if(String(d).includes('Mellow preview:')){clearTimeout(timer);resolve()}});child.once('error',e=>{clearTimeout(timer);reject(e)});child.once('exit',code=>{clearTimeout(timer);reject(new Error(`Preview exited: ${code}`))});});
  for(const route of routes){const res=await fetch(`${base}/${route?route+'/':''}`);assert.equal(res.status,200,route);const html=await res.text();assert.match(html,/<html lang="pt-BR">/);assert.match(html,/<main id="main"/);assert.match(html,/noindex,nofollow/)}
  for(const asset of ['assets/site.css','assets/site.mjs','assets/data.mjs','assets/view.mjs','assets/icons.mjs','images/city.svg','images/motoristas.svg','images/entregadores.svg','images/lojistas.svg']){const res=await fetch(`${base}/${asset}`);assert.equal(res.status,200,asset);assert.ok((await res.text()).length>0)}
  assert.equal((await fetch(`${base}/rota-inexistente/`)).status,404);
 }finally{if(child.exitCode===null){child.kill();await once(child,'exit')}}
});

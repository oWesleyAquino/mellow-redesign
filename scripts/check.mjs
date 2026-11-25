import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {routes,renderPage} from '../src/lib/view.mjs';
assert.equal(routes.length,19);assert.equal(new Set(routes).size,19);
for(const name of ['data','icons','view'])assert.equal(await readFile(`src/lib/${name}.mjs`,'utf8'),await readFile(`public/assets/${name}.mjs`,'utf8'),`public copy differs: ${name}`);
for(const route of routes){const html=renderPage(route);assert.match(html,/<main id="main"/);assert.equal((html.match(/<h1>/g)||[]).length,1,route);for(const m of html.matchAll(/href="(\/[^"#]*)"/g)){const dest=m[1].replace(/^\/+|\/+$/g,'');assert.ok(routes.includes(dest),`${route} → ${dest}`)}assert.ok(!/<video\b/i.test(html));}console.log(`OK: ${routes.length} routes, internal links, H1, assets, no video.`);

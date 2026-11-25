import {copyFile} from 'node:fs/promises';for(const name of ['data','icons','view'])await copyFile(`src/lib/${name}.mjs`,`public/assets/${name}.mjs`);console.log('Módulos sincronizados.');

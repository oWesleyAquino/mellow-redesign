from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess,json,re,base64
root=Path.cwd(); pages=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {routes,renderPage} from './src/lib/view.mjs';console.log(JSON.stringify(Object.fromEntries(routes.map(r=>[r,renderPage(r)]))))"]))
css=(root/'public/assets/site.css').read_text(); js='\n'.join(re.sub(r'^import .*?;\s*|^export \{routes\};\s*','', (root/'public/assets'/name).read_text(),flags=re.M).replace('export ','') for name in ['data.mjs','icons.mjs','view.mjs','site.mjs'])
# Run the same generated DOM, CSS and interaction source in the browser without network navigation.
def localize(s):
 for f in (root/'public/images').glob('*.svg'):
  uri='data:image/svg+xml;base64,'+base64.b64encode(f.read_bytes()).decode();s=s.replace('/images/'+f.name,uri)
 s=re.sub(r'<img src="https://mellowapp.com.br/[^" ]+"([^>]*data-fallback="([^"]+)"[^>]*)>',lambda m:'<img src="'+m[2]+'"'+m[1]+'>',s)
 s=re.sub(r'<img src="https://mellowapp.com.br/images/mellow-icon-512.png"[^>]*>','',s)
 return s


def chromium_options():
 import os, shutil
 path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium')
 return ({'executable_path':path} if path else {}) | ({'args':['--no-sandbox']} if os.name!='nt' else {})

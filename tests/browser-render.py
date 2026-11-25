from browser_fixture import *
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options()); errors=[]
 def new(w=1440,h=900):
  page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1);page.on('pageerror',lambda err:errors.append(str(err)));return page
 def load(page,route=''):
  page.set_content('<!doctype html><html lang="pt-BR"><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>'+css+'</style></head><body>'+localize(pages[route])+'</body></html>');page.evaluate('delete document.documentElement.dataset.mellowInit');page.add_script_tag(content='(()=>{'+js+'\n})()');page.wait_for_timeout(60)
 page=new();load(page);page.wait_for_timeout(650);page.screenshot(path='docs/screenshots/home-desktop.png');page.get_by_role('button',name='Serviços',exact=True).hover();assert page.locator('#services-menu').is_visible();assert page.locator('#services-menu a').first.get_attribute('href')=='/mobilidade/'
 load(page,'mobilidade');page.locator('[name=destino]').fill('Praça Central');page.locator('[data-ride] button').click();assert 'Praça Central' in page.locator('[data-ride-result]').inner_text()
 load(page,'delivery');page.get_by_role('button',name='Pizza',exact=True).click();assert page.locator('.listing:visible').count()==1;page.locator('.listing:visible button').click();assert page.locator('dialog').is_visible();page.locator('[data-dialog-confirm]').click();assert 'concluída' in page.locator('[data-dialog-result]').inner_text();page.keyboard.press('Escape');assert not page.locator('dialog').is_visible();page.locator('[data-search]').fill('sem resultado');assert page.locator('[data-empty]').is_visible()
 load(page,'cadastro');page.locator('[name=name]').fill('Ana Exemplo');page.locator('[name=email]').fill('ana@example.com');page.locator('[name=city]').fill('Cidade exemplo');page.locator('input[type=checkbox]').check();page.locator('[data-form] button').click();assert 'Nenhum dado' in page.locator('.form-result').inner_text()
 load(page,'ajuda');page.locator('[data-faq-search]').fill('Founder');assert page.locator('.faq:visible').count()==1;page.locator('.faq:visible .faq-trigger').hover();assert page.locator('.faq.is-open').count()==1
 load(page);page.locator('[data-demo=delivery]').scroll_into_view_if_needed();page.locator('[data-demo=delivery]').click();page.locator('[data-phone-content] [data-phone-option="1"]').click();page.locator('[data-phone-content] [data-phone-action]').click();assert 'Forno da Vila' in page.locator('[data-phone-content] .phone-result').inner_text();page.locator('[data-next]').scroll_into_view_if_needed();page.locator('[data-next]').click();assert 'Missões' in page.locator('[data-slide] h3').inner_text();page.close()
 for w in [320,360,390,430,768,1024,1280,1440,1920,2560]:
  page=new(w)
  for r in pages:
   load(page,r);assert page.locator('h1').count()==1;assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(w,r,page.evaluate('document.documentElement.scrollWidth'))
  print('OK',w,'px: 19 rotas sem overflow horizontal',flush=True);page.close()
 page=new(390,844);load(page);page.wait_for_timeout(650);page.screenshot(path='docs/screenshots/home-mobile.png');page.locator('.mobile-toggle').click();assert page.locator('#mobile-nav').is_visible();page.locator('#mobile-nav summary').first.click();assert page.locator('#mobile-nav').get_by_text('Mobilidade',exact=True).is_visible();page.screenshot(path='docs/screenshots/menu-mobile.png');page.keyboard.press('Escape');assert not page.locator('#mobile-nav').is_visible();print('Errors:',errors);assert not errors;b.close()

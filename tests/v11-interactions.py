"""Regression tests for V1.1. Uses Chromium and local HTML injection, no external calls."""
from browser_fixture import *
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(**chromium_options());errors=[]
 def load(page,route=''):
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content('<!doctype html><html lang="pt-BR"><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>'+css+'</style></head><body>'+localize(pages[route])+'</body></html>');page.add_script_tag(content='(()=>{'+js+'\n})()')
  page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('visible'))")
 def verify(page,idx):
  assert page.locator('.faq.is-open').count()==(0 if idx is None else 1)
  if idx is not None: assert page.locator('.faq-trigger').nth(idx).get_attribute('aria-expanded')=='true'
 def shot(page,selector,name):
  page.locator(selector).first.screenshot(path='docs/qa/v1.1/'+name+'.png',animations='disabled')
 for w in [320,360,390,430,768,1024,1280,1440,1920,2560]:
  page=b.new_page(viewport={'width':w,'height':900});load(page)
  assert page.evaluate('''()=>[...document.querySelectorAll('.service-card')].every(c=>{let a=c.querySelector('.service-art>.icon').getBoundingClientRect(),t=c.querySelector('.card-bottom').getBoundingClientRect();return a.bottom<=t.top+1||a.left>=t.right||a.right<=t.left})'''),w
  ids=page.locator('[id]').evaluate_all('(els)=>els.map(e=>e.id)');assert len(ids)==len(set(ids))
  if w==1440: shot(page,'.service-comunidades','communities-desktop')
  page.close()
 print('PASS: card icon/text separation and unique IDs at 10 widths',flush=True)
 page=b.new_page(viewport={'width':1440,'height':900});load(page);q=page.locator('.faq-trigger');q.nth(0).hover();verify(page,0);page.wait_for_timeout(400);page.locator('.faq.is-open .faq-answer').hover();verify(page,0);q.nth(1).hover();verify(page,1);page.wait_for_timeout(400);shot(page,'.faq-list','faq-desktop');page.mouse.move(0,0);verify(page,None);q.nth(2).focus();page.keyboard.press('Enter');verify(page,2);page.keyboard.press('Escape');verify(page,None)
 print('PASS: FAQ desktop hover, answer hover, exclusive switching, mouse exit, keyboard Enter/Escape',flush=True)
 tabs=page.locator('[data-demo]');tabs.first.scroll_into_view_if_needed();height=page.locator('[data-phone]').bounding_box()['height'];
 for i in [1,4,2,3,0,4,1]: tabs.nth(i).evaluate('(e)=>e.click()');page.wait_for_timeout(30)
 page.wait_for_timeout(750);assert page.locator('[data-phone-content] .phone-kicker').inner_text()=='Delivery / DEMO';assert page.locator('.phone-outgoing').count()==0;assert abs(page.locator('[data-phone]').bounding_box()['height']-height)<2;page.locator('[data-phone-content] [data-phone-option="1"]').click();page.locator('[data-phone-content] [data-phone-action]').click();assert 'Forno da Vila' in page.locator('[data-phone-content] .phone-result').inner_text();shot(page,'.experience-stage','experience-delivery');print('PASS: Experience Lab rapid switching, fixed handset size, selection and result',flush=True);page.close()
 page=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);load(page);q=page.locator('.faq-trigger');q.nth(0).tap();verify(page,0);q.nth(1).tap();verify(page,1);page.wait_for_timeout(400);shot(page,'.faq-list','faq-mobile');q.nth(1).tap();verify(page,None);print('PASS: mobile touch FAQ exclusive switching and closing',flush=True);page.close()
 page=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce');load(page);page.locator('[data-demo=eventos]').click();assert page.locator('.phone-outgoing').count()==0;assert page.locator('[data-phone-content] .phone-kicker').inner_text()=='Eventos / DEMO';print('PASS: reduced motion',flush=True);page.close();assert not errors,errors;b.close()

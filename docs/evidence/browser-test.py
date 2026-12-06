from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,time,csv
p=Path(__file__).resolve().parents[2]; ev=p/'docs/evidence'; server=subprocess.Popen(['python','-m','http.server','8765','--bind','127.0.0.1','--directory',str(p/'src')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.5)
rows=[]
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1280,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e))); html=(p/'src/index.html').read_text(); html=html.replace('<link rel="stylesheet" href="styles.css">','<style>'+(p/'src/styles.css').read_text()+'</style>').replace('<script src="content.js" defer></script><script src="app.js" defer></script>','');
  def load():
   page.set_content(html);page.add_script_tag(content=(p/'src/content.js').read_text());page.add_script_tag(content=(p/'src/app.js').read_text())
  load()
  def test(ac,cat,steps,expected,fn):
   i=f'T-{len(rows)+1:02}';actual=''; result='FAIL'
   try: assert fn();actual=expected;result='PASS'
   except Exception as e:actual='Assertion failed: '+str(e)
   page.screenshot(path=str(ev/(i+'.png')));rows.append([i,ac,cat,steps,expected,actual,result,'2026-12-06','docs/evidence/'+i+'.png',''])
  for lang in ['kk','ru','en']:
   def sw(lang=lang):
    page.locator(f'[data-testid="lang-{lang}"]').click();return page.locator('html').get_attribute('lang')==lang and page.locator('h1').inner_text()=={'kk':'Бағдарламалау арқылы үйренемін.','ru':'Учусь через разработку.','en':'Learning through software.'}[lang]
   test('AC-01','language','Select '+lang,'Expected language and localized heading',sw)
  test('AC-02','content','Inspect introduction and education','Both sections visible',lambda: page.locator('#intro').is_visible() and page.locator('#education').is_visible())
  def nav(id):page.locator(f'nav a[href="#{id}"]').click();return page.evaluate('location.hash')=='#'+id and page.locator('#'+id).is_visible()
  test('AC-03','navigation','Click Learning','Subjects anchor and section visible',lambda:nav('subjects'))
  def projects():page.locator('#intro .cta').click();return page.evaluate('location.hash')=='#projects' and page.locator('#projects article').count()==3
  test('AC-04','navigation','Click Explore projects','Three project cards',projects)
  test('AC-05','navigation','Click Plans','Plans anchor and section visible',lambda:nav('plans'))
  test('AC-06','privacy','Navigate to Contact and Privacy','Both sections visible; no private contact data',lambda:nav('contact') and nav('privacy') and '24B032074' not in page.locator('body').inner_text())
  def mobile():page.set_viewport_size({'width':375,'height':812});page.evaluate('scrollTo(0,0)');return page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  test('','responsive','Resize viewport to 375px','No horizontal overflow',mobile)
  def persist():page.locator('[data-testid="lang-ru"]').click();return page.locator('html').get_attribute('lang')=='ru'
  test('AC-01','failure handling','Select RU in opaque-origin test harness','Language changes even when storage unavailable',persist)
  def keyboard():load();page.keyboard.press('Tab');return page.evaluate('document.activeElement.classList.contains("skip")')
  test('','accessibility','Press Tab after reload','Skip link receives focus',keyboard)
  test('','security','Inspect DOM and network asset declarations','No HTTP assets, form, images or script errors',lambda: page.locator('[src^="http:"],link[href^="http:"],form,img').count()==0 and not errors)
  def fallback():
   load();return page.locator('html').get_attribute('lang')=='en'
  test('AC-01','failure handling','Initialize new document without storage','English fallback',fallback)
  test('AC-06','links','Inspect contact link','Exact public HTTPS GitHub profile URL',lambda:page.locator('#contact a').get_attribute('href')=='https://github.com/ayan001-git')
  def all_localized():
   for lang in ['kk','ru','en']:
    page.locator(f'[data-testid="lang-{lang}"]').click()
    if not page.evaluate("""lang=>{const d=window.PORTFOLIO[lang];return document.documentElement.lang===lang && document.title===d.title && document.querySelector('meta[name=description]').content===d.body[0] && document.querySelector('nav').getAttribute('aria-label')===d.navigation && document.querySelector('#contact a').textContent===d.contactLink && [...document.querySelectorAll('[data-body]')].every(el=>el.textContent===d.body[+el.dataset.body]) && [...document.querySelectorAll('[data-nav]')].every(el=>el.textContent===d.nav[+el.dataset.nav]) && [...document.querySelectorAll('[data-project]')].every(el=>el.textContent===d.projects[+el.dataset.project])}""",lang):return False
   return True
  test('AC-01','language','Check all translated body, nav, project, title, metadata, contact and navigation accessible labels','All checked fields match selected dictionary for three languages',all_localized)
  test('','responsive','Check 375px overflow in all three languages','No horizontal overflow in kk, ru and en',lambda:all((page.locator(f'[data-testid="lang-{lang}"]').click() is None and page.evaluate('document.documentElement.scrollWidth <= innerWidth')) for lang in ['kk','ru','en']))
  b.close()
finally:server.terminate()
with (p/'docs/tests.csv').open('w',newline='',encoding='utf-8') as f: cw=csv.writer(f);cw.writerow(['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']);cw.writerows(rows)
print([(r[0],r[6]) for r in rows]);(ev/'local-test.log').write_text('\n'.join(' | '.join(r[:7]) for r in rows))

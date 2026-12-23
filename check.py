from playwright.sync_api import sync_playwright
import sys, time
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio'])
 p=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,ignore_https_errors=True)
 p.on('response',lambda r:print(r.status,r.url[:135],flush=True) if r.status>=400 else None)
 p.on('pageerror',lambda e: print(str(e)[:250],flush=True))
 p.on('requestfailed',lambda r:print(r.failure,r.url[:120],flush=True))
 t=time.time()
 p.goto(sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8217/spacepip-lab/',wait_until='domcontentloaded',timeout=90000)
 try:
  p.wait_for_function("!document.querySelector('#launch').disabled || document.querySelector('#launch').textContent.includes('STARTFEHLER')",timeout=60000)
  assert p.is_enabled('#launch'),p.locator('#error').text_content()[:350]
  print('READY',time.time()-t,flush=True)
  p.locator('#launch').tap(timeout=10000)
  p.wait_for_selector('#intro',state='hidden',timeout=35000)
  p.wait_for_timeout(2000)
  print('FLIGHT',p.locator('body').inner_text()[:250],flush=True)
  if p.is_visible('#pip-guide-close'): p.locator('#pip-guide-close').tap()
  p.locator('#pip-fasttravel-open').tap(timeout=10000)
  p.wait_for_selector('#pip-fasttravel-dialog[open]',timeout=15000)
  assert p.evaluate("document.querySelector('#universe').width>0 && !!document.querySelector('#universe').getContext('webgl2')")
  print('MENU',p.locator('body').inner_text()[-300:],flush=True)
 finally:
  print(p.locator('#launch').text_content(),flush=True)
  b.close()

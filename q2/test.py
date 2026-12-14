from playwright.sync_api import sync_playwright
import shutil
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which("chromium"),args=["--disable-gpu"])
 p=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,offline=True)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content(Path('QFold-Try.html').read_text())
 p.wait_for_function("read.textContent.length>0")
 def ready(n):
  p.wait_for_function(f'scene=={n}')
  p.screenshot(path='/tmp/step%d.jpg'%n)
 def tap(x,y):p.touchscreen.tap(x,y)
 ready(0)
 tap(30,450)
 ready(1)
 tap(130,345);tap(180,500)
 print(p.evaluate('[choice,alt]'),flush=True)
 assert p.evaluate('choice===1 && alt[0] && alt[1]')
 ready(1)
 tap(200,636)
 ready(2)
 tap(190,259)
 ready(2)
 print(p.evaluate('hour'),flush=True)
 assert 17.75<=p.evaluate('hour')<=18.25
 tap(195,610)
 ready(3)
 tap(190,630);p.wait_for_function('scene==0')
 print('Reset OK',errors)
 assert not errors
 b.close()

"""Capture the actual mobile workflow on a throwaway dry-run instance, with a tap marker."""
import os, secrets, shutil, subprocess, tempfile, threading
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright
from cryptography.fernet import Fernet
from werkzeug.serving import make_server
from werkzeug.security import generate_password_hash

def capture(folder):
    password=secrets.token_urlsafe()
    os.environ.update(DATA=folder, PUBLISH="dry", X_ENABLED="no", COMMENTS="no",
        SESSION_KEY=secrets.token_hex(32), TOKEN_KEY=Fernet.generate_key().decode(),
        OWNER_HASH=generate_password_hash(password), ORIGIN="http://127.0.0.1")
    import app, worker
    assert not worker.live
    server=make_server("127.0.0.1",0,app.app,threaded=True)
    base=f"http://127.0.0.1:{server.server_port}"
    app.origin=base
    threading.Thread(target=server.serve_forever,daemon=True).start()
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=shutil.which("chromium"))
        t=browser.new_page(viewport={"width":414,"height":768},device_scale_factor=2,
            is_mobile=True,has_touch=True,timezone_id="Africa/Lagos",reduced_motion="reduce")
        t.set_default_timeout(5000)
        t.goto(base)
        t.click('.qbar .signin')
        t.fill('[type=password]',password)
        t.click('#owner .primary')
        t.wait_for_selector('.qbar [href="#overview"]')
        t.goto(base+"/#composer")
        t.wait_for_selector('.drop')
        now=datetime.now(ZoneInfo("Africa/Lagos"))
        friday=now+timedelta(days=((4-now.weekday())%7 or 7))
        due=friday.strftime("%Y-%m-%dT20:00")
        frames=0
        def hold(count):
            nonlocal frames
            img=t.screenshot(type="jpeg",quality=92)
            for _ in range(count):
                Path(folder,f"{frames:05}.jpg").write_bytes(img)
                frames+=1
        def click(sel,action=None):
            pos=t.locator(sel).first.bounding_box()
            t.evaluate("""([x,y])=>{
                const ring=document.createElement('i')
                ring.id='touch'
                ring.style.cssText='position:fixed;pointer-events:none;z-index:9999;width:34px;height:34px;box-shadow:0 1px 12px #77250050;border:2px solid #fff;border-radius:50%;background:#ff681ab0;left:'+x+'px;top:'+y+'px'
                document.body.appendChild(ring)
            }""",[pos['x']+pos['width']/2-17,pos['y']+pos['height']/2-17])
            hold(4)
            t.evaluate("document.querySelector('#touch').remove()")
            if action: action()
            else: t.locator(sel).first.click()
        def scroll(sel,y=120):
            for i in range(1,11):
                t.evaluate("""([sel,y,i])=>{
                    const k=i/10
                    if(i===1)window.fromY=scrollY
                    const dist=document.querySelector(sel).getBoundingClientRect().top+scrollY-fromY-y
                    window.scrollTo(0,fromY+dist*k*k*(3-2*k))
                }""",[sel,y,i])
                hold(1)
        t.wait_for_timeout(420)
        hold(12)
        click('.drop',lambda:t.set_input_files('[name=file]','static/latte.mp4'))
        t.locator('#preview video').evaluate("v=>v.currentTime=.4")
        t.wait_for_timeout(320)
        hold(18)
        click('.chips label:has(input[value=tt])')
        hold(12)
        scroll('#ig',85)
        captions=["Freeze leftover coffee overnight. Add coconut milk for an iced latte that never tastes watery.",
                  "Lagos, would you spend ₦6,000 on a latte or make this at home?",
                  "My two-ingredient iced latte. Try it with oat milk too! #CoffeeTok"]
        for key,cap in zip(['ig','threads','tt'],captions):
            field='#caption_'+key
            click(field,lambda:t.focus(field))
            for i in range(1,14):
                t.fill(field,cap[:round(len(cap)*i/13)])
                hold(1)
            hold(10)
        scroll('#composer .primary',610)
        t.locator("#caption_tt").blur()
        click("[name=due]",lambda:t.fill("[name=due]",due))
        hold(22)
        click('#composer .primary')
        t.wait_for_selector('article .primary')
        t.wait_for_timeout(300)
        scroll("article",68)
        hold(35)
        click('article .primary')
        t.wait_for_selector("article .scheduled")
        scroll("article",68)
        hold(27)
        # Advance temporary jobs to their due point, using the normal worker and simulated providers.
        for _ in range(16):
            with worker.db() as conn:
                conn.execute("update jobs set next=0")
            if not worker.tick(): break
        t.reload()
        t.wait_for_selector("article .manual")
        assert t.locator('article .published').count()==2
        scroll('article',34)
        hold(37)
        scroll('.result[data-platform=tt]',130)
        hold(16)
        click("article .copy")
        hold(28)
        with t.expect_download() as event:
            click('article [href*="?download"]')
        def video_digest(path):
            return subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(path),'-map','0:v:0','-c:v','copy','-f','hash','-'])
        assert video_digest(event.value.path()) == video_digest('static/latte.mp4')
        hold(30)
        browser.close()
    server.shutdown()
    print(frames,'frames',frames/15,'seconds',flush=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','15','-i',folder+'/%05d.jpg',
        '-vf','scale=720:1336:flags=lanczos,setsar=1,format=yuv420p','-vcodec','libx264','-crf','18',
        '-preset','fast','-threads','3','-movflags','+faststart','static/workflow.mp4'],check=True)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as folder:
        capture(folder)

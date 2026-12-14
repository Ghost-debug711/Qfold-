"""Offline smoke test with temporary owner, local server, worker and real Chromium."""

import tempfile, subprocess, os, secrets, time, sqlite3, shutil
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright
from cryptography.fernet import Fernet
from werkzeug.security import generate_password_hash

with tempfile.TemporaryDirectory() as folder:
    origin = "http://127.0.0.1:18786"
    password = secrets.token_urlsafe()
    config = dict(
        os.environ,
        DATA=folder,
        PUBLISH="dry",
        ORIGIN=origin,
        SESSION_KEY=secrets.token_hex(),
        TOKEN_KEY=Fernet.generate_key().decode(),
        OWNER_HASH=generate_password_hash(password),
    )
    file = folder + "/sample.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=s=360x640:r=30:d=4",
            "-c:v",
            "libx264",
            file,
        ],
        check=True,
    )
    procs = []
    try:
        for cmd in [
            "python -m gunicorn -b 127.0.0.1:18786 app:app",
            "python worker.py",
        ]:
            procs.append(subprocess.Popen(cmd.split(), env=config))
            time.sleep(0.8)
        with sync_playwright() as pl:
            b = pl.chromium.launch(executable_path=shutil.which("chromium"))
            page = b.new_page(
                viewport={"width": 390, "height": 844},
                is_mobile=True,
                timezone_id="America/New_York",
            )
            page.set_default_timeout(7000)
            page.goto(origin)
            page.wait_for_timeout(1100)
            page.screenshot(path="/tmp/access.png")
            page.fill("[type=password]", password)
            page.click(".primary")
            page.wait_for_selector('#story')
            page.mouse.move(180,380)
            page.mouse.wheel(0,700)
            page.wait_for_timeout(950)
            assert page.inner_text('.routebar output')=='02 / 06'
            page.click('.chapters button:last-child')
            page.wait_for_timeout(1350)
            assert page.inner_text('.routebar output')=='06 / 06'
            assert page.locator('.letters').bounding_box()['y']<600
            page.click('.advance')
            page.wait_for_timeout(1350)
            assert page.inner_text('.routebar output')=='01 / 06'
            page.click('.storytop a')
            page.wait_for_selector('#overview')
            page.wait_for_timeout(1100)
            assert page.inner_text('#volume')=='0'
            page.screenshot(path='/tmp/empty.png')
            page.click('.new')
            page.fill("[name=ig]", "A study in light.")
            page.fill("[name=threads]", "What catches your eye first?")
            page.locator("#composer h1").click()
            page.wait_for_timeout(1100)
            page.screenshot(path="/tmp/compose.png")
            page.click("#review")
            page.select_option("#proof select","threads")
            assert "What catches" in page.inner_text("#proof p")
            page.click("#proof button")
            page.click("nav a[href='#queue']")
            page.click("#next")
            page.click('#useDate')
            page.wait_for_selector('#composer')
            assert page.input_value('[name=due]').endswith('T12:00')
            page.click("nav a[href='#queue']")
            page.click("#reset")
            page.click("nav a[href='#composer']")
            assert page.input_value("[name=ig]")=="A study in light."
            assert page.evaluate("document.querySelector('#composer .primary').getBoundingClientRect().bottom <= document.querySelector('nav').getBoundingClientRect().top")
            page.set_viewport_size({"width":320,"height":640})
            assert page.evaluate("document.documentElement.scrollWidth<=320")
            page.set_viewport_size({"width":390,"height":844})
            page.set_input_files("[name=file]", file)
            page.click("#clear")
            assert page.locator("video").count()==0
            page.set_input_files("[name=file]", file)
            due = datetime.fromtimestamp(time.time() + 3600, ZoneInfo("Africa/Lagos"))
            page.fill("[name=due]", due.strftime("%Y-%m-%dT%H:%M"))
            assert page.locator("video").count() == 1
            assert page.evaluate("document.documentElement.scrollWidth<=390")
            page.click("#composer .primary")
            page.wait_for_selector("article")
            assert due.strftime("%H:%M WAT") in page.inner_text("article")
            page.click("article .primary")
            page.wait_for_selector(".scheduled")
            assert page.evaluate("document.documentElement.scrollWidth<=390")
            page.select_option("#status","draft")
            assert page.locator("article:visible").count()==0
            page.select_option("#status","scheduled")
            page.select_option("#platform","ig")
            assert page.locator("article:visible").count()==1
            page.click("#reset")
            page.wait_for_timeout(400)
            page.screenshot(path="/tmp/desk-mobile.png")
            desktop=b.new_page(viewport={"width":1440,"height":1050},storage_state=page.context.storage_state())
            desktop.goto(origin+"/#overview")
            desktop.wait_for_timeout(1100)
            desktop.screenshot(path="/tmp/desktop.png",full_page=True)
            assert desktop.locator(".scheduled").count()==2
            desktop.select_option("#range","-7")
            desktop.wait_for_timeout(1150)
            assert desktop.inner_text('#volume')=='2'
            desktop.click('#key .threads')
            desktop.wait_for_timeout(1150)
            assert desktop.inner_text('#volume')=='1'
            desktop.click('#upcoming a')
            desktop.wait_for_selector('#queue article')
            desktop.emulate_media(reduced_motion="reduce")
            desktop.reload()
            assert desktop.evaluate("document.getAnimations().filter(a=>a.playState==='running').length")==0
            desktop.close()
            with sqlite3.connect(folder + "/dry/desk.db") as c:
                assert c.execute("select due from posts").fetchone()[0] == int(
                    due.replace(second=0).timestamp()
                )
                c.execute("update jobs set next=0")
            page.close()
            time.sleep(8)
            with sqlite3.connect(folder + "/dry/desk.db") as c:
                assert (
                    c.execute(
                        "select count(*) from jobs where state='published' and remote like 'sim-%'"
                    ).fetchone()[0]
                    == 2
                )
            print(
                "PASS · 390px composer, Lagos conversion, simulated server publishing after tab closed"
            )
            b.close()
    finally:
        for p in procs:
            p.terminate()
        for p in procs:
            p.wait()

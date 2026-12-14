# Optional refresh of the bundled UI plates from an adjacent QFold checkout.
from pathlib import Path
import sys, os, json, tempfile, secrets
from cryptography.fernet import Fernet
from werkzeug.security import generate_password_hash
from playwright.sync_api import sync_playwright
from PIL import Image
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from threading import Thread
from werkzeug.serving import make_server

dest = Path.cwd() / "assets"
os.chdir("../desk")
sys.path.insert(0, os.getcwd())
temp = tempfile.TemporaryDirectory()
password = secrets.token_urlsafe()
origin = "http://127.0.0.1:18785"
os.environ.update(
    DATA=temp.name,
    ORIGIN=origin,
    PUBLISH="dry",
    SESSION_KEY=secrets.token_hex(),
    TOKEN_KEY=Fernet.generate_key().decode(),
    OWNER_HASH=generate_password_hash(password),
    X_ENABLED="no",
)
from app import app

server = make_server("127.0.0.1", 18785, app, threaded=True)
Thread(target=server.serve_forever, daemon=True).start()
Image.new("RGB", (900, 900), "#fdd99e").save(Path(temp.name) / "Dusk.jpg")
with sync_playwright() as x:
    b = x.chromium.launch(executable_path="/usr/bin/chromium")
    p = b.new_page(
        viewport={"width": 390, "height": 844},
        device_scale_factor=3,
        is_mobile=True,
        color_scheme="dark",
        reduced_motion="reduce",
        locale="en-GB",
        timezone_id="Africa/Lagos",
    )
    p.set_default_timeout(8000)
    p.route(
        "**/*",
        lambda r: (
            r.continue_() if r.request.url.startswith(origin + "/") else r.abort()
        ),
    )
    p.goto(origin)
    p.click(".storytop .signin")
    p.fill("[type=password]", password)
    p.click("#owner .primary")
    p.click('.storytop a[href="#overview"]')
    p.click(".new")
    p.set_input_files("[name=file]", Path(temp.name) / "Dusk.jpg")
    p.fill("[name=ig]", "Last light on the lake.")
    p.fill("[name=threads]", "Where do you go to switch off?")
    due = datetime.now(ZoneInfo("Africa/Lagos")) + timedelta(days=2)
    p.fill("[name=due]", due.strftime("%Y-%m-%dT20:00"))
    p.locator("#composer h1").click()
    p.evaluate("document.fonts.ready")
    p.evaluate("scrollTo(0,0)")
    p.wait_for_timeout(650)

    def snap(name):
        p.screenshot(path=str(dest / (name + ".png")), animations="disabled")

    def info(sel):
        print(sel, p.locator(sel).first.bounding_box())

    snap("compose")
    for sel in ["#preview img", "#preview", ".chips", "nav"]:
        info(sel)
    p.evaluate("scrollTo(0,document.body.scrollHeight)")
    p.wait_for_timeout(600)
    for sel in [
        "#ig",
        "#threads",
        "[name=ig]",
        "[name=threads]",
        "[name=due]",
        "#composer .primary",
    ]:
        info(sel)
    snap("copy")
    for key in ["ig", "threads"]:
        p.locator("#" + key).screenshot(path=str(dest / (key + ".png")))
    p.click("#composer .primary")
    p.wait_for_selector("article .primary")
    p.locator("article .primary").evaluate("e=>e.scrollIntoView({block:'center'})")
    p.wait_for_timeout(650)
    snap("draft")
    info("article .primary")
    p.click("article .primary")
    p.wait_for_selector(".scheduled")
    p.locator("article").evaluate("e=>e.scrollIntoView({block:'center'})")
    p.wait_for_timeout(600)
    snap("planner")
    info("article")
    p.locator("article").screenshot(path=str(dest / "receipt.png"))
    b.close()
server.shutdown()

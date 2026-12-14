import os, time, sqlite3, secrets, re
from pathlib import Path
from contextlib import contextmanager
from cryptography.fernet import Fernet
from itsdangerous import URLSafeSerializer

env = os.environ
if len(env.get("SESSION_KEY",""))<32: raise SystemExit("Set SESSION_KEY using init.py")
now = lambda: int(time.time())
live = env.get("PUBLISH") == "live"
origin = env.get("ORIGIN", "http://127.0.0.1:8000").rstrip("/")
if live and not origin.startswith("https://"):
    raise SystemExit("Live requires HTTPS")
mode = "live" if live else "dry"
os.umask(0o077)
root = Path(env.get("DATA", "state")).resolve() / mode
root.mkdir(parents=True, exist_ok=True)
cipher = Fernet(env["TOKEN_KEY"])
signer = URLSafeSerializer(env["SESSION_KEY"], "ingest-" + mode)
names = {"ig": "Instagram", "threads": "Threads", "x": "X", "tt": "TikTok"}


def configured(p):
    return (
        p == "tt"
        or (p != "x" or env.get("X_ENABLED") == "yes")
        and all(
            env.get(p.upper() + "_" + k)
            for k in (["ID", "SECRET", "VERSION"] if p == "ig" else ["ID", "SECRET"])
        )
    )


@contextmanager
def db():
    c = sqlite3.connect(root / "desk.db", timeout=10)
    c.row_factory = sqlite3.Row
    try:
        with c:
            c.execute("begin immediate")
            yield c
    finally:
        c.close()


with db() as c:
    for f in sorted(Path("migrations").glob("*.sql")):
        c.executescript(f.read_text())


def url(asset):
    return origin + "/fetch/" + signer.dumps([asset, now() + 7200])


def account(c, p):
    return c.execute("select * from accounts where p=?", (p,)).fetchone()


def media(asset):
    return "VIDEO" if asset.endswith(".mp4") else "IMAGE" if asset else "TEXT"


def safe(link):
    return bool(re.fullmatch(r"https://[A-Za-z0-9.-]+/[^\s]*", link))

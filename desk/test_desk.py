import os, tempfile, secrets, io, subprocess, time, shutil
from cryptography.fernet import Fernet
from werkzeug.security import generate_password_hash
import pytest

tmp = tempfile.TemporaryDirectory()
password = secrets.token_urlsafe()
os.environ.update(
    DATA=tmp.name,
    SESSION_KEY=secrets.token_hex(),
    TOKEN_KEY=Fernet.generate_key().decode(),
    OWNER_HASH=generate_password_hash(password),
    PUBLISH="dry",
    ORIGIN="http://127.0.0.1:8000",
    X_ENABLED="no",
)
import app as web, worker as w, providers as pr
from core import *

clock = now()
video = Path(tmp.name) / "v.mp4"
subprocess.run(
    [
        "ffmpeg",
        "-loglevel",
        "error",
        "-f",
        "lavfi",
        "-i",
        "color=blue:s=360x640:r=30:d=4",
        "-c:v",
        "libx264",
        str(video),
    ],
    check=True,
)


@pytest.fixture(autouse=True)
def setup(monkeypatch):
    global client, csrf
    monkeypatch.setattr(time, "time", lambda: clock)
    monkeypatch.setattr(
        pr.requests, "request", lambda *a, **kw: pytest.fail("Unexpected network")
    )
    web.app.testing = True
    client = web.app.test_client()
    with db() as c:
        for table in ("jobs", "posts", "accounts", "failures", "limits"):
            c.execute("delete from " + table)
    client.get("/login")
    with client.session_transaction() as s:
        csrf = s["csrf"]
    assert post("/login", password=password).location == "/"
    with client.session_transaction() as s:
        csrf = s["csrf"]


def post(path, **data):
    return client.post(path, data=dict(csrf=csrf, **data))


def rows():
    with db() as c:
        return [dict(x) for x in c.execute("select * from jobs order by id")]


def advance(n=61):
    global clock
    clock += n


def sample(*ps):
    due = web.local(now() + 125, "%Y-%m-%dT%H:%M")
    post(
        "/draft",
        to=list(ps),
        ig="Frame",
        threads="Making of",
        tt="Manual",
        due=due,
        file=(io.BytesIO(video.read_bytes()), "test.mp4"),
    )
    j = rows()[0]
    assert j["state"] == "draft"
    print("draft", due, "WAT")
    assert client.get("/").status_code == 200
    path = "/post/" + str(j["post"])
    post(path + "/schedule", revision="0")
    assert rows()[0]["state"] == "scheduled"
    with db() as c:
        assert (
            web.local(
                c.execute("select due from posts").fetchone()[0], "%Y-%m-%dT%H:%M"
            )
            == due
        )
    assert not w.tick()
    advance(300)
    print("scheduled → overdue")
    return path


def finish():
    advance()
    for _ in range(12):
        if not w.tick():
            break


def test_claim_and_manual():
    sample("ig", "threads", "tt")
    j = w.claim()
    assert w.claim()["p"] == "threads"
    assert w.claim()["p"] == "tt"
    assert not w.claim()
    w.run(j)
    print(rows()[0]["state"])
    advance(121)
    finish()
    finish()
    first, second, tt = rows()
    print(first["state"], first["remote"])
    assert first["remote"] and second["remote"] and tt["state"] == "manual"
    assert b"Ready to post in TikTok" in client.get("/").data
    post("/manual/" + str(tt["id"]), link="https://www.tiktok.com/example")
    assert rows()[2]["state"] == "published"


def test_cancel():
    path = sample("threads")
    assert post(path + "/cancel", revision="0").status_code == 409
    post(path + "/cancel", revision="1")
    assert not w.tick()


def test_private_media():
    sample("ig")
    with db() as c:
        file = c.execute("select asset from posts").fetchone()[0]
    guest = web.app.test_client()
    for path in ["/", "/asset/" + file, "/callback/ig"]:
        assert guest.get(path).status_code == 302
    assert guest.post("/draft").status_code == 302
    assert client.post("/draft").status_code == 403
    path = url(file).removeprefix(origin)
    advance(3600)
    assert guest.get(path, headers={"Range": "bytes=0-8"}).status_code == 206
    assert guest.get(path + "bad").status_code == 404
    advance(3601)
    assert guest.get(path).status_code == 404


def test_mixed(monkeypatch):
    sample("ig", "threads")

    def action(step, j, t):
        if j["p"] == "threads":
            raise pr.Fault("invalid")
        if j["tries"] == 0 and step == "create":
            raise pr.Fault("Rate limit", 120)
        return pr.provider(step, j, t)

    monkeypatch.setattr(w, "provider", action)
    finish()
    assert rows()[0]["tries"] == 1 and rows()[1]["state"] == "failed"
    advance(119)
    assert not w.tick()
    finish()
    finish()
    assert rows()[0]["state"] == "published"


@pytest.mark.parametrize(
    "result,expected", [("FINISHED", "review"), ("PUBLISHED", "published")]
)
def test_lost(monkeypatch, result, expected):
    sample("ig")
    sent = []

    def action(step, j, t):
        if step == "publish":
            sent.append(1)
            assert rows()[0]["state"] == "sending"
            raise pr.Fault("timeout", 30, True)
        if step == "check":
            return result
        return pr.provider(step, j, t)

    monkeypatch.setattr(w, "provider", action)
    for _ in range(6):
        finish()
    assert len(sent) == 1 and rows()[0]["state"] == expected


def test_reconnect(monkeypatch):
    sample("threads")
    monkeypatch.setenv("THREADS_ID", secrets.token_hex())
    monkeypatch.setenv("THREADS_SECRET", secrets.token_hex())
    monkeypatch.setattr(w, "live", True)
    with db() as c:
        c.execute(
            "insert into accounts values(?,?,?,?,?)",
            (
                "threads",
                "simulation",
                "owner",
                cipher.encrypt(os.urandom(12)),
                now() - 1,
            ),
        )
    w.tick()
    assert rows()[0]["state"] == "reconnect"
    post("/connect/threads")
    assert client.get("/callback/threads?state=wrong").status_code == 403
    post("/connect/threads")
    with client.session_transaction() as s:
        state = s["oauth"][1]
    monkeypatch.setattr(
        web,
        "exchange",
        lambda *args: (
            "threads",
            "simulation",
            "owner",
            cipher.encrypt(secrets.token_hex().encode()),
            now() + 900000,
        ),
    )
    assert (
        client.get(
            "/callback/threads?state=" + state + "&code=" + secrets.token_hex()
        ).status_code
        == 302
    )
    finish()
    finish()
    assert rows()[0]["state"] == "published"


@pytest.mark.parametrize("p", ["ig", "threads"])
def test_official_flow(monkeypatch, p):
    monkeypatch.setenv("IG_VERSION", "v26.0")
    monkeypatch.setattr(pr, "live", True)
    calls = []

    def reply(method, url, **kw):
        calls.append(url)

        class Response:
            status_code = 200

            def json(self):
                return [
                    {"id": 12},
                    {"status": "FINISHED", "status_code": "FINISHED"},
                    {"id": 34},
                    {"permalink": "https://example.org/post"},
                ][len(calls) - 1]

        return Response()

    monkeypatch.setattr(pr.requests, "request", reply)
    sample(p)
    finish()
    advance(60)
    finish()
    assert (
        rows()[0]["remote"] == "34"
        and len(calls) == 4
        and calls[2].endswith("_publish")
    )
    assert rows()[0]["link"]


def test_invalid():
    with pytest.raises(ValueError):
        web.validate({"ig": "hello"}, "")
    with pytest.raises(ValueError):
        web.validate({"threads": "a" * 501}, "")
    web.validate({"threads": "just text"}, "")


@pytest.mark.parametrize("p", ["ig", "threads"])
def test_login_exchange(monkeypatch, p):
    for k in ("ID", "SECRET"):
        monkeypatch.setenv(p.upper() + "_" + k, secrets.token_hex())
    monkeypatch.setenv("IG_VERSION", "v26.0")
    token = secrets.token_hex()
    answers = iter(
        [
            dict(user_id=1, permissions=pr.scopes[p], access_token=secrets.token_hex()),
            dict(access_token=token, expires_in=5184000),
            dict(username="owner"),
        ]
    )
    monkeypatch.setattr(pr, "call", lambda *args, **kwargs: next(answers))
    post("/connect/" + p)
    with client.session_transaction() as s:
        state = s["oauth"][1]
    path = "/callback/" + p + "?state=" + state + "&code=" + secrets.token_urlsafe()
    assert client.get(path).status_code == 302
    assert client.get(path).status_code == 403
    with db() as c:
        a = account(c, p)
        assert (
            token.encode() not in a["token"]
            and cipher.decrypt(a["token"]) == token.encode()
        )
    advance(86400 * 52)
    monkeypatch.setattr(w, "live", True)
    monkeypatch.setattr(
        w,
        "refresh",
        lambda *args: dict(access_token=secrets.token_hex(), expires_in=5184000),
    )
    w.maintain()
    with db() as c:
        assert account(c, p)["expires"] > a["expires"]
    # The browser session has expired during the simulated 52 days.
    assert post("/disconnect/"+p).location=="/login"
    client.get("/login")
    with client.session_transaction() as s: nonce=s["csrf"]
    client.post("/login",data={"csrf":nonce,"password":password})
    with client.session_transaction() as s: nonce=s["csrf"]
    client.post("/disconnect/"+p,data={"csrf":nonce})
    with db() as c:
        assert not account(c, p)


def test_rate_headers(monkeypatch):
    class Reply:
        status_code = 429
        headers = {"Retry-After": "600"}

        def json(self):
            return {}

    monkeypatch.setattr(pr.requests, "request", lambda *args, **kwargs: Reply())
    with pytest.raises(pr.Fault) as e:
        pr.call("GET", "https://example.invalid")
    assert e.value.retry == 600


def test_image_edit():
    name = secrets.token_hex(16) + ".jpg"
    subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-f",
            "lavfi",
            "-i",
            "color=black:s=640x640",
            "-frames:v",
            "1",
            str(root / name),
        ],
        check=True,
    )
    web.validate({"ig": "", "threads": ""}, name)
    post(
        "/draft", to=["ig"], file=(io.BytesIO((root / name).read_bytes()), "still.jpg")
    )
    j = rows()[0]
    post("/draft", id=j["post"], revision=0, to=["ig", "threads"], ig="Edited")
    assert len(rows()) == 2 and rows()[0]["caption"] == "Edited"
    assert b"Edited" in client.get("/?edit=" + str(j["post"])).data


def test_threads_recovery(monkeypatch):
    sample("threads")
    w.tick()
    with db() as c:
        c.execute("update jobs set state='sending',lease=0,next=0")
        c.execute(
            "insert into accounts values(?,?,?,?,?)",
            (
                "threads",
                "simulation",
                "owner",
                cipher.encrypt(secrets.token_hex().encode()),
                now() + 900000,
            ),
        )
    monkeypatch.setenv("THREADS_ID", secrets.token_hex())
    monkeypatch.setenv("THREADS_SECRET", secrets.token_hex())
    monkeypatch.setattr(w, "live", True)
    steps = []

    def action(step, j, t):
        steps.append(step)
        return {"check": "PUBLISHED", "publish": "88", "link": "https://example.org/p"}[
            step
        ]

    monkeypatch.setattr(w, "provider", action)
    finish()
    assert steps == ["check", "publish", "link"] and rows()[0]["remote"] == "88"


def test_parallel_claim():
    from concurrent.futures import ThreadPoolExecutor

    sample("ig")
    with ThreadPoolExecutor(max_workers=2) as pool:
        claims = list(pool.map(lambda _: w.claim(), range(2)))
    assert sum(job is not None for job in claims) == 1


def test_x_text_only(monkeypatch):
    assert not configured("x")
    monkeypatch.setattr(pr, "live", True)
    calls = []

    def simulated(method, endpoint, token, **kw):
        calls.append((method, endpoint, kw))
        return {"data": {"id": "42"}}

    monkeypatch.setattr(pr, "call", simulated)
    j = dict(p="x", target="owner", caption="Text only", asset="ignored.mp4")
    assert pr.provider("publish", j, secrets.token_hex()) == "42"
    assert calls == [("POST", "https://api.x.com/2/tweets", {"json": {"text": "Text only"}})]


def test_threads_text_payload(monkeypatch):
    monkeypatch.setattr(pr, "live", True)

    def simulated(method, endpoint, token, **kw):
        assert kw["data"] == {"media_type": "TEXT", "text": "One line"}
        return {"id": "123"}

    monkeypatch.setattr(pr, "call", simulated)
    j = dict(p="threads", target="owner", caption="One line", asset="")
    assert pr.provider("create", j, secrets.token_hex()) == "123"

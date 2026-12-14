# Verification

Use a clean checkout with Python 3.12, venv, and FFmpeg/FFprobe on PATH (the test fixture uses the `libx264` encoder). Install the pinned app dependencies and test tools into the virtual environment, not system Python. No provider IDs, accounts, paid services or posts are needed.

```sh
cd desk
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt pytest
.venv/bin/python -m pytest -q test_desk.py
```

The tests create a temporary state directory and generated fixture media. The suite uses mocked provider responses for scenarios such as cancellation, expired credentials, and some uncertain delivery outcomes. Passing mocked tests establishes behavior for those fixtures, not provider approval or actual delivery.

## Clean-checkout evidence: 14 December 2026

Tested runtime tree at `c9306871a4a9968cc1ab82aecb7c4710d4810854` on Linux with Python 3.12.16, FFmpeg 7.1.6 and pytest 9.2.0. The app's pinned runtime packages came from PyPI wheels and were installed in a disposable virtual environment. The test process used temporary state, a clean environment with no provider credentials, and blocked outbound IPv4/IPv6 socket connections in Python.

- `test_desk.py`: **38 passed, no skips**, 9.03 seconds. This exercises the authenticated Flask test client and dry-run worker logic against local SQLite, including simulated delivery and manual handoff. It does not prove live provider publishing or a browser session with separately launched services.
- `preview.py`: generated both portable HTML files, `QFold.html` (20,012,879 bytes) and `QFold-Channels.html` (1,405,075 bytes). Both were checked for HTML content and embedded media; playback and interaction were not verified in a browser during this run.
- No production deployment, provider login, or Cloud account was used.

This evidence applies to the existing checkout with its demo asset set. A smaller rights-cleared distribution must be tested again with its final assets.

## Browser and independent worker evidence for the MIT candidate

On 14 December 2026, the separately packaged QFold Core MIT release candidate was freshly extracted and every file checked against its manifest. Archive SHA-256: `1a220232cca2c1e82fc418a42a7ec2d0be72e07e0900d7ad05166e4e9fad67e2`. The candidate uses original synthetic media rather than the repository’s campaign archive.

- **Browser:** `test_home.py` passed all 3 cases (desktop, mobile-sized Chromium, and offline portable demo) in 14.38 seconds with Google Chrome for Testing Headless Shell 151.0.7922.34 on Linux.
- **Independent worker:** `mobile.py` exited successfully using separate local Gunicorn and worker processes. With the viewport set to 390 px and the browser set to New York time, it verified the Lagos schedule. After the test made the jobs due and closed the browser tab, the worker recorded two simulated publications in temporary SQLite. Gunicorn’s optional control server logged a permission warning; the site and worker scenario still passed.
- **Scope:** this is evidence for the exact candidate and a simulated workflow. It does not establish live provider publishing, testing on a physical phone, or a public release.

## Browser checks

With Python Playwright and a working system Chromium executable named `chromium`:

```sh
.venv/bin/python -m pip install playwright
.venv/bin/python -m pytest -q -rs test_home.py
.venv/bin/python mobile.py
```

Desktop and phone-sized viewports are not physical-device tests. The mobile workflow test also requires a writable temporary directory and available loopback port as documented in the [dashboard guide](../desk/README.md). Report skips explicitly; absence of a browser or a skipped test is not a pass.

## Evidence to collect for a tagged release

Record the commit SHA, OS, exact Python/FFmpeg/Chromium versions when used, commands, exit statuses, and the counts of passed, failed and skipped checks. Keep evidence synthetic. Include one screenshot or recording of the exact release's schedule → simulated delivery → per-channel history path, or state if evidence comes from an earlier build. Do not publish tokens, signed URLs, production data, or real provider responses with test logs.

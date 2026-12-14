# Verification

Use a clean checkout with Python 3.12, venv, and FFmpeg/FFprobe on PATH (the test fixture uses the `libx264` encoder). Install the pinned app dependencies and test tools into the virtual environment, not system Python. No provider IDs, accounts, paid services or posts are needed.

```sh
cd desk
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt pytest
.venv/bin/python -m pytest -q test_desk.py
```

The tests create a temporary state directory and generated fixture media. The suite uses mocked provider responses for scenarios such as cancellation, expired credentials, and some uncertain delivery outcomes. Passing mocked tests establishes behavior for those fixtures, not provider approval or actual delivery.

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

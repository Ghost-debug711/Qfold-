# Kivo · Private publishing workspace

Private, single-owner Flask app. A standalone Python worker polls SQLite on one always-on Linux host. Live publication has **not been verified**. The shipped configuration simulates publishing, with no credentials needed. No public signup or web-accessible worker trigger.

## Run from checkout

Use Linux, Python 3.12 with venv, tzdata and FFmpeg (ffprobe and ffmpeg on PATH). Run in the project directory.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python init.py
./run worker &
./run web
```

Set a new passphrase when prompted. Open http://127.0.0.1:8000 exactly. Use the foreground web process and a separate terminal for the worker if preferred. Stop the worker too when finished. init.py exclusively creates the private, shell-sourced .env with a salted owner hash and independent keys. Never source an untrusted file. Quote provider secrets with single quotes. Never commit secrets or state. The Git allow-list intentionally ignores unrecognized files.

Choose a JPEG or MP4 for Instagram and Threads, or uncheck Instagram for text. Enter separate captions, select a future Lagos minute and save. Review the dated card and confirm simulation. The agenda groups by Lagos calendar day. Completed entries move to History. A tab can be closed. Reopen or refresh for results. Editing returns the post to draft and requires confirmation again. A claimed job may already be in flight. Refresh after a conflict. Cancel remaining individual jobs when a sibling destination has finished.

## Local verification

```sh
.venv/bin/python -m pip install pytest playwright
.venv/bin/python -m pytest -qs
.venv/bin/python mobile.py
```

The last test requires system Chromium named chromium, available loopback port 18786 and write access to /tmp. It launches Gunicorn and the worker in a temporary directory with a generated owner, uses a 390 px viewport in New York, checks Lagos against the UTC epoch, advances the job deadline in the temporary DB, closes the tab and checks both simulated results. Its screenshot is /tmp/desk-mobile.png. No credentials or external network needed for tests after installation. Tests use generated media and temporary keys. Example trace from the dry-run suite:

    draft → scheduled → overdue → processing (container saved)
          → ready → sending → linking (remote ID saved) → published sim-1

## Deployment on an owner-controlled server

Use a dedicated always-on Linux machine with persistent local disk, working clock synchronization, Python 3.12, FFmpeg, systemd and an HTTPS reverse proxy. This is a single-host setup. Do not use ephemeral functions, a sleeping development workspace or SQLite over a shared network filesystem. No deployment was changed. The separate worker was tested locally, including after closing the browser. The production host and TLS configuration still need verification.

1. Provision an unprivileged desk service user and group. Place the private checkout under /opt/desk and run the installation steps there as desk through init.py. Ensure /opt/desk/state exists, owned by desk, mode 0700, .env mode 0600, and the checkout is readable by desk. Keep the code read-only to the service. Keep the secrets outside any web root. Migrations in migrations/ run on startup and must remain idempotent.
2. Set ORIGIN to the exact HTTPS origin without a path or trailing slash. Keep PUBLISH=dry initially. Use a dedicated hostname. Adapt Caddyfile.example for Caddy with DNS and ports 80/443 configured. Proxy to loopback only, allow long uploads, preserve the original Origin header, disable access logs, caching and URL tracing. Never log query strings, signed paths, headers, forms, provider bodies or .env. Keep Flask debug off. Static CSS/JS and expiring signed fetch URLs are intentionally accessible without a session. The provider must be able to reach /fetch/* without a VPN challenge. Keep /callback/* reachable from the authenticated owner's browser. Restrict the rest to your VPN if desired.
3. Install both processes with systemd as root.

```sh
install -m 0644 desk@.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now desk@web desk@worker
systemctl is-active desk@web desk@worker
```

4. Test a dry schedule from your phone and check History after closing it. Verify the worker comes back after reboot. Monitor service status, free space and clock. Back up the database with SQLite's backup API and back up media and keys separately with encryption. Do not restore an old queue straight into live mode. Review it against published profiles first.
5. **Only after owner approval** stop both services, configure provider credentials and set PUBLISH=live. Start both and connect the real accounts. Settings are read at startup. Dry and live have independent accounts, sessions, signed URLs, uploads and queues in state/dry and state/live. Drafts never migrate between modes. Connect performs real OAuth if configured even in dry mode, so leave IDs blank for isolated testing. To halt publishing stop desk@worker. Already accepted requests cannot be recalled. When resuming, overdue jobs run immediately. Check old jobs before a restart.

No scheduler subscription. Costs are the existing host, domain, storage, backups, network and any platform charges. No host, credits or recharge purchased. This build has no automated media deletion. Limit disk access and implement retention appropriate to your studio. Keep private backups. To push, use only a verified private GitHub repository controlled by SG LABZ. Check the staged filenames and diff before committing.

## Connections

Only enable accounts you own. OAuth state is single-use for ten minutes and bound to the browser session. Tokens are encrypted with Fernet. Losing TOKEN_KEY requires reconnection. Disconnect deletes the local grant, not the provider's own authorization. Revoke it in the provider's connected apps settings too. Reconnecting the same profile resumes blocked jobs, including overdue ones. A different profile cannot take over a scheduled job. Meta tokens are exchanged for long-lived grants. The live worker checks for renewal every six hours within ten days of expiry. Expired or revoked access requires reconnecting. X deliberately requests no offline access.

### Instagram with Instagram Login

1. In [Meta for Developers](https://developers.facebook.com/apps/) create/select an app and add the Instagram API use case with Instagram Login. Under Instagram → API setup with Instagram login add your **Business or Creator** account, approve the invitation in Instagram → Settings → Website permissions → Apps and websites → Tester invites if prompted. Personal accounts must switch to professional. No Facebook Page login is used.
2. Under Set up business login add the exact valid OAuth redirect URI ORIGIN/callback/ig, substituting the HTTPS origin. Use the **Instagram** app ID and app secret for IG_ID and IG_SECRET. Set IG_VERSION to the supported Graph API version selected in your dashboard including the v prefix (for example v26.0). Restart both processes.
3. In Connections select Instagram → Connect, sign in at Instagram and grant instagram_business_basic and instagram_business_content_publish. Standard Access covers professional accounts you own/manage and have added to this app. External clients require Advanced Access, App Review and any required business verification. Confirm the displayed handle before scheduling.
4. The worker posts to /{ig-id}/media, polls status_code and publishes with /media_publish only after FINISHED. For a normal success it stores the media ID first and then asks for permalink. If a lost response is reconciled as PUBLISHED but the ID is missing, check the profile. No repost is attempted.

[Login, scopes and access](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/business-login/) · [Publishing](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/content-publishing/) · [Media reference](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media/)

### Threads

1. In Meta App Dashboard select the Threads API use case. Open App roles → Roles → Add People → Threads Tester. Invite your profile. Sign in to Threads → Account settings → Website permissions and accept the tester invitation. Accepted testers can authorize publication without Advanced Access. A non-role user requires a published app, App Review and Advanced Access to the required permissions. This dashboard remains single-owner.
2. In the Threads API settings enter ORIGIN/callback/threads as the redirect URI. Copy the Threads app ID and secret to THREADS_ID and THREADS_SECRET. Restart both services. Choose Threads → Connect and grant threads_basic and threads_content_publish.
3. The worker creates a TEXT, IMAGE or VIDEO container via graph.threads.com/v1.0/{user-id}/threads, waits about 30 seconds, checks status and calls /threads_publish. It stores the post ID, then fetches permalink. Only after PUBLISHED is confirmed does it use the documented same-creation-ID recovery call for a missing Threads ID.

[Tester access](https://developers.facebook.com/documentation/threads/get-started/) · [Login](https://developers.facebook.com/docs/threads/get-started/get-access-tokens-and-permissions/) · [Long-lived tokens](https://developers.facebook.com/docs/threads/get-started/long-lived-tokens/) · [Posts and limits](https://developers.facebook.com/docs/threads/posts/) · [Status and ID recovery](https://developers.facebook.com/documentation/threads/troubleshooting/)

### X and TikTok

X is disabled. After separate cost approval only, open the X Developer Console → app → User authentication settings → OAuth 2.0 → Web App (confidential), enable read/write, add the website origin and ORIGIN/callback/x. Set X_ID and X_SECRET to the OAuth 2 client ID and secret and X_ENABLED=yes, restart and choose Connect. PKCE uses tweet.read, tweet.write and users.read. Text-only POST /2/tweets. Shared media is omitted for X. Reconnect when the short-lived grant expires. Never assume Connect is free because it reads the current user. [Pricing](https://docs.x.com/x-api/getting-started/pricing) lists USD 0.015 per create, 0.200 with a URL and 0.010 per standard user read at review time. Check console rates and spending controls before enabling. No automatic credit purchase. [OAuth](https://docs.x.com/fundamentals/authentication/oauth-2-0/authorization-code) · [Posting](https://docs.x.com/x-api/posts/create-post)

TikTok requires no credentials. At the due time open Ready to post in TikTok, copy the caption, download the prepared MP4, post in TikTok and confirm manually with an optional HTTPS link. No direct posting or automatic success. [Direct Post guidelines](https://developers.tiktok.com/doc/content-sharing-guidelines/)

## Validation and delivery behaviour

- Conservative supported subset. Instagram JPEG 320–1440 px wide, ratio 4:5 through 1.91:1. Caption 2,200 characters, 30 hashtags, 20 mentions. Reels 3–900 seconds. Threads JPEG/PNG, video up to 300 seconds, five links, conservative 500 UTF-8 bytes. Images ≤8 MB, each dimension ≤4096. X uses a conservative 280-byte budget with at least 23 per explicit HTTP URL. Manual TikTok captions ≤2,200. These local caps can reject valid platform content.
- MP4 ≤300 MB, progressive H.264 yuv420p, width ≤1920, aspect 0.1–10, 23–60 fps, average video bitrate ≤25 Mbps, optional mono/stereo AAC ≤48 kHz. Export closed GOP. FFmpeg copies video, prepares AAC at 128 kbps, moves the index forward and removes edit lists. The prepared copy is used for handoff. Preflight cannot guarantee provider acceptance, e.g. peak bitrate, closed GOP or content policies.
- Signed bearer URLs cover one random file for two hours, support range requests and are minted at container creation, including retries. The worker checks processing for about five minutes. Each job uses a database transaction, 120-second claim and fencing counter. The committed sending marker survives crashes. Temporary errors back off up to five retries with rate-limit floors. Uncertain sends enter reconciliation, or review for X. Review means inspect the profile before making a new draft. Failed destinations need correction and a separate new draft. Scheduling sets the start of delivery, not a guarantee of exact appearance time.

## Interface

The mobile composer and desktop queue use server-rendered Jinja, local CSS, inline SVG and vanilla JavaScript. No external design services or runtime CDNs are required. UI guidance came from [Web Design Intelligence](https://github.com/envforge-dev/web-design-intelligence), [Hallmark](https://github.com/Nutlope/hallmark) and [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0). The frame illustration is original. The browser test also captures the mobile composer in /tmp/compose.png and desktop queue in /tmp/desktop.png using synthetic content.

## Kivo planner

Compose, Planner and Connections share one page. Switching navigation tabs preserves unsaved work in that tab. Save before leaving or reloading. Preview switches between selected captions and media and approximates the content only. Save draft first, then confirm scheduling in Planner. Tap a date to narrow the agenda or tap it again for all dates. Use date prefills the composer in Lagos time, retaining any existing time or suggesting noon. Review that time before saving. Select History to see completed and cancelled posts. Needs attention includes errors, reconnects, uncertain sends and manual handoffs.

Workflow references reviewed during design include [Buffer Publish](https://buffer.com/publish) and [Hootsuite Publishing](https://www.hootsuite.com/platform/publishing). Neither service receives app data.

The folded artwork uses local SVG and CSS. The upload area responds to pointer, keyboard focus and scroll. The planner uses view timelines when supported. Browsers without scroll timelines keep the regular layout. Reduced motion disables transitions and animations. The browser smoke test checks this preference and captures /tmp/access.png before entering credentials.

## Overview

Overview opens from the signed-in home. The rolling 7 and 28 day views include today in Africa/Lagos. Counts include published and linking destinations grouped by original due date. The comparison uses the preceding equal period. Next 7 days includes today and counts scheduled jobs only. The ring gives all-channel totals. Select a channel to narrow the main chart and inspect a bar for the exact date and amount. Workspace links count posts with at least one matching destination. These are internal queue outcomes, with no audience metrics or new provider permissions. The app never seeds sample data.

DM Sans and Manrope variable Latin fonts are served from static/ with their respective SIL Open Font Licenses. No remote font requests are needed.

## Day-to-night homepage

The private home is a single full-screen landscape with six scroll stops. Scroll, swipe, focus the scene and use Page Down, or use the bottom chapter controls. Open workspace takes you to #overview. Select the Kivo wordmark to return. The landscape is decorative and all post captions and status examples are illustrative. No API calls are made by the story.

Edit headings and the custom ridge lettering in templates/home.html. static/story.css controls the sky, typography, transitions and lighting. static/story.js draws repeatable SVG mountain profiles and pine trees, then maps actual scroll position to the CSS scene. Reduced motion switches scenery at chapter boundaries and disables smooth scrolling.

Kivo is a browser app. Use an authenticated HTTPS deployment for access on phones or other computers. Windows and macOS refer to browser clients. The server setup remains Linux. No native packages or cross-platform certification are included.

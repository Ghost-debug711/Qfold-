# QFold

QFold is a self-hosted, single-owner workspace for preparing and scheduling social posts. Write a caption for each channel, review what will be sent, and see the result for each destination. Start in dry-run mode to try the workflow without connecting an account or posting anything.

[Watch the 27-second mobile walkthrough](showcase/QFold-Workflow-27s.mp4) · [See the homepage](showcase/QFold-Homepage.jpg) · [Read the sample workflow](desk/HOMEPAGE.md)

## Why QFold

A post can succeed on one channel and need attention on another. QFold keeps those outcomes separate. The included sample lets you simulate a successful delivery and an expired connection, then see what needs your attention without losing the successful result. The private app separates the editor from the job worker so the browser does not have to stay open while jobs are due.

## Try it without an account

On Linux with Python 3.12 and venv, start from a checkout:

```sh
cd desk
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python preview.py
```

Open the generated `QFold.html` from the repository root. The portable preview uses sample data and does not run the scheduler or publish. Start with **Try this post**, give Instagram and Threads different captions, and simulate delivery. The built-in alternative `preview.py --serve` binds to all interfaces on port 3000; only use it on a trusted network. It is not a production server.

## Use the workspace

The [dashboard guide](desk/README.md) covers the authenticated Flask app, SQLite queue, separate Python worker, media tooling and deployment. Run the workspace in dry-run mode first and leave provider credentials blank. QFold is single-owner and single-host. It is not a multi-tenant service.

| Workflow | What is available |
| --- | --- |
| Draft, preview and schedule | Separate channel captions and destinations; review before confirming the schedule. |
| Dry-run delivery | Simulated results, history and follow-up without connecting an account. |
| TikTok handoff | Copy the caption and download the video for manual posting. QFold does not send it to TikTok. |
| Provider adapters | See the [dashboard guide](desk/README.md) for platform-specific restrictions. Live publishing has not been verified. |

## Self-hosted Core and future Cloud

The existing app is designed to run on an owner-controlled machine. The planned **QFold Core** release keeps the usable dashboard, scheduler and dry run self-hostable. **QFold Cloud** would be optional managed hosting and is not available today. See the [Core and Cloud boundary](docs/CORE-AND-CLOUD.md) for the release checks.

## Verify and contribute

Run the focused dry-run tests and optional browser suite in [Verification](docs/VERIFICATION.md). See [Contributing](CONTRIBUTING.md), [Roadmap](ROADMAP.md), [Security](SECURITY.md) and [Changelog](CHANGELOG.md). The [release checklist](docs/RELEASE-CHECKLIST.md) explains how test results and asset rights are recorded.

The source repository is public. Keep the authenticated owner app, credentials, media uploads and runtime data private. The software currently has no declared project-wide open-source license; do not assume this applies to the campaign films, fonts, or other assets. See the [rights notes](docs/LICENSING.md).

## Project history and creative archive

The application is in [desk](desk/). Earlier archive imports retain source and design iterations; their commit timestamps are import dates, not the original development dates. The [creative archive](docs/SHOWCASE.md) contains campaign studies, screenshots and demos. It is separate from the scheduler's feature claims and is not evidence of live provider use.

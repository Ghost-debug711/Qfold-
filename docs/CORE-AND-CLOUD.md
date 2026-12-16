# QFold Core and QFold Cloud

QFold Core is the planned self-hosted distribution of the existing single-owner application. QFold Cloud is a possible hosted offering. No Cloud service, multi-user features, or billing is available today.

| Capability | Self-hosted Core | Future Cloud |
| --- | --- | --- |
| Compose, preview and schedule posts | Local owner dashboard; separate captions and outcomes by destination | The same workflow on managed infrastructure |
| Scheduler and history | Background worker and SQLite under the operator's control | Managed workers, monitoring, backups and recovery |
| Credential-free evaluation | Dry-run workspace and local sample; synthetic data and no account connection required | Optional hosted sandbox, if built |
| TikTok handoff | Caption and file for manual posting | Same manual handoff unless a separately authorized capability is verified |
| Team access, billing and support | No Cloud account, key, telemetry, or entitlement check should be needed for the Core workflow | Planned, not implemented; needs its own authorization, privacy and reliability review |

## What exists today

The public source includes a Flask dashboard, SQLite state, local shell launcher, separate Python worker, migrations and media validation. The documented local path uses Python, FFmpeg and app dependencies, not a QFold-hosted service. The application defaults to dry-run. Keep provider IDs blank while testing: configuring them can enable real OAuth even in dry-run. Live delivery is not verified and any actual provider use would depend on that provider's approval and the operator's authorization.

## What a standalone release must prove

1. Start the dashboard and worker on a clean Linux checkout with documented dependencies, temporary state and credentials generated locally. No Cloud endpoint, paid account or provider secrets.
2. Use synthetic assets to draft, preview and confirm a schedule. Close the browser, let the separate worker run, reopen it and confirm that history shows independent per-destination outcomes.
3. Check an unavailable or uncertain delivery in simulation. Preserve a successful sibling destination; never label the simulated outcome as real publication.
4. Package the necessary UI and test assets. The current preview and tests reference media under `desk/static/`; stripping videos blindly would break the quick start or parts of the suite. Keep only cleared assets with documented rights, or replace them with original fixtures and rerun the same tests.
5. Keep queue state, provider secrets, signed media URLs and real uploads out of Git. Keep Cloud-specific tenancy and billing outside the required local path. See [Verification](VERIFICATION.md) and [Licensing](LICENSING.md).

## Licensing boundary

The repository is publicly readable but does not yet declare an open-source software license. The intended split is an explicit license for rights-cleared Core software and its documentation; separate terms for assets and a separate service agreement for any future Cloud service. Do not assume the software grant covers campaign films, music, stills, third-party fonts, or other media. Document and preserve their own notices. Do not describe the release as open source until the maintainer has authorized that scope and the license is present.

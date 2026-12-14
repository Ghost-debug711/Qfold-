# Contributing to QFold

Start with a reproducible problem. Good first reports cover caption separation, scheduling across time zones, cancellation, handling a lost response, or the mobile handoff.

1. Use the portable demo or a fresh dry-run workspace with provider IDs blank. Do not connect real accounts to reproduce an issue.
2. Search existing issues. For a new issue, include the commit SHA, OS, Python and browser versions, the selected destination, and the expected and observed results. For a scheduling issue, give the selected local time and timezone, UTC equivalent, and actual outcome.
3. For a proposed fix, add a focused regression test. Keep provider traffic mocked, use synthetic media, and report both passing and skipped checks. Start with [Verification](docs/VERIFICATION.md).
4. Keep the change scoped. Explain any new dependency, required permissions, or newly affected destination. State whether the change affects the portable sample, the authenticated app or the worker.

Never attach credentials, signed media links, production logs, real uploads, private screenshots or personal information. For a sensitive defect, follow [Security](SECURITY.md) instead of posting an issue. If contribution or distribution rights are unclear, wait until the repository declares the scope of its license.

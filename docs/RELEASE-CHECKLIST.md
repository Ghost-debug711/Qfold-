# Release checklist

- [ ] Confirm clean-checkout quick start and report exact test outputs using [Verification](VERIFICATION.md).
- [ ] Prove the complete local dashboard-to-worker path without a Cloud account or credentials. Check the [Core and Cloud boundary](CORE-AND-CLOUD.md), including required synthetic demo assets.
- [ ] Verify the portable preview without credentials and label every simulated outcome. Keep live publishing out of the release claims until it is authorized and tested.
- [ ] Clear the release file list and code license with the maintainer. Preserve third-party notices and keep unapproved media, keys and deployment state out. See [Licensing](LICENSING.md).
- [ ] List supported runtimes, limitations and known issues. Record the exact revision and write release notes consistent with the changelog.
- [ ] Once these checks pass, tag the revision. Check that the archive, README and demo links are accessible while signed out.
- [ ] Ask independent testers to reproduce the sample in clean environments and file real issues if needed. Report usage or contribution only when there is evidence.

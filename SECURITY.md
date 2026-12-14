# Security and privacy

QFold is a single-owner workspace. Do not expose the sample server or the owner app to an untrusted network as a shortcut. Follow the owner-controlled deployment guide in [desk/README.md](desk/README.md) for production configuration. In dry-run, leave provider credentials blank: configuring them can still enable real OAuth flows.

If you suspect a security issue, use GitHub's **Security → Report a vulnerability** feature if it is enabled. If it is not available, use a private contact channel already approved by the maintainer. Do not post vulnerability details or sensitive artifacts in public issues or pull requests.

Include the tested commit, which feature was affected, the impact, and a minimal synthetic reproduction. Redact tokens, signed links, authorization headers, account details, uploads, backups and provider responses. Do not probe live services, real accounts or systems outside your authorization.

For ordinary functional bugs, use the [contribution guide](CONTRIBUTING.md). No support period or response SLA has been established.

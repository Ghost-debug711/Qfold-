# Roadmap

The current priority is a dependable dry-run workflow for a single creator. These are proposed milestones, not claims about completed work.

| Priority | Work | How to tell it's done |
| --- | --- | --- |
| First release | Verify a clean checkout and the portable preview. | Another developer follows the docs; the release records versions, command outputs and skips. |
| First release | Declare software and asset rights separately. | The maintainer approves the code scope, inventory and exceptions before tagging. |
| Next | Make test results visible on pull requests. | A least-privilege job runs synthetic dry-run tests without provider secrets. CI and browser results are distinguished. |
| Next | Add a per-channel media preflight. | The composer explains why a synthetic file is rejected for a given destination before an owner confirms. |
| Later | Improve reusable schedules and review controls. | A preview shows dates in Lagos and UTC; no existing schedule moves or auto-publishes without confirmation. |

Live provider validation is a separate step. It requires authorized accounts, provider permission and recorded tests. It is not a prerequisite for the credential-free dry-run demo.

# Repository settings

These settings live in GitHub. Adding files to this repository does not turn them on. The project owner configures them in the GitHub UI.

Nothing here grants access to a person. Do not invent accounts to fill the fields.

## Current repository

Remote: [https://github.com/hosama-adem/OpenShelf](https://github.com/hosama-adem/OpenShelf)

Checked against GitHub on 2026-12-07:

| Item | Observed state |
| --- | --- |
| Visibility | Public |
| Default branch | `main` |
| Issues | Enabled |
| Wiki | Enabled in GitHub; the project documentation lives in this repository, so the wiki can be turned off if you want one place for docs |
| GitHub Pages | Off |
| Branch protection on `main` | Not configured |
| Repository rulesets | None |
| Private vulnerability reporting | Off |
| Secret scanning / push protection | Off |
| Issue labels used by forms | Not created yet (`suggestion`, `broken-link`, `correction`, `developer-tools`, `needs-maintainer-review`) |
| Validate resources workflow | Has run successfully on `main` |

Update this table when the settings change.

## Who can write

Ordinary contributors do not get the Write or Maintain role.

They fork the repository, or they use GitHub's "Edit" button, which opens a pull request from a fork. Both paths are covered in [CONTRIBUTING.md](../CONTRIBUTING.md).

Suggested access while the project is small:

| Person | Repository role | Why |
| --- | --- | --- |
| Project owner ([@hosama-adem](https://github.com/hosama-adem)) | Admin | Owns the repository, sets branch protection, and appoints maintainers |
| Core maintainer | Maintain or Write | Reviews and merges pull requests, after that person is appointed in [MAINTAINERS.md](../MAINTAINERS.md) |
| Everyone else | Read | Opens issues and pull requests from forks |

[.github/CODEOWNERS](../.github/CODEOWNERS) already lists `@hosama-adem`. Add a second username there only after that person accepts the role.

## Branch protection

Protect `main`. GitHub offers classic branch protection and repository rulesets. Either one can express the rules below. Apply them to `main`.

Turn on:

- Require a pull request before merging.
- Require at least **1** approval.
- Dismiss stale approvals when new commits are pushed.
- Require review from Code Owners once you want CODEOWNERS to block merges. With only the owner listed, that setting mainly reminds you to review your own pull requests from forks or collaborator branches.
- Require status checks to pass before merging. Select the **Validate resources** check. It has already run on `main`.
- Require conversation resolution before merging.
- Do not allow force pushes.
- Do not allow deletions.
- Do not allow bypassing the rules, except the project owner if you want a documented emergency path. If you keep admin bypass, say so in the pull request when you use it.

CODEOWNERS does not block a merge by itself. The "Require review from Code Owners" setting does that. The two have to be configured together.

The validation workflow does not approve or merge pull requests. A green check means the Markdown matched the resource rules. A person still decides whether the tool belongs.

## Workflow files

Keep `.github/workflows/` covered by CODEOWNERS so a change to the validator workflow needs the owner's review.

In **Settings > Actions > General**:

- Allow actions for this repository.
- Workflow permissions: **Read repository contents**. Do not give Actions write access for this project. The validation workflow does not need it.

## Issues and labels

Issue forms in `.github/ISSUE_TEMPLATE/` request labels. Create these labels so the forms can apply them. Suggested colors are optional.

| Label | Suggested color | Used for |
| --- | --- | --- |
| `suggestion` | `#0E8A16` | A new tool proposal |
| `broken-link` | `#D93F0B` | A link that no longer works |
| `correction` | `#FBCA04` | A factual mistake in an entry |
| `developer-tools` | `#1D76DB` | The Developer Tools collection |
| `needs-maintainer-review` | `#BFD4F2` | A maintainer still needs to look |
| `good first issue` | `#7057ff` | A small, well-scoped first contribution |
| `help wanted` | `#008672` | Work where community help is welcome |
| `documentation` | `#0075ca` | Docs-only improvements |

GitHub also ships default labels such as `bug` and `enhancement`. Keep them if they help. Prefer the forms when a request fits one.

Blank issues stay enabled so a report that does not fit a form can still be filed.

Before announcing the project, open a few issues yourself and mark the easy ones with `good first issue`. Examples: fix a typo, improve one unclear sentence, or verify a single entry's pricing and license.

## Security and secrets

- Enable private vulnerability reporting (**Settings > Code security**). Reports should not contain a secret in a public issue. See [SECURITY.md](../SECURITY.md).
- This repository should not contain tokens, passwords, or private keys.
- Secret scanning and push protection are worth enabling if your GitHub plan includes them. They are not a substitute for reading workflow changes.

## What automation must not do

- Do not install a bot that merges pull requests when checks pass.
- Do not treat a passing validator run as acceptance of a tool.
- Do not add third-party apps that request write access unless a maintainer has a specific need and reviews the app's permissions.

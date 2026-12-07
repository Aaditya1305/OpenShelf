# Repository settings

These settings live in GitHub. Adding files to this repository does not turn them on. The project owner configures them after creating the remote repository.

Nothing here grants access to a person. Do not invent accounts to fill the fields.

## Repository

- Visibility: **Public**, so people can read and contribute without asking first.
- Default branch: **main**.
- Features worth enabling: Issues, Pull requests, Discussions only if maintainers are ready to watch them. Discussions are optional for the first release.
- Features to leave off until needed: Wikis, GitHub Pages, and projects boards. The library is the Markdown in `collections/`.

## Who can write

Ordinary contributors do not get the Write or Maintain role.

They fork the repository, or they use GitHub's "Edit" button, which opens a pull request from a fork. Both paths are covered in [CONTRIBUTING.md](../CONTRIBUTING.md).

Suggested access while the project is small:

| Person | Repository role | Why |
| --- | --- | --- |
| Project owner | Admin | Creates the repository, sets branch protection, and appoints maintainers |
| Core maintainer | Maintain or Write | Reviews and merges pull requests. Admin is unnecessary for review work |
| Everyone else | Read | Opens issues and pull requests from forks |

Replace the placeholders in [MAINTAINERS.md](../MAINTAINERS.md) and [.github/CODEOWNERS](../.github/CODEOWNERS) with real GitHub usernames before you require code-owner review. A commented CODEOWNERS file assigns nobody.

## Branch protection

Protect `main`. GitHub offers classic branch protection and repository rulesets. Either one can express the rules below. Use whichever screen your account shows, and apply it to `main` only at the start.

Turn on:

- Require a pull request before merging.
- Require at least **1** approval.
- Dismiss stale approvals when new commits are pushed.
- Require review from Code Owners, **after** CODEOWNERS lists real users. Until then, leave this off so GitHub does not wait on accounts that do not exist.
- Require status checks to pass before merging. Select the **Validate resources** check once it has run at least once on `main`.
- Require conversation resolution before merging.
- Do not allow force pushes.
- Do not allow deletions.
- Do not allow bypassing the rules, except the project owner if you want a documented emergency path. If you keep admin bypass, say so in the pull request when you use it.

CODEOWNERS does not block a merge by itself. The "Require review from Code Owners" setting does that. The two have to be configured together.

The validation workflow does not approve or merge pull requests. A green check means the Markdown matched the resource rules. A person still decides whether the tool belongs.

## Workflow files

Keep `.github/workflows/` covered by CODEOWNERS once usernames are real, so a change to the validator workflow needs the owner's review.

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

Blank issues stay enabled so a report that does not fit a form can still be filed. Prefer the forms when they fit.

## Security and secrets

- Enable private vulnerability reporting (**Settings > Code security**). Reports should not contain a secret in a public issue. See [SECURITY.md](../SECURITY.md).
- This repository should not contain tokens, passwords, or private keys.
- Secret scanning and push protection are worth enabling if your GitHub plan includes them. They are not a substitute for reading workflow changes.

## What automation must not do

- Do not install a bot that merges pull requests when checks pass.
- Do not treat a passing validator run as acceptance of a tool.
- Do not add third-party apps that request write access unless a maintainer has a specific need and reviews the app's permissions.

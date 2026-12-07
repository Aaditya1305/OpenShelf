# Contributing to OpenShelf

Thank you for helping the library. You can contribute if you have never used Git. You can propose a change from your own fork; you do not need write access to the original repository.

Repository: [https://github.com/hosama-adem/OpenShelf](https://github.com/hosama-adem/OpenShelf)

There are two ways to contribute:

- **Issues**, if you want a maintainer to make the edit.
- **Pull requests**, if you want to edit the file yourself.

Please read the [Code of Conduct](CODE_OF_CONDUCT.md). Disagreement about a tool is fine. Disrespect is not.

## Easy first contributions

If this is your first open-source change, start small:

1. Fix a typo or unclear sentence in an existing entry.
2. Report a broken link with the issue form.
3. Suggest one tool with the suggestion form, without opening a pull request.
4. Look for issues labeled `good first issue` or `help wanted` once those labels are in use.

You do not need to add a whole new tool on your first try.

## Before you add a tool

1. Search the repository for the name and the website. Duplicates are declined.
2. Use the official website, not a reseller, mirror, or affiliate link.
3. Write the description yourself. Do not paste the vendor's homepage.
4. Check the license on the project site. A free download can still be proprietary.
5. Put the tool in an existing category. New categories and new collections are maintainer decisions. Open an issue to discuss them. Do not add an empty folder.

Current collections:

- [Developer Tools](collections/developer-tools/README.md)
- [AI and AI Agents](collections/ai-and-agents/README.md)

For AI suggestions, remember that a tool license is not the same as a model license.

## Method A — GitHub issues

Use an issue when you do not want to edit Markdown, or when you are unsure the tool fits.

| Form | Use it for |
| --- | --- |
| [Suggest a tool](https://github.com/hosama-adem/OpenShelf/issues/new?template=suggest-tool.yml) | A tool that should be added |
| [Report a broken link](https://github.com/hosama-adem/OpenShelf/issues/new?template=report-broken-link.yml) | A website or docs link that fails |
| [Report incorrect information](https://github.com/hosama-adem/OpenShelf/issues/new?template=report-incorrect-information.yml) | A wrong license, price, platform, or description |

On GitHub, open **Issues**, choose **New issue**, and pick the form. Fields marked required need an answer. If you do not know the license, say so. A maintainer will check it. Guessing "open source" because the tool is free causes extra work for everyone.

A maintainer may ask a follow-up question. You do not have to open a pull request after filing an issue.

The forms request labels such as `suggestion` and `developer-tools`. Those labels work after the project owner creates them. The steps are in [Repository settings](docs/repository-settings.md).

## Method B — Pull requests

A pull request is a proposal. Maintainers review it. Checks can fail without anyone being upset. Fix the report and push again.

You can edit on the GitHub website, or on your computer. Both end as a pull request from your copy of the repository.

### On the GitHub website

This path fits a small edit and is often the easiest first contribution.

1. Sign in to GitHub.
2. Open the category file you want to change, for example [API Development and Testing](collections/developer-tools/api-development.md).
3. Select the pencil icon (**Edit this file**). GitHub asks you to fork the repository if you do not have write access. Fork it.
4. Add or update the entry using the [resource template](templates/resource-template.md).
5. Choose **Propose changes**, then open the pull request against the `main` branch of [hosama-adem/OpenShelf](https://github.com/hosama-adem/OpenShelf).
6. Fill in the pull request checklist.

### On your computer

Install [Git](https://git-scm.com/downloads) first. The examples below use a terminal. Replace `YOUR_GITHUB_USERNAME` with your username. Replace `add-bruno` with a short branch name of your own.

**1. Fork the repository**

On [hosama-adem/OpenShelf](https://github.com/hosama-adem/OpenShelf), select **Fork**. This creates a copy under your account. You can edit that copy. You are not writing to the original.

**2. Clone your fork**

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/OpenShelf.git
cd OpenShelf
```

**3. Create a branch**

```bash
git checkout -b add-bruno
```

Use one branch per tool, or one branch for a single correction.

**4. Edit the category file**

Open the matching file under `collections/developer-tools/` or `collections/ai-and-agents/`. Add the entry in the same shape as the neighbors. The template explains every field:

[templates/resource-template.md](templates/resource-template.md)

Set **Last Verified** to the date you checked the official site, in `YYYY-MM-DD` form.

**5. Look for duplicates**

```bash
git grep -i "bruno" -- collections
```

If the name or the official website is already present, improve the existing entry instead of adding a second one.

**6. Run the validator**

Python 3.11 or newer is enough. The script uses the standard library only. There is nothing to install.

```bash
python scripts/validate_resources.py
```

A passing run means the fields, headings, URL shape, and relative links look right. It does not mean a maintainer has accepted the tool. The script does not download websites. Some sites block robots, so a failed download would not be a fair reason to reject your work.

**7. Commit**

```bash
git add collections/developer-tools/api-development.md
git commit -m "Add Bruno to API development tools"
```

Write the message as a short description of the change. If the commit fails because Git does not know your name yet, Git prints the exact `git config` commands. Set those for your account on your machine. This project does not tell you which name or email to use.

**8. Push the branch to your fork**

```bash
git push -u origin add-bruno
```

`origin` is your fork, not the original repository.

**9. Open the pull request**

GitHub prints a link after the push. You can also open your fork, choose the branch, and select **Compare & pull request**.

The base repository is [hosama-adem/OpenShelf](https://github.com/hosama-adem/OpenShelf). The base branch is `main`. The compare branch is your fork and your branch.

Complete the checklist in the pull request form. Mention the issue number if you have one, for example `Closes #12`.

**10. Respond to review**

If a maintainer asks for a change, edit the files on the **same branch**, then:

```bash
git add collections/developer-tools/api-development.md
git commit -m "Clarify Bruno's license and paid edition"
git push
```

The pull request updates itself. You do not need to open a new one. You do not need write access to the original repository to do this.

If something in the review is unclear, ask. First contributions are expected to need a round of edits.

## What maintainers look for

The review checklist is in [MAINTAINERS.md](MAINTAINERS.md). In short: real tool, official link, right category, original description, accurate price, accurate license, no duplicate, and the template followed.

A maintainer may edit your wording slightly so the collection stays consistent. That is normal.

## After your work is merged

Your Git commits record the contribution under the name you configured in Git. OpenShelf does not keep a separate credits file yet. When people have contributed, that recognition belongs to them.

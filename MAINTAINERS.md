# Maintainers

OpenShelf is reviewed by people. Automation can check the shape of an entry. It cannot decide that a tool is accurate, useful, or welcome.

The project owner is filled in. A second maintainer has not been appointed yet. Leave that row empty until a real person accepts the role in public. Do not invent a name or GitHub username.

## People

| Role | Who | GitHub username |
| --- | --- | --- |
| Project owner | Hosama Adem | [@hosama-adem](https://github.com/hosama-adem) |
| Core maintainer | Not appointed yet | — |

Private contact for [Code of Conduct](CODE_OF_CONDUCT.md) reports: message [@hosama-adem](https://github.com/hosama-adem) directly, or use a private GitHub security advisory once that feature is enabled. Do not put private details in a public issue. A private email can be published here later if the owner wants one.

Community contributors are everyone whose work is merged. There is no credits list until that happens. Git history is the record.

## What each role does

**Project owner**

- Holds the repository, the license choice, and the branch-protection settings.
- Appoints and removes maintainers.
- Makes the final call when maintainers disagree.
- Publishes the private contact for conduct reports.

**Core maintainer**

- Reviews issues and pull requests.
- Checks entries against the checklist below.
- Merges work that meets the project standard, and explains requests for changes in plain language.
- Keeps the tone respectful, especially with first-time contributors.

**Contributors**

- Suggest tools, corrections, and fixes.
- Do not need write access to the repository.
- Can become maintainers later. Contribution does not grant merge rights on its own.

## How an entry is evaluated

A maintainer asks these questions before merging. The same list is in the pull request template so contributors can self-check.

1. **Authenticity.** The tool is a real project, and the entry is not an advertisement.
2. **Official website.** The link is the publisher's site or the project's own repository, not a reseller, mirror, or affiliate link.
3. **Relevance.** It fits Developer Tools and the category file it was added to. A useful tool in the wrong file still needs a change.
4. **Description.** The text is original, specific, and understandable to someone who does not know the tool. Marketing paste is rewritten or declined.
5. **Category.** The category field matches the file. See [the collection index](collections/developer-tools/README.md).
6. **Pricing.** Free, Freemium, or Paid matches how a person can obtain the tool. A free tier is described as Freemium or Free, not as open source.
7. **License.** The license is the one the publisher uses for the software being described. Proprietary, source-available, and open-source licenses are not mixed together. "Not applicable" is only for a hosted service that is not downloaded software.
8. **Duplicates.** The tool is not already listed under another name or URL.
9. **Documentation.** A documentation link is present and points at the publisher's docs.
10. **Formatting.** The entry matches [the resource template](templates/resource-template.md), and `python scripts/validate_resources.py` passes.

The GitHub Actions check covers formatting, required fields, URL shape, duplicate names and websites, and relative links. It does not visit websites, because many sites block automated clients. A green check is not an approval.

## How decisions are made

While only the project owner is appointed, that person reviews and merges work alone. The rules below still apply when a second maintainer joins.

- Small corrections, such as a fixed link or a clearer sentence, can be merged by one maintainer after the checklist passes.
- A new tool needs one maintainer review. If the owner and the core maintainer disagree, they talk in the pull request. The owner decides and writes down why.
- A new category inside Developer Tools, or a new collection, needs the owner to agree that someone will keep it reviewed. When a second maintainer exists, both should agree. Do not add an empty folder "for later."
- Removing a tool is a normal edit when the project is abandoned, the link is unsafe, or the entry cannot be made accurate. Say why in the pull request.

## Appointing a maintainer

The owner offers the role in public, usually in an issue, after a person has reviewed carefully and treated contributors well over time. The invitation names the GitHub account. Merge access starts only after that person accepts.

A maintainer can step down by telling the owner. The owner can remove the role if reviews stop or the [Code of Conduct](CODE_OF_CONDUCT.md) is broken. Say what changed, in private if the reason is personal, and in the issue tracker if the community needs the record.

## Disagreements

Disagree in the pull request or issue, about the entry, not about the person. Assume a good-faith mistake first, especially from a new contributor.

If a conversation gets heated, either maintainer can pause it. Conduct reports go to the private contact above, not into the pull request thread.

Nobody is required to accept every tool. "Not for this list" is a complete outcome when the reason is specific and respectful.

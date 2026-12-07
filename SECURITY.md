# Security

OpenShelf is a documentation repository. It does not run a service, store passwords, or ship an application.

## Report a vulnerability

If you find a credential, a token, or a workflow change that could harm contributors, do not open a public issue that contains the secret.

After the repository is on GitHub, use **Security > Report a vulnerability** so the report stays private. Until private vulnerability reporting is enabled, use the private contact in [MAINTAINERS.md](MAINTAINERS.md).

Broken links and ordinary mistakes belong in the public issue forms:

- [Report a broken link](.github/ISSUE_TEMPLATE/report-broken-link.yml)
- [Report incorrect information](.github/ISSUE_TEMPLATE/report-incorrect-information.yml)

## Workflow permissions

The validation workflow requests read access to repository contents. It does not merge pull requests, approve resources, or write to the repository. See [repository settings](docs/repository-settings.md).

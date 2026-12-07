# Security

OpenShelf is a documentation repository. It does not run a service, store passwords, or ship an application.

## Report a vulnerability

If you find a credential, a token, or a workflow change that could harm contributors, do not open a public issue that contains the secret.

Preferred private path:

1. Use GitHub **Security > Report a vulnerability**, once private vulnerability reporting is enabled on this repository.
2. If that option is not available yet, message the project owner listed in [MAINTAINERS.md](MAINTAINERS.md) privately.

Broken links and ordinary mistakes belong in the public issue forms:

- [Report a broken link](https://github.com/hosama-adem/OpenShelf/issues/new?template=report-broken-link.yml)
- [Report incorrect information](https://github.com/hosama-adem/OpenShelf/issues/new?template=report-incorrect-information.yml)

## Workflow permissions

The validation workflow requests read access to repository contents. It does not merge pull requests, approve resources, or write to the repository. See [repository settings](docs/repository-settings.md).

# DevOps and Infrastructure

Tools for building images, configuring machines, describing infrastructure, and running automation. A hosted cloud account is not the same thing as the open-source tool that talks to it.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## Docker

- Official Website: https://www.docker.com/
- Category: DevOps and Infrastructure
- Type: Desktop application
- Pricing: Freemium
- License: Apache-2.0 for Docker Engine; Docker Desktop is proprietary under the Docker Subscription Service Agreement
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.docker.com/get-started/

### Description

Docker packages software and its dependencies as images and runs them in containers. Docker Engine, the open-source runtime, is Apache-2.0. Docker Desktop, the application most people install on Windows and macOS, is a different license. Desktop is free in some cases, including personal use, education, non-commercial open source, and smaller businesses, and it requires a paid subscription in others. Permission to use Desktop at no charge does not make Desktop open source.

### Key Features

- Build and run OCI container images
- Docker Engine available as open-source software under Apache-2.0
- Docker Desktop as a proprietary installer with subscription rules
- Compose and related docs for multi-container local setups

### Best For

Developers who need a local container workflow and will check whether their organization must pay for Docker Desktop.

### Last Verified

2026-12-03

## Podman

- Official Website: https://podman.io/
- Category: DevOps and Infrastructure
- Type: Command-line tool
- Pricing: Free
- License: Apache-2.0
- Platforms: Linux, with clients for Windows and macOS
- Documentation: https://docs.podman.io/

### Description

Podman runs OCI containers from the command line, including containers that do not need a root daemon. The command shape is close to Docker's, which helps when a document shows `docker` and you are using Podman on Linux. The project is Apache-2.0. Podman Desktop is a related graphical application. Check that application's license separately before assuming it matches the command-line tool.

### Key Features

- Run and build containers from the command line
- Rootless containers on Linux
- Docker-compatible command patterns for common tasks
- Apache-2.0 license for the Podman project

### Best For

Linux developers who want a container engine without the Docker Desktop subscription.

### Last Verified

2026-12-03

## Kubernetes

- Official Website: https://kubernetes.io/
- Category: DevOps and Infrastructure
- Type: Command-line tool
- Pricing: Free
- License: Apache-2.0
- Platforms: Linux for clusters; kubectl on Windows, macOS, and Linux
- Documentation: https://kubernetes.io/docs/home/

### Description

Kubernetes runs containerized applications across a cluster and tries to keep the cluster matching a declared spec. Most day-to-day use is `kubectl` plus YAML manifests. The project is Apache-2.0. Managed platforms such as Amazon EKS, Google GKE, and Azure AKS are sold by those vendors under their own terms. The open-source project does not include a cloud bill.

### Key Features

- Declarative deployments, services, and configuration
- kubectl for inspecting and applying cluster state
- A large ecosystem of controllers and add-ons
- Apache-2.0 license for the project

### Best For

Developers operating, or learning to operate, applications that run as a set of containers across more than one machine.

### Last Verified

2026-12-03

## Helm

- Official Website: https://helm.sh/
- Category: DevOps and Infrastructure
- Type: Command-line tool
- Pricing: Free
- License: Apache-2.0
- Platforms: Windows, macOS, Linux
- Documentation: https://helm.sh/docs/

### Description

Helm installs and upgrades applications on Kubernetes as charts. A chart is a package of manifests plus values you change per environment. Helm talks to a cluster you already have. It does not replace Kubernetes. The project is licensed under Apache-2.0.

### Key Features

- Package Kubernetes manifests as a versioned chart
- Per-environment values files
- Upgrade and rollback of a release
- Apache-2.0 license

### Best For

Developers who deploy the same Kubernetes application to more than one environment and want that package versioned.

### Last Verified

2026-12-03

## Ansible

- Official Website: https://www.ansible.com/
- Category: DevOps and Infrastructure
- Type: Command-line tool
- Pricing: Free
- License: GPL-3.0-or-later for the community package
- Platforms: Linux and macOS as control nodes; managed machines vary by module
- Documentation: https://docs.ansible.com/

### Description

Ansible configures machines using YAML playbooks, usually over SSH. The community package developers install from the Ansible project is free software under GPL-3.0-or-later. Red Hat Ansible Automation Platform is a separate commercial product with its own subscription. This entry is the community tool, not that paid platform.

### Key Features

- Agentless configuration over SSH
- Playbooks and roles for repeatable setup
- A large collection of modules
- Community package under GPL-3.0-or-later

### Best For

Developers who need to configure servers or developer machines from a repository of playbooks.

### Last Verified

2026-12-03

## Terraform

- Official Website: https://www.terraform.io/
- Category: DevOps and Infrastructure
- Type: Command-line tool
- Pricing: Freemium
- License: Business Source License 1.1 (source-available, not an OSI-approved open-source license)
- Platforms: Windows, macOS, Linux
- Documentation: https://developer.hashicorp.com/terraform/docs

### Description

Terraform describes infrastructure in configuration files and applies that description through a provider such as AWS, Azure, or Google Cloud. Releases from 1.6.0 onward use the Business Source License 1.1. The source is public, and the license's additional use grant allows production use except for specified competing offerings. That is not an OSI-approved open-source license. HCP Terraform is a separate hosted product with paid tiers.

### Key Features

- Declarative configuration for cloud resources
- Plan output before a change is applied
- Providers for major clouds and other APIs
- Source-available under BUSL 1.1, with paid HCP Terraform features

### Best For

Developers describing cloud infrastructure in files, who have read the Business Source License limits that apply to their use.

### Last Verified

2026-12-03

## Jenkins

- Official Website: https://www.jenkins.io/
- Category: DevOps and Infrastructure
- Type: Self-hosted application
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux, wherever a supported Java runtime runs
- Documentation: https://www.jenkins.io/doc/

### Description

Jenkins is a self-hosted automation server for building, testing, and deploying software. Jobs are configured in the web UI or in a Jenkinsfile stored with the code. You run the server yourself. The project is MIT-licensed. It is not a usage-priced CI subscription. Plugins have their own licenses, which you should check before relying on one.

### Key Features

- Pipelines defined in a Jenkinsfile
- A large plugin catalog
- Self-hosted, so the controller runs on your machine or cluster
- MIT license for the Jenkins core project

### Best For

Teams that want CI on infrastructure they control and can spend time operating the controller and its plugins.

### Last Verified

2026-12-03

# API Development and Testing

Clients and viewers for calling HTTP APIs and reading API descriptions.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## curl

- Official Website: https://curl.se/
- Category: API Development and Testing
- Type: Command-line tool
- Pricing: Free
- License: curl license
- Platforms: Windows, macOS, Linux, and many other systems
- Documentation: https://curl.se/docs/

### Description

curl transfers data for a URL from the command line. Developers use it to call an HTTP API, set headers, and show exactly what a server returned. It is already installed on a large number of systems. The project uses the curl license, a permissive license of its own, not a company free plan.

### Key Features

- HTTP, HTTPS, and many other protocols from one command
- Control of headers, methods, and request bodies
- Useful in scripts and CI logs
- Available by default on many developer machines

### Best For

Developers who need to reproduce a request in a terminal, a script, or a bug report.

### Last Verified

2026-12-03

## HTTPie

- Official Website: https://httpie.io/
- Category: API Development and Testing
- Type: Command-line tool
- Pricing: Freemium
- License: BSD-3-Clause for the HTTPie CLI; the desktop and web apps are separate products
- Platforms: Windows, macOS, Linux
- Documentation: https://httpie.io/docs/cli

### Description

HTTPie is an HTTP client with commands and responses that are easier to read than a raw curl transcript. This entry is about the command-line client, which is BSD-3-Clause. HTTPie also offers desktop and web clients as separate products with their own terms and paid plans. Those apps are not covered by the CLI license.

### Key Features

- Short syntax for JSON requests and headers
- Colored, formatted responses in the terminal
- Sessions for repeating an authenticated call
- Open-source CLI that can run in scripts

### Best For

Developers who call APIs from the terminal and want the request to stay readable in shell history.

### Last Verified

2026-12-03

## Postman

- Official Website: https://www.postman.com/
- Category: API Development and Testing
- Type: Desktop application
- Pricing: Freemium
- License: Proprietary
- Platforms: Windows, macOS, Linux, Web
- Documentation: https://learning.postman.com/docs/introduction/overview/

### Description

Postman is a proprietary workspace for sending API requests and organizing them into collections. A free plan exists, and paid plans raise collaboration limits. Collections, environments, and shared workspaces are the main way teams keep requests together. The free plan does not make the product open source.

### Key Features

- Collections of requests with environments for variables
- A graphical client for REST and related HTTP APIs
- Team workspaces on paid and free plans, with different limits
- Documentation features tied to the Postman account

### Best For

Teams that want a shared, graphical place to keep API requests and are comfortable with a proprietary service.

### Last Verified

2026-12-03

## Insomnia

- Official Website: https://insomnia.rest/
- Category: API Development and Testing
- Type: Desktop application
- Pricing: Freemium
- License: Apache-2.0 for the desktop client; the paid sync service is proprietary
- Platforms: Windows, macOS, Linux
- Documentation: https://developer.konghq.com/insomnia/

### Description

Insomnia is Kong's desktop client for HTTP, GraphQL, WebSockets, and gRPC. The desktop application is published under the Apache License 2.0. Local scratch-pad use does not require an account. Cloud sync and some collaboration features are paid services, and the server-side sync software is not part of the Apache-2.0 client.

### Key Features

- Request collections for several API styles, including GraphQL and gRPC
- Local use without an account through the scratch pad
- Optional Git or cloud storage for projects
- Open-source desktop client with a separate paid sync service

### Best For

Developers who want an open-source desktop API client and the option to keep some projects only on their machine.

### Last Verified

2026-12-03

## Bruno

- Official Website: https://www.usebruno.com/
- Category: API Development and Testing
- Type: Desktop application
- Pricing: Freemium
- License: MIT for the open-source edition; paid editions use Bruno's commercial terms
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.usebruno.com/

### Description

Bruno is a local-first API client that saves request definitions as OpenCollection YAML files in a local folder. You can version those files with Git without a Bruno cloud account. The open-source edition is MIT. Bruno also sells paid editions with extra features, and those paid portions are not the MIT edition.

### Key Features

- Collections stored as files instead of in a hosted account
- Git-friendly collaboration on request definitions
- Offline use for the open-source edition
- Paid editions add in-app Git actions such as committing and pushing; the free edition can use external Git tools

### Best For

Developers who want API requests reviewed in pull requests the same way they review code.

### Last Verified

2026-12-09

## Hoppscotch

- Official Website: https://hoppscotch.io/
- Category: API Development and Testing
- Type: Web application
- Pricing: Freemium
- License: MIT for the Community Edition; Enterprise requires a separate license
- Platforms: Web, and self-hosted Linux deployments
- Documentation: https://docs.hoppscotch.io/

### Description

Hoppscotch is an API workspace you can use as a hosted app or run on your own infrastructure. The Community Edition is MIT-licensed and may be used for personal and commercial projects. The Enterprise edition adds administration features such as SSO and audit logs under a paid license. The hosted cloud product and the self-hosted community package are not the same offer.

### Key Features

- Browser-based client for building and sending requests
- Self-hosted Community Edition under the MIT license
- Paid Enterprise edition for organization features
- A hosted cloud option when you do not want to run the server

### Best For

Developers who want a web API client, including teams that need the community package on their own network.

### Last Verified

2026-12-03

## Swagger UI

- Official Website: https://swagger.io/open-source/swagger-ui/
- Category: API Development and Testing
- Type: Library
- Pricing: Free
- License: Apache-2.0
- Platforms: Web
- Documentation: https://swagger.io/docs/open-source-tools/swagger-ui/usage/installation/

### Description

Swagger UI renders an OpenAPI document as HTML documentation that a reader can try from the browser. It is a viewer for a specification you already have, not a full API platform or a hosted workspace. The project is one of the open-source Swagger tools and is licensed under Apache-2.0. SmartBear's other Swagger products have their own licenses.

### Key Features

- Interactive docs generated from an OpenAPI file
- "Try it out" requests against the server you configure
- Can be hosted beside the API it describes
- Apache-2.0 licensed viewer, separate from commercial Swagger products

### Best For

API authors who already publish an OpenAPI document and want readable docs without maintaining a second description by hand.

### Last Verified

2026-12-03

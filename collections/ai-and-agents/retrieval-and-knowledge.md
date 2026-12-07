# Retrieval and Knowledge

Tools that store searchable pieces of your documents so an AI can find the right context.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## Chroma

- Official Website: https://www.trychroma.com/
- Category: Retrieval and Knowledge
- Type: Library
- Pricing: Freemium
- License: Apache-2.0 for the open-source database; hosted offerings are separate
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.trychroma.com/docs/overview/introduction

### Description

Chroma stores documents alongside embeddings, the numerical representations that let an app search for related content. You can run the Apache-2.0 database yourself or use Chroma Cloud, which offers starter credits and then charges for usage.

### Key Features

- Simple vector storage for RAG apps
- Open-source Apache-2.0 core
- Python-friendly developer experience
- Useful for prototypes and local apps

### Best For

Developers building their first app that searches documents for context before generating an answer.

### Last Verified

2026-12-07
## Qdrant

- Official Website: https://qdrant.tech/
- Category: Retrieval and Knowledge
- Type: Self-hosted application
- Pricing: Freemium
- License: Apache-2.0 for the open-source server; Qdrant Cloud is separate
- Platforms: Linux, Docker, cloud
- Documentation: https://qdrant.tech/documentation/

### Description

Qdrant is a vector database for similarity search. You can self-host the Apache-2.0 server or use Qdrant Cloud, which offers a free single-node tier and paid plans.

### Key Features

- Vector search for AI applications
- Open-source server under Apache-2.0
- Filtering and payload support
- Cloud option for managed hosting

### Best For

Teams that want to search by similarity and narrow the results by metadata, with the option to run the database themselves.

### Last Verified

2026-12-07
## Pinecone

- Official Website: https://www.pinecone.io/
- Category: Retrieval and Knowledge
- Type: Hosted service
- Pricing: Freemium
- License: Proprietary
- Platforms: Web
- Documentation: https://docs.pinecone.io/

### Description

Pinecone runs and manages the vector database for you. Your app stores vectors and searches them through an API. The proprietary hosted service offers a free Starter plan and paid plans.

### Key Features

- Managed vector database
- Official docs and SDKs
- Designed for AI retrieval workloads
- Free and paid plans depending on usage

### Best For

Teams that want a managed vector database and prefer not to operate the database themselves.

### Last Verified

2026-12-07
## Weaviate

- Official Website: https://weaviate.io/
- Category: Retrieval and Knowledge
- Type: Self-hosted application
- Pricing: Freemium
- License: BSD-3-Clause for core code; a separate enterprise license applies to code in `wl/`
- Platforms: Linux, Docker, cloud
- Documentation: https://docs.weaviate.io/weaviate

### Description

Weaviate stores objects and vectors so an app can combine keyword matches with similarity search. Its core code is BSD-3-Clause, and the `wl/` directory has a separate enterprise license. Weaviate Cloud offers managed hosting.

### Key Features

- Open-source vector database
- Hybrid search features
- Cloud and self-hosted options
- Active documentation for builders

### Best For

Developers who want an open-source vector database with an optional managed cloud.

### Last Verified

2026-12-07
## FAISS

- Official Website: https://github.com/facebookresearch/faiss
- Category: Retrieval and Knowledge
- Type: Library
- Pricing: Free
- License: MIT
- Platforms: Linux, Apple Silicon macOS, and x86-64 Windows for official CPU conda builds
- Documentation: https://github.com/facebookresearch/faiss/wiki

### Description

FAISS is an MIT-licensed library that indexes vectors and finds the most similar ones. Your app handles document storage and uses the library to find the relevant vector IDs.

### Key Features

- Fast similarity search
- MIT-licensed library
- Common building block for RAG systems
- Low-level control for engineers

### Best For

Engineers who need a fast vector search library and are ready to build the surrounding storage themselves.

### Last Verified

2026-12-07

# Agent Builders

Libraries and frameworks that help an AI take several steps, call tools, or work with other agents.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## LangChain

- Official Website: https://www.langchain.com/
- Category: Agent Builders
- Type: Library
- Pricing: Freemium
- License: MIT for the open-source libraries; LangSmith and some hosted products are separate
- Platforms: Windows, macOS, Linux
- Documentation: https://python.langchain.com/

### Description

LangChain is a Python and JavaScript library for building apps that use a language model. Instead of writing every call to the model yourself, you combine ready-made pieces: send your text and instructions to the model, let the model use tools such as a search, and keep track of what happened in earlier steps. The open-source libraries are MIT-licensed. Hosted products such as LangSmith have separate pricing and terms.

### Key Features

- Building blocks for LLM applications
- Tool calling and chain-style workflows
- Python and JavaScript ecosystems
- Open-source libraries with optional paid platform tools

### Best For

Developers who want ready-made building blocks for a model-powered app, instead of writing each model call and each step by hand.

### Last Verified

2026-12-07
## LlamaIndex

- Official Website: https://www.llamaindex.ai/
- Category: Agent Builders
- Type: Library
- Pricing: Freemium
- License: MIT for the open-source libraries; cloud products are separate
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.llamaindex.ai/

### Description

LlamaIndex helps developers connect language models to their own data. The open-source libraries are MIT-licensed. Cloud offerings are separate products with their own pricing.

### Key Features

- Data connectors and indexes for LLM apps
- Strong focus on retrieval workflows
- Python-first documentation
- Open-source core with optional cloud services

### Best For

Developers building apps that must answer questions from private documents or databases.

### Last Verified

2026-12-07
## CrewAI

- Official Website: https://www.crewai.com/
- Category: Agent Builders
- Type: Library
- Pricing: Freemium
- License: MIT for the open-source framework; enterprise cloud is separate
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.crewai.com/

### Description

CrewAI is a framework for defining multiple agents that work together on a task. The open-source framework is MIT-licensed. CrewAI's enterprise cloud is a separate paid product.

### Key Features

- Multi-agent task workflows
- Open-source Python framework
- Docs for building agent crews
- Optional enterprise platform

### Best For

Developers who want to prototype multi-agent workflows without starting from a blank file.

### Last Verified

2026-12-07
## AG2

- Official Website: https://ag2.ai/
- Category: Agent Builders
- Type: Library
- Pricing: Free
- License: Apache-2.0
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.ag2.ai/

### Description

AG2 is an open-source agent framework that continues the AutoGen community line under Apache-2.0. Developers use it to build conversational and tool-using multi-agent systems.

### Key Features

- Multi-agent conversation patterns
- Apache-2.0 license
- Documentation for agent workflows
- Community continuation of AutoGen-style ideas

### Best For

Developers exploring multi-agent systems who want an Apache-2.0 framework.

### Last Verified

2026-12-07
## Microsoft AutoGen

- Official Website: https://microsoft.github.io/autogen/
- Category: Agent Builders
- Type: Library
- Pricing: Free
- License: MIT for the AutoGen code
- Platforms: Windows, macOS, Linux
- Documentation: https://microsoft.github.io/autogen/

### Description

Microsoft AutoGen is a framework for multi-agent applications. The project documentation and code help developers coordinate agents that talk to each other and use tools. Check the repository license files for the exact package you install, because the AutoGen ecosystem has more than one related project.

### Key Features

- Multi-agent orchestration examples
- MIT-licensed AutoGen code
- Docs and samples for developers
- Related community forks exist, so verify the package you choose

### Best For

Developers following Microsoft's AutoGen docs who need a clear starting point for multi-agent apps.

### Last Verified

2026-12-07

## Pydantic AI

- Official Website: https://pydantic.dev/pydantic-ai/
- Category: Agent Builders
- Type: Library
- Pricing: Free
- License: MIT for the Pydantic AI library; optional hosted Pydantic services are separate
- Platforms: Windows, macOS, Linux (Python 3.11+)
- Documentation: https://pydantic.dev/docs/ai/overview/

### Description

Pydantic AI is a Python framework for building applications where a language model can call your functions as tools and return structured results. You define an agent in code, choose a supported model provider, and use Python type hints to describe tool inputs and expected output. The core library is MIT-licensed; optional hosted services such as Logfire are separate products.

### Key Features

- Register Python functions as tools that an agent can call
- Validate structured agent output with Pydantic models
- Switch between supported model providers without rewriting the agent
- MIT-licensed Python library

### Best For

Python developers who want an AI feature to call their own application code and return data in a predictable structure.

### Last Verified

2026-12-07

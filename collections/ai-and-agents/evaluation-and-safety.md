# Evaluation and Safety

Tools that help you test prompts, compare outputs, and add basic safety checks.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## Promptfoo

- Official Website: https://www.promptfoo.dev/
- Category: Evaluation and Safety
- Type: Command-line tool
- Pricing: Freemium
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://www.promptfoo.dev/docs/intro/

### Description

Promptfoo helps teams test prompts and model outputs with repeatable evaluations. The open-source project is MIT-licensed. Paid cloud features may exist separately.

### Key Features

- Prompt and output evaluation
- Red-team style checks
- Works in local and CI workflows
- MIT-licensed core

### Best For

Teams that want simple, repeatable tests for prompts before shipping changes.

### Last Verified

2026-12-07
## DeepEval

- Official Website: https://docs.confident-ai.com/
- Category: Evaluation and Safety
- Type: Library
- Pricing: Freemium
- License: Apache-2.0 for the open-source library; Confident AI cloud is separate
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.confident-ai.com/

### Description

DeepEval is a Python framework for evaluating LLM application outputs. The open-source library is Apache-2.0. Confident AI's hosted product is separate.

### Key Features

- LLM evaluation metrics in Python
- Open-source library
- Useful in unit-test style workflows
- Optional hosted platform

### Best For

Python teams that want evaluation checks beside their application tests.

### Last Verified

2026-12-07
## Guardrails AI

- Official Website: https://www.guardrailsai.com/
- Category: Evaluation and Safety
- Type: Library
- Pricing: Freemium
- License: Apache-2.0 for the open-source framework; commercial offerings are separate
- Platforms: Windows, macOS, Linux
- Documentation: https://www.guardrailsai.com/docs

### Description

Guardrails AI helps developers validate and structure model outputs before they reach users. The open-source framework is Apache-2.0. Commercial products may add hosted controls.

### Key Features

- Output validation for LLM apps
- Structured response helpers
- Open-source framework
- Useful as a safety layer in application code

### Best For

Developers who need checks on model output format and basic policy rules.

### Last Verified

2026-12-07
## NeMo Guardrails

- Official Website: https://github.com/NVIDIA-NeMo/Guardrails
- Category: Evaluation and Safety
- Type: Library
- Pricing: Free
- License: Apache-2.0
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.nvidia.com/nemo/guardrails/

### Description

NeMo Guardrails is an open-source toolkit for adding programmable rails around LLM applications. It is Apache-2.0. It is a developer toolkit, not a consumer chat app.

### Key Features

- Programmable conversation rails
- Open-source Apache-2.0 toolkit
- Useful for policy and flow control
- NVIDIA documentation and examples

### Best For

Teams that need explicit control flows and safety rails around model conversations.

### Last Verified

2026-12-07
## OpenAI Evals

- Official Website: https://github.com/openai/evals
- Category: Evaluation and Safety
- Type: Library
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://github.com/openai/evals

### Description

OpenAI Evals is a framework for evaluating model behavior with predefined or custom evals. The repository is MIT-licensed. Running evals may still call paid APIs depending on the models you use.

### Key Features

- Evaluation framework and examples
- MIT-licensed repository
- Useful starting point for custom evals
- Can work with API-based model calls

### Best For

Developers who want a known evaluation starter kit and can manage their own API usage costs.

### Last Verified

2026-12-07

## Ragas

- Official Website: https://github.com/vibrantlabsai/ragas
- Category: Evaluation and Safety
- Type: Library
- Pricing: Free library; model providers may charge for calls
- License: Apache-2.0
- Platforms: Python (local machines and servers)
- Documentation: https://docs.ragas.io/en/stable/

### Description

Ragas helps Python teams evaluate apps that use language models. For a question-answering app that retrieves documents, it can score whether an answer is supported by the retrieved text and whether the most relevant passages appear early.

### Key Features

- Metrics for how well answers follow source text and how relevant the retrieved passages are
- Test-question generation from a collection of documents
- Examples for hosted model APIs and local models through Ollama

### Best For

Teams building a search-and-answer app that want to run the same questions after changing a prompt or search setting and see what improved or got worse.

### Last Verified

2026-12-10

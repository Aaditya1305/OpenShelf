# Local Models and Runtimes

Tools that run AI models on your own machine or your own server.

Entries follow the [resource template](../../templates/resource-template.md). Names are trademarks of their owners.

## Ollama

- Official Website: https://ollama.com/
- Category: Local Models and Runtimes
- Type: Desktop application
- Pricing: Freemium (local models run on your hardware at no charge; cloud models are billed per token, with paid plans available)
- License: MIT for the Ollama software; each model keeps its own license
- Platforms: Windows, macOS, Linux
- Documentation: https://docs.ollama.com/

### Description

Ollama installs and runs models on your own computer with simple commands, and it also offers cloud-hosted models. Running models on your own hardware does not use cloud credits; cloud model requests are billed by token, with paid plans that include monthly usage credits. Ollama's software is MIT-licensed, but each model keeps its own license.

### Key Features

- Simple local model install and run commands
- Works on common desktop operating systems
- Local API for your own apps
- Model licenses are separate from the Ollama license

### Best For

People who want to try local models without building a serving stack from scratch.

### Last Verified

2026-12-07
## LM Studio

- Official Website: https://lmstudio.ai/
- Category: Local Models and Runtimes
- Type: Desktop application
- Pricing: Free
- License: Proprietary
- Platforms: Windows, macOS, Linux
- Documentation: https://lmstudio.ai/docs

### Description

LM Studio is a desktop app for downloading and chatting with local models through a graphical interface. The app is free to use under proprietary terms. Free to download is not the same as open source.

### Key Features

- Graphical app for local chat
- Browse and download compatible models
- Local server option for other apps
- No account required for basic local use

### Best For

Beginners who want a visual app for local models instead of only using the terminal.

### Last Verified

2026-12-07
## llama.cpp

- Official Website: https://github.com/ggml-org/llama.cpp
- Category: Local Models and Runtimes
- Type: Command-line tool
- Pricing: Free
- License: MIT
- Platforms: Windows, macOS, Linux
- Documentation: https://github.com/ggml-org/llama.cpp

### Description

llama.cpp is a popular engine for running large language models efficiently on CPUs and some GPUs. It is MIT-licensed. It is a runtime, not a chat product by itself, and each model file still has its own license.

### Key Features

- Efficient local inference
- Broad community use and examples
- Works well on machines without a large GPU
- MIT-licensed engine

### Best For

Developers who want a lightweight local runtime and are comfortable with command-line tools.

### Last Verified

2026-12-07
## vLLM

- Official Website: https://github.com/vllm-project/vllm
- Category: Local Models and Runtimes
- Type: Command-line tool
- Pricing: Free
- License: Apache-2.0
- Platforms: Linux
- Documentation: https://docs.vllm.ai/

### Description

vLLM is an open-source engine for serving language models at higher throughput. Teams use it when they need to host models themselves. The project is Apache-2.0. Model weights still follow their own licenses.

### Key Features

- High-throughput model serving
- Open-source Apache-2.0 engine
- Useful for self-hosted API-style serving
- Active documentation for operators

### Best For

Teams that need to serve models on their own infrastructure rather than only calling a public API.

### Last Verified

2026-12-07
## Hugging Face Transformers

- Official Website: https://huggingface.co/docs/transformers
- Category: Local Models and Runtimes
- Type: Library
- Pricing: Free
- License: Apache-2.0
- Platforms: Windows, macOS, Linux
- Documentation: https://huggingface.co/docs/transformers

### Description

Transformers is a Python library for using pretrained AI models inside your own code. Its `pipeline()` helper can prepare input, run a model, and format the result for tasks such as text classification, image recognition, and text generation. You can also train or fine-tune supported models. The library is Apache-2.0, but downloaded model files may have their own licenses.

### Key Features

- Ready-made pipelines for common text, image, and audio tasks
- Load pretrained models and tokenizers from the Hugging Face Hub
- Tools for training and fine-tuning models
- Apache-2.0 library license; model licenses are separate

### Best For

Python developers who want to use or fine-tune a pretrained model inside their own program instead of using a hosted chat website.

### Last Verified

2026-12-07

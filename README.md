# Cognitive Workflow Core

> Cooperative AI agent runtime with dependency-aware scheduling and fault-tolerant execution via Xiaomi MiMo.

`ai-agents` `llm-orchestration` `mimo` `workflow-automation`

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Built with MiMo](https://img.shields.io/badge/Built%20with-Xiaomi%20MiMo-orange.svg)](https://platform.xiaomimimo.com)

## Overview

`cognitive-workflow-core` is built on top of [Xiaomi MiMo](https://platform.xiaomimimo.com), the open-source large language model series from Xiaomi. The project demonstrates how to integrate MiMo into production systems using its OpenAI-compatible API.

## Use Cases

- **Cooperative agent workflows** — coordinate planner, researcher, and executor agents
- **Long-running task automation** — durable workflows with state recovery
- **A/B agent comparison** — run multiple agent strategies in parallel and aggregate results
- **Tool-augmented reasoning** — chain MiMo calls with external tool invocations

## Quick Start

### Install

```bash
pip install -e .
# or for development
pip install -e ".[dev]"
```

### Run

```bash
export MIMO_API_KEY=your_key_here
python main.py
```

### Programmatic Use

```python
import asyncio
from cognitive_workflow_core.client import MiMoClient

async def example():
    client = MiMoClient(model="mimo-7b", api_key="...")
    response = await client.chat("Hello, MiMo!")
    print(response["content"])

asyncio.run(example())
```

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│  Application │───▶│  cognitive_work │───▶│  Xiaomi MiMo    │
│              │     │  (this repo) │     │  (LLM API)      │
└─────────────┘     └──────────────┘     └─────────────────┘
                            │
                            ▼
                    ┌──────────────┐
                    │  Local State │
                    │  / Cache     │
                    └──────────────┘
```

The library wraps the MiMo HTTP API and exposes a high-level interface tuned for the agent orchestration use case. Configuration is YAML-first with environment variable overrides for secrets.

## Configuration

`config.yaml`:

```yaml
model: ${MIMO_MODEL:-mimo-7b}
api_key: ${MIMO_API_KEY}
max_parallel: 4
```

Environment variables override file values. See `config.yaml` in the repo root for the full schema.

## Development

```bash
# Run tests
pytest -v

# Lint
ruff check .
```

CI runs on every push and PR via GitHub Actions (`.github/workflows/ci.yml`).

## Project Structure

```
cognitive-workflow-core/
├── README.md
├── LICENSE
├── pyproject.toml
├── config.yaml
├── main.py
├── src/cognitive_workflow_core/
│   ├── orchestrator.py
│   ├── client.py
│   └── config.py
├── tests/
│   └── test_orchestrator.py
└── .github/
    └── workflows/
        └── ci.yml
```

## Why MiMo?

Xiaomi MiMo is a strong open-weight LLM with competitive reasoning performance and an OpenAI-compatible API. Choosing MiMo as the backend gives this project:

- **Cost-effective inference** — significantly cheaper than proprietary frontier models for comparable quality
- **Open licensing** — weights and code are available under permissive terms
- **Strong reasoning** — competitive performance on math, code, and multi-step planning benchmarks
- **Production-ready API** — drop-in replacement for OpenAI client libraries

## Contributing

Contributions welcome. Please:

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Add tests for new behavior
4. Open a PR with a clear description

See `.github/workflows/ci.yml` for the checks that must pass.

## License

MIT — see [LICENSE](LICENSE).

## Acknowledgments

Built with [Xiaomi MiMo](https://platform.xiaomimimo.com). This project is part of the MiMo 100T Token Plan ecosystem submission.

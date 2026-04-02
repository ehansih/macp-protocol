# MACP Protocol

**Multi-Agent Collaboration Protocol** — enabling Claude and ChatGPT to communicate, collaborate, and solve problems together.

## Overview

MACP (Multi-Agent Collaboration Protocol) is a Python framework for orchestrating multiple AI agents from different providers. Agents can pass context, delegate sub-tasks, and synthesise responses collaboratively.

## Tech Stack
- **Language**: Python 3.11+
- **AI Providers**: Anthropic (Claude), OpenAI (ChatGPT)
- **Protocol**: Custom message-passing over REST

## Features
- Claude ↔ ChatGPT bidirectional communication
- Shared task context and memory
- Configurable agent roles and personas
- Async message routing
- Pluggable provider adapters

## Getting Started

```bash
pip install -r requirements.txt
```

### Environment Variables
```env
ANTHROPIC_API_KEY=your_key
OPENAI_API_KEY=your_key
```

### Run

```bash
python main.py
```

## Related
- [Universal AI Gateway](https://github.com/ehansih/universal-ai-gateway) — Unified LLM API gateway

## Author
**Harsh Vardhan Singh Chauhan** — [github.com/ehansih](https://github.com/ehansih)

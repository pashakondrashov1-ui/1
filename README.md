# 1

This repository is secured with [AgentShield](https://github.com/affaan-m/agentshield) — a security auditor for AI agent configurations that scans Claude Code setups for hardcoded secrets, permission misconfigs, hook injection, MCP server risks, and agent prompt injection vectors.

## Usage

Scan locally (no install required):

```bash
npx ecc-agentshield scan
```

Or with the project's dev dependency:

```bash
npm install
npm run scan
```

Auto-fix safe issues (e.g. hardcoded secrets replaced with env var references):

```bash
npm run scan:fix
```

## CI

A GitHub Actions workflow (`.github/workflows/agentshield.yml`) runs AgentShield on every push to `main` and on every pull request, failing the build on findings at or above `medium` severity.

## AI video script generation (`pixelle_video`)

A small Python module for generating short-video scripts from a topic, inspired by
[ATH-MaaS/Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video)'s "topic → script"
step. Given a topic, it asks an LLM for a set of narration lines plus a short title.

Supports any OpenAI-compatible provider out of the box: OpenAI, Qwen (DashScope),
DeepSeek, Moonshot (Kimi), and local Ollama.

### Setup

```bash
pip install -r requirements-dev.txt
export PIXELLE_LLM_API_KEY=sk-...   # not needed for Ollama
```

### Usage

```bash
python -m pixelle_video.cli "5 surprising facts about octopuses" --provider openai --scenes 5
```

Prints a JSON object with `title`, `topic`, and the generated `narrations`.

### Tests

```bash
python -m pytest tests/
```

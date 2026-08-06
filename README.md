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

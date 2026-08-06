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

## Photos to video

`scripts/photos_to_video.py` builds an MP4 slideshow from a folder of photos, with configurable per-photo duration, resolution, crossfade transitions, and optional background music.

```bash
pip install -r scripts/requirements.txt
python scripts/photos_to_video.py -i ./photos -o out.mp4 --duration 3 --fps 30 --transition 1 --audio music.mp3
```

## Photos to Instagram Reel

`scripts/photos_to_reel.py` builds a vertical (1080x1920, 9:16) Reel of a fixed total length from a folder of photos, with a subtle Ken Burns zoom, crossfade transitions, and optional background music.

```bash
pip install -r scripts/requirements.txt
python scripts/photos_to_reel.py -i ./photos -o reel.mp4 --duration 20 --audio music.mp3
```

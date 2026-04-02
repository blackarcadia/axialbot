# Axialbot Discord Skeleton

Minimal Discord bot starter built with `discord.py`.

## Setup
1. Create/activate the virtualenv (already present as `.venv`): `source .venv/bin/activate`
2. Install deps: `pip install -r requirements.txt`
3. Copy env template and set your token: `cp .env.example .env` then edit `DISCORD_BOT_TOKEN`.

## Running
- Easiest: `./scripts/run.sh`
- Manual: `export PYTHONPATH=src && python -m bot`

## Features
- Prefix commands with configurable `DISCORD_BOT_PREFIX` (default `!`)
- `!ping` command returns latency
- Structured logging to stdout

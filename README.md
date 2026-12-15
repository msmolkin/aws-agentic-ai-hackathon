<img src="assets/icon.svg" width="64" height="64" alt="">

# AegisGraph

AegisGraph is a memory-backed reviewer that remembers past incidents and support tickets so risky AI-written changes are caught before they ship. Built for **Track 4: AI Code Review and Governance**.

This repository includes sample incident/ticket data in `data/` and a small demo script that loads that context into a local Cognee memory and recalls it in a new process.

## Setup (uv)

Requirements: Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
cp .env.example .env
```

The default configuration uses a local [Ollama](https://ollama.com/) model, so no API key is required. Make sure Ollama is running and the configured models are available locally (see `.env.example`).

> Note: `.env.example` uses absolute paths for Cognee storage. Update `DATA_ROOT_DIRECTORY`, `SYSTEM_ROOT_DIRECTORY`, and `CACHE_ROOT_DIRECTORY` to absolute paths on your machine so memory persists across venv rebuilds and restarts.

## Restart success check

Load the sample data into memory:

```bash
uv run python memory_app.py load
```

Then, in a **new process**, confirm the memory survives restart:

```bash
uv run python memory_app.py ask "What caused the incident and which ticket is related?"
```

A successful run should recall details from the stored incident and mention the related support ticket.

## Sample data

The `data/` directory holds **sample data only** (a fake incident note and support ticket) used to demonstrate the memory workflow. Do not treat it as real production data.

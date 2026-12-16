<img src="assets/icon.svg" width="64" height="64" alt="">

# AegisGraph

AegisGraph is a memory-backed AI code reviewer for **Track 4: AI Code Review and Governance**. It reviews PR diffs against remembered incidents, support tickets, and review rules, so risky changes are blocked with evidence — not guesswork.

**Who it's for:** teams shipping AI-written code who need governance grounded in real operational history.

## Judge & Reviewer Quick Summary

- **Live Companion Site & Interactive Graphs:** https://aegisgraph.smolkapps.com/ (mirror: https://aegisgraph.apps.smolkin.org/) — playable 59s & 3:20 demo videos, before/after PR inspector, clickable Cognee knowledge graphs, and full checkpoint table.
- **Public GitHub Checkpoints (`refs/entire/checkpoints/*`):** clone the repo and run `entire checkpoint explain 01M9XY9XNHXBRQNS2VX0BENTPQ` (all 9 checkpoints are pushed publicly on GitHub).

| Area | What Is Verified | Where to Inspect |
|---|---|---|
| **Entire (15%)** | 9 coding-agent checkpoints linked via `Entire-Checkpoint:` trailers (`01M9XXA539B5EMEC0BPAE7VKNE` .. `01M9Y1TT59XHAYNFA5X9YXXT9S`); Decision Checkpoint [`01M9XY9XNHXBRQNS2VX0BENTPQ`](https://github.com/msmolkin/aws-agentic-ai-hackathon/commit/365c17e) splits flat memory for provenance; Checkpoints 6–7 record honest transcript-audit fixes | `entire checkpoint explain 01M9XY9XNHXBRQNS2VX0BENTPQ` · [`docs/decision_pivot.md`](docs/decision_pivot.md) |
| **Cognee (25%)** | 4 isolated datasets (`incidents`, `tickets`, `review_rules`, `checkpoints`), 6-class / 6-relation OWL ontology (`ontology/aegis.owl`), live runtime `recall(..., include_references=True, session_id=...)` persisting across restarts, plus verified live `teach` -> `cognee.improve()` | [`aegis.py`](aegis.py) · [`ontology/aegis.owl`](ontology/aegis.owl) · [`docs/memory_graph.html`](docs/memory_graph.html) |
| **Novita AI (Sponsor)** | Verified live end-to-end on `qwen/qwen3.8-flash` + `baai/bge-m3` (`1024` dims): `pr_1042` returns `BLOCK` (`review-pr_1042_payment_retry-f5f509e4`), `pr_1043` returns `OK` (`review-pr_1043_readme_typo-fb13d2ec`), self-explain cites `01M9XY9XNHXBRQNS2VX0BENTPQ`, and live `teach` (`Improved review_rules (status: completed).`) recalls in a fresh process | [`docs/novita_demo_run.md`](https://github.com/msmolkin/aws-agentic-ai-hackathon/blob/post-deadline-novita/docs/novita_demo_run.md) (`post-deadline-novita`) |
| **Snyk / Security (5%)** | `app-security-score` against this public repo returns **10/10** with Snyk Code (SAST) running and **0 findings** after Checkpoints 8–9; `30/30` unit tests pass. Disclosed openly: Alpine cannot build `lancedb` wheels, and `snyk test` in glibc Python 3.12 reports 17 advisories inside `cognee` transitive deps. First-party code makes 0 shell calls and binds 0 ports | [`tests/test_aegis.py`](tests/test_aegis.py) · [`#security-scan-status`](#security-scan-status) |

> **Freeze & transparency note:** Submitted application code on `main` is frozen at pre-deadline commit [`3d29ccb`](https://github.com/msmolkin/aws-agentic-ai-hackathon/commit/3d29ccb) (tag `demo-videos`). Live Novita AI runs ([`docs/novita_demo_run.md`](https://github.com/msmolkin/aws-agentic-ai-hackathon/blob/post-deadline-novita/docs/novita_demo_run.md) on branch `post-deadline-novita`), live `teach`/`cognee.improve()` recall checks, and the companion website were recorded post-deadline without modifying application code.

## Why memory matters
A stateless reviewer sees only the diff. It would likely approve the sample PR (`data/pr_1042_payment_retry.diff`) because raising retries from 3 to 5 under a PR titled "improves resilience against gateway errors" looks harmless on its own (even though it drops the backoff completely). AegisGraph recalls **INC-2041** (duplicate-charge retry storm), **SUP-877** (customer charged twice after checkout timeout), and the review rules they produced — then returns `VERDICT: BLOCK` with cited sources. The memory is the difference between a plausible approval and a safe decision.

## Architecture
- **Cognee datasets (isolated, for provenance):** `incidents`, `tickets`, `review_rules`, `checkpoints` (mapped from `data/` by filename; checkpoint notes load into `checkpoints`).
- **Ontology grounding:** `ontology/aegis.owl` (`Service`, `Incident`, `SupportTicket`, `Customer`, `ReviewRule`, `CodeChange`) loaded in annotate mode.
- **Provenance:** recall uses `include_references=True`; sources render as `dataset :: file name`.
- **Learning:** `teach "<correction>"` stores reviewer feedback in `review_rules`, then runs `improve()` so future reviews reflect it.
- **Sessions:** `review` uses a fresh session id per run (`review-<diff-stem>-<short-uuid>`) and prints it so runs stay isolated and never replay cached answers from earlier runs.
- **Verdict combination:** the `review_rules` dataset decides when it gives an explicit `VERDICT:` line (policy). Incidents/tickets are supporting evidence. If `review_rules` has no explicit verdict, BLOCK needs at least two datasets, OK needs at least two, otherwise REVIEW.
- **Restart persistence:** Cognee data/system/cache live in repo-local `.cognee_*` dirs (absolute paths in `.env`) so memory survives process restarts.

## Quick start (uv, local & keyless)
Requirements: Python 3.12+ and [uv](https://docs.astral.sh/uv/). Default LLM/embeddings: local [Ollama](https://ollama.com/) (see `.env.example`).

```bash
uv sync
cp .env.example .env   # set absolute DATA_ROOT_DIRECTORY / SYSTEM_ROOT_DIRECTORY / CACHE_ROOT_DIRECTORY
# optional for small local models: AUTO_FEEDBACK=false (already in .env.example)
uv run python aegis.py load
```

## Novita provider profile (sponsor LLM platform)
To run AegisGraph on [Novita AI](https://novita.ai/) instead of local Ollama, use the Novita env profile (separate storage roots keep Novita memory isolated from local-model memory):

```bash
cp .env.novita.example .env.novita   # fill in LLM_API_KEY and EMBEDDING_API_KEY
# set absolute DATA_ROOT_DIRECTORY / SYSTEM_ROOT_DIRECTORY / CACHE_ROOT_DIRECTORY in .env.novita

COGNEE_ENV_FILE=.env.novita uv run python aegis.py load
COGNEE_ENV_FILE=.env.novita uv run python aegis.py review data/pr_1042_payment_retry.diff
COGNEE_ENV_FILE=.env.novita uv run python aegis.py ask --datasets checkpoints "Why did AegisGraph switch from one flat dataset to separate datasets, and which Entire checkpoint shows that decision?"
```

`demo.sh` also honors an optional `ENV_FILE` variable (exported as `COGNEE_ENV_FILE`): `ENV_FILE=.env.novita ./demo.sh`.

Verified on Novita on 2026-12-15 (after the submission deadline): the risky PR is BLOCKed, the typo PR is OK, and the app cites its decision checkpoint. See `docs/novita_demo_run.md`. Put the key in `.env.novita` itself; a blank `LLM_API_KEY=""` line there overrides a key exported in the shell.

## Demo commands
```bash
# 1) Memory-backed review (BLOCKs the risky retry PR, cites sources)
uv run python aegis.py review data/pr_1042_payment_retry.diff

# 2) Ask checkpoint memory (grouped by dataset, sources shown)
uv run python aegis.py ask --datasets checkpoints \
  "Why did AegisGraph switch from one flat dataset to separate datasets, and which Entire checkpoint shows that decision?"

# 3) Teach the reviewer a new rule, then improve memory
uv run python aegis.py teach "Never remove an idempotency check from payment handlers."

# 4) Visualize memory graph
uv run python aegis.py graph --out docs/memory_graph.html

# One-shot stage demo (runs review + ask as separate processes)
./demo.sh
```

## Entire usage (checkpointed agent sessions)
AegisGraph's own development history is captured as 9 Entire checkpoints (and the decision checkpoint excerpt is loaded into memory):
- `01M9XXA539B5EMEC0BPAE7VKNE` (`b472c48`) — bootstrap (`uv` setup + Cognee memory scaffold)
- `01M9XXPMBHWEPNH58RGBDK9AQW` (`6a03e4b`) — flat baseline (single-dataset recall, no provenance)
- `01M9XY9XNHXBRQNS2VX0BENTPQ` (`365c17e`) — **decision checkpoint:** refactor from flat dataset to isolated datasets + ontology (provenance)
- `01M9XZ7RAP44SNPE54370B36TN` (`575ce78`) — self-explaining memory (`checkpoints` dataset, graph export, tests)
- `01M9XZVF1GY0QR4MFJM58Y25W8` (`9d5f19a`) — demo UX polish (readable sources, `--datasets`, `demo.sh`, docs)
- `01M9Y09TDF67FCSFB1E41AAHVE` (`16cf1ab`) — explicit model `VERDICT:` parsing (no keyword fallback) + Novita profile
- `01M9Y0MXY4ADQT6855GFGB3706` (`75ca2a7`) — fresh session per review + `review_rules` policy authority
- `01M9Y1H4KJ522MEHXYTF2JTPNP` (`ed348a6`) — Snyk Code path-traversal fixes in `review` and `graph`
- `01M9Y1TT59XHAYNFA5X9YXXT9S` (`448c748`) — final Snyk Code path-traversal fix (plain file names inside `data/` and `docs/`)

See `docs/flat_baseline_run.md`, `docs/decision_pivot.md`, `docs/self_explain_run.md`, and `docs/hosted_demo_run.md` for captured evidence.

## Bonus criteria
- [x] **App explains its own development:** checkpoint notes in `data/checkpoint_*.md` + `docs/self_explain_run.md` + `ask --datasets checkpoints`.
- [x] **Memory that learns:** `teach` stores corrections in `review_rules` and runs `improve()`; verified live on Novita AI (`Improved review_rules (status: completed).`, recalled across a fresh process) and persists across restarts (`.cognee_*`).
- [x] **Ontology grounding:** `ontology/aegis.owl` (Aegis concepts/relations) applied during load.
- [x] **Visible memory:** `docs/memory_graph.html` (index linking the four per-dataset HTML graphs in `docs/memory_graph_*.html`; regenerate with `aegis.py graph`) and interactive viewer at https://aegisgraph.smolkapps.com/#graphs.
- [x] **Sample data only:** `data/` contains fake incident/ticket/rules/checkpoint notes for the demo.

## Notes
- Sample data only — do not treat as real production data. No secrets committed.
- `review`/`ask` exit non-zero with a clear stderr error when recall fails (no silent false "OK").

## Verified results

- **Novita AI hosted run (post-deadline, [`docs/novita_demo_run.md`](https://github.com/msmolkin/aws-agentic-ai-hackathon/blob/post-deadline-novita/docs/novita_demo_run.md) on branch `post-deadline-novita`):** `qwen/qwen3.8-flash` + `baai/bge-m3` (`1024` dims) blocks `pr_1042_payment_retry.diff` with cited sources across `incidents`, `tickets`, and `review_rules`, passes `pr_1043_readme_typo.diff` as `OK`, names `01M9XY9XNHXBRQNS2VX0BENTPQ` on `ask --datasets checkpoints`, and persists `teach` + `cognee.improve()` rules across cold process restarts.
- **Pre-deadline hosted run (`docs/hosted_demo_run.md`):** recorded with an OpenAI-compatible hosted profile (`qwen3.7-flash` + `jina-embeddings-v3`, `1024` dims) showing the same `BLOCK` / `OK` / `01M9XY9XNHXBRQNS2VX0BENTPQ` behavior.
- **Local 8B caveat (`docs/verdict_check.md`):** small local 8B models can ignore the explicit `VERDICT:` instruction; use a hosted OpenAI-compatible profile such as `.env.novita.example` for demos.

## Security scan status

- `app-security-score` against this public repo: **10/10**, with Snyk Code (SAST) run on our code and 0 findings. It first reported two low Path Traversal findings in `aegis.py`; checkpoints `01M9Y1H4KJ522MEHXYTF2JTPNP` and `01M9Y1TT59XHAYNFA5X9YXXT9S` fixed them (user paths are reduced to plain file names inside `data/` and `docs/`).
- The tool's own dependency scan can't run here: its Alpine container has no `lancedb` wheel, so `cognee` can't be installed there.
- We ran `snyk test` on `requirements.txt` ourselves in a glibc Python container: 17 advisories, all in transitive dependencies of `cognee` (for example `orjson`, `httpx`, `litellm`), most with no fixed release yet.

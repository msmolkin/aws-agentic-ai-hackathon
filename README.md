<img src="assets/icon.svg" width="64" height="64" alt="">

# AegisGraph

AegisGraph is a memory-backed AI code reviewer for **Track 4: AI Code Review and Governance**. It reviews PR diffs against remembered incidents, support tickets, and review rules, so risky changes are blocked with evidence — not guesswork.

**Who it's for:** teams shipping AI-written code who need governance grounded in real operational history.

## Judge & Reviewer Quick Summary

- **Live Companion Site & Interactive Graphs:** https://aegisgraph.smolkapps.com/ (mirror: https://aegisgraph.apps.smolkin.org/) — playable 59s & 3:20 demo videos, before/after PR inspector, clickable Cognee knowledge graphs, and full checkpoint table.
- **Public GitHub Checkpoints (`refs/entire/checkpoints/*`):** clone the repo and run `entire checkpoint explain 01M9XY9XNHXBRQNS2VX0BENTPQ` (all checkpoints are pushed publicly on GitHub: 9 from the submission and 3 added after the deadline).

| Area | What Is Verified | Where to Inspect |
|---|---|---|
| **Entire (15%)** | 9 coding-agent checkpoints linked via `Entire-Checkpoint:` trailers (`01M9XXA539B5EMEC0BPAE7VKNE` .. `01M9Y1TT59XHAYNFA5X9YXXT9S`); Decision Checkpoint [`01M9XY9XNHXBRQNS2VX0BENTPQ`](https://github.com/msmolkin/aws-agentic-ai-hackathon/commit/365c17e) splits flat memory for provenance; Checkpoints 6–7 record honest transcript-audit fixes. After the deadline, `01M9Y9DQSNGXTFVYY7CT7W66VC`, `01M9YHF5RTVQQJ0Z1TKF4743J7` and `01M9YHNXVAYN0R9S10R8PBZA91` record the opt-in Novita sandbox | `entire checkpoint explain 01M9XY9XNHXBRQNS2VX0BENTPQ` · [`docs/decision_pivot.md`](docs/decision_pivot.md) |
| **Cognee (25%)** | 4 isolated datasets (`incidents`, `tickets`, `review_rules`, `checkpoints`), 6-class / 6-relation OWL ontology (`ontology/aegis.owl`), live runtime `recall(..., include_references=True, session_id=...)` persisting across restarts, plus verified live `teach` -> `cognee.improve()` | [`aegis.py`](aegis.py) · [`ontology/aegis.owl`](ontology/aegis.owl) · [`docs/memory_graph.html`](docs/memory_graph.html) |
| **Novita AI (Sponsor)** | Verified live end-to-end on `qwen/qwen3.8-flash` + `baai/bge-m3` (`1024` dims): `pr_1042` returns `BLOCK` (`review-pr_1042_payment_retry-8a81afb4`), `pr_1043` returns `OK` (`review-pr_1043_readme_typo-58a79cbf`), self-explain cites `01M9XY9XNHXBRQNS2VX0BENTPQ`, and live `teach` (`Improved review_rules (status: completed).`) recalls in a fresh process. After the deadline, `review --sandbox` ran `pr_1042`'s test in a Novita sandbox, where pytest exited with code 1 | [`docs/novita_demo_run.md`](docs/novita_demo_run.md) · [`docs/novita_sandbox_run.md`](docs/novita_sandbox_run.md) |
| **Snyk / Security (5%)** | `app-security-score` against this public repo returns **10/10** with Snyk Code (SAST) running and **0 findings** after Checkpoints 8–9; `30/30` unit tests passed at submission (50 unit tests + 1 fixture test after Checkpoints 10–12 with Snyk Code still 0 findings; 64 unit tests in `tests/test_aegis.py` plus 1 fixture retry test, 65 collected by pytest, after post-audit sandbox hardening — re-verified with `snyk code test` at **0 findings** and a live Novita sandbox run). Disclosed openly: Alpine cannot build `lancedb` wheels, and `snyk test` in glibc Python 3.12 reports 17 advisories inside `cognee` transitive deps. `aegis.py` makes 0 local shell/subprocess calls and binds 0 ports (with `--sandbox`, it sends three fixed commands to run inside the remote Novita sandbox; offline tests run `git` and `pytest` locally on sample/synthetic diffs) | [`tests/test_aegis.py`](tests/test_aegis.py) · [`#security-scan-status`](#security-scan-status) |

> **Freeze & transparency note:** The application code we submitted (`aegis.py`, `tests/`, `data/`, `ontology/`) is commit [`3d29ccb`](https://github.com/msmolkin/aws-agentic-ai-hackathon/commit/3d29ccb) (tag `demo-videos`). These came after the deadline: the live Novita AI runs ([`docs/novita_demo_run.md`](docs/novita_demo_run.md)), live `teach`/`cognee.improve()` recall checks, the companion website, and the opt-in `review --sandbox` flag ([`docs/novita_sandbox_run.md`](docs/novita_sandbox_run.md), later hardened after the Dec 16 audit). The sandbox flag and its post-audit hardening are the only post-deadline changes to application code. They add `fixtures/`, the sandbox code in `aegis.py` and its tests, and fix the hunk-header line counts in both sample diffs under `data/`; a review without `--sandbox` prints the exact same output as before.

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

### Optional: run the PR's tests in a Novita sandbox (added after the deadline)

`review --sandbox` checks the risky PR by running code as well as recalling memory. It uploads a small copy of the pre-PR payment client (`fixtures/checkout-api/`), its retry test and the diff to a Novita sandbox, applies the diff there and runs pytest, so the PR's code never runs on the reviewer's machine. Add `NOVITA_API_KEY` to `.env.novita` (the same key as `LLM_API_KEY`), then:

```bash
COGNEE_ENV_FILE=.env.novita uv run python aegis.py review data/pr_1042_payment_retry.diff --sandbox
```

The result is printed under a `## sandbox` heading after the memory evidence. It's evidence only and never changes the verdict: pytest exit 1 shows the PR fails the retry test, setup failures or exit codes other than 0/1 print "No evidence", and exit 0 prints `"Sandbox pytest exited 0 (did not reproduce failure; not proof of safety against adversarial PRs)."` Without a key, or when a strict structural unified-diff check finds anything other than a single `a/checkout-api/payment_client.py` -> `b/checkout-api/payment_client.py` patch (rejecting copy/rename/mode/binary headers, extra sections, non-`a/`/`b/` prefixes, and unsafe line separators), it prints one skip line and makes no sandbox call. Inside the sandbox, only `payment_client.py` and `pr.diff` are uploaded before `git apply`; `git apply --numstat --summary -z`, a post-apply SHA-256 change check, and a strict file/symlink inventory verify only `checkout-api/payment_client.py` changed before uploading `test_payment_client.py` and running `python3 -I -m pytest -q -p no:cacheprovider --noconftest checkout-api/test_payment_client.py` (with output bounded to the last 30 lines × 300 chars inside the sandbox, escaped for non-printable/bidi characters, and prefixed with `  | ` so untrusted lines cannot start at column 0). `test_payment_client.py` executes `payment_client.charge_gateway` in an isolated child subprocess so `os._exit(0)` and `SyntaxError`/`ImportError` fail pytest (exit 1) instead of forging exit 0 or hiding behind a collection error. A review without `--sandbox` never contacts the sandbox. The earlier live run (`81dbeea`) is in `docs/novita_sandbox_run.md`.

**Remaining demo-only limits:** `--sandbox` is still a demo check on the bundled fixture. Even with subprocess isolation blocking `os._exit(0)`, an adversarial single-file `payment_client.py` can still detect mocked `requests.post`/`time.sleep` and behave safely only under test, so exit 0 is never proof of safety. The post-audit hardening pass was verified offline across all 65 collected tests, local `git`/`pytest` exploit PoCs, and mutation checks, then re-verified live on Novita sandbox (`pr_1042` exited 1 with `assert 5 == 3` and `  | `-prefixed output, `pr_1043` skipped, 0 sandboxes left running) and with Snyk Code (`snyk code test`: 0 findings). It carries no Entire checkpoint trailer because the isolated hackathon runner user was already torn down.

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

After the deadline, three more checkpoints recorded the opt-in Novita sandbox:
- `01M9Y9DQSNGXTFVYY7CT7W66VC` (`e9c8e8c`) — `review --sandbox`, the `fixtures/checkout-api` fixture and its retry test
- `01M9YHF5RTVQQJ0Z1TKF4743J7` (`81dbeea`) — post-review hardening pass: timeouts no longer crash the review, control characters in sandbox output are escaped (plain-text lines still print verbatim at column 0), and a text-based diff-header check skips ordinary diffs that name other files (demo-only; does not block git `copy`/`rename` or non-`a/`/`b/` headers — see limitations above)
- `01M9YHNXVAYN0R9S10R8PBZA91` (`db4ea7a`) — tests for the output tail and for keeping the key out of error messages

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

- **Novita AI hosted run (post-deadline, [`docs/novita_demo_run.md`](docs/novita_demo_run.md)):** `qwen/qwen3.8-flash` + `baai/bge-m3` (`1024` dims) blocks `pr_1042_payment_retry.diff` with cited sources across `incidents`, `tickets`, and `review_rules`, passes `pr_1043_readme_typo.diff` as `OK`, names `01M9XY9XNHXBRQNS2VX0BENTPQ` on `ask --datasets checkpoints`, and persists `teach` + `cognee.improve()` rules across cold process restarts.
- **Novita sandbox run (post-deadline, [`docs/novita_sandbox_run.md`](docs/novita_sandbox_run.md)):** `review --sandbox` applies `pr_1042_payment_retry.diff` to the fixture inside a Novita sandbox, where pytest exits with code 1 (`assert 5 == 3`, five attempts instead of three); the typo PR skips the sandbox, and a review without `--sandbox` prints the same sections as before.
- **Pre-deadline hosted run (`docs/hosted_demo_run.md`):** recorded with an OpenAI-compatible hosted profile (`qwen3.7-flash` + `jina-embeddings-v3`, `1024` dims) showing the same `BLOCK` / `OK` / `01M9XY9XNHXBRQNS2VX0BENTPQ` behavior.
- **Local 8B caveat (`docs/verdict_check.md`):** small local 8B models can ignore the explicit `VERDICT:` instruction; use a hosted OpenAI-compatible profile such as `.env.novita.example` for demos.

## Security scan status

- `app-security-score` against this public repo: **10/10**, with Snyk Code (SAST) run on our code and 0 findings. It first reported two low Path Traversal findings in `aegis.py`; checkpoints `01M9Y1H4KJ522MEHXYTF2JTPNP` and `01M9Y1TT59XHAYNFA5X9YXXT9S` fixed them (user paths are reduced to plain file names inside `data/` and `docs/`).
- The tool's own dependency scan can't run here: its Alpine container has no `lancedb` wheel, so `cognee` can't be installed there.
- We ran `snyk test` on `requirements.txt` ourselves in a glibc Python container: 17 advisories, all in transitive dependencies of `cognee` (for example `orjson`, `httpx`, `litellm`), most with no fixed release yet. After the deadline we added `novita-sandbox` and ran both scans again: Snyk Code still reports 0 findings, and `snyk test` reports the same 17 advisories, none new (`httpx`, already flagged, is also one of its dependencies). Re-running `snyk code test` after the post-audit sandbox hardening pass also reported 0 findings.

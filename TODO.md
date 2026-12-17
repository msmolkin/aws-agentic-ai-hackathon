# TODO

## Novita credits: inference and sandbox

Novita, one of the event sponsors, is giving us inference and sandbox credits. Chat calls already go through: on 2026-12-15 a test call to `qwen/qwen3.8-flash` was rejected with `403 NOT_ENOUGH_BALANCE` at 3:16 PM PST and succeeded at about 4:05 PM. Novita's balance API read $0.00 both times, so the credit seems to have arrived in a form that API doesn't show, probably a voucher.

Status on 2026-12-15, 4:52 PM PST: steps 0 and 1 are done on Novita. Chat and embeddings both work, and both sample PRs got the expected verdicts in fresh processes (`docs/novita_demo_run.md`). The voucher page and the optional balance and quota checks weren't looked at. Step 2 was finished after the deadline, on the evening of 2026-12-15: `review --sandbox` runs the PR's test in a Novita sandbox, and pytest exits with code 1 for `pr_1042` (`docs/novita_sandbox_run.md`).

### 0. Set up the key and confirm the credits (a person, five minutes)

- [ ] If the credits came as a voucher code, redeem it in the Novita console under **Billing → Vouchers → Add Voucher Code** (the Payments page is https://novita.ai/billing), and look there to see what's been applied.
- [x] Copy `.env.novita.example` to `.env.novita` on the machine that runs the demo, and open it in an editor:
  - Type the Novita key in as `LLM_API_KEY` and add a `NOVITA_API_KEY` line with the same key, which the commands below and the sandbox SDK read. Don't leave either blank. Cognee loads the file named by `COGNEE_ENV_FILE` with `override=True`, so a blank line wipes out a key exported in the shell. `EMBEDDING_API_KEY` falls back to `LLM_API_KEY`, so delete that line or fill it in too.
  - Replace the `/ABSOLUTE/PATH/TO/REPO` placeholders with real paths. Cognee accepts them as absolute paths and then fails trying to create folders at the filesystem root.
  - `.env.*` is gitignored. Never type the key into a shell command, a commit or a coding-agent prompt. The commands below read it from the file inside a subshell and pass it to `curl` on stdin, so it doesn't show up in a transcript or in `ps`.
- [x] Make one small chat call. It costs a fraction of a cent, and it's the real test of whether the credits work, because the balance API can read 0 while calls succeed:

  ```bash
  ( set -a; . ./.env.novita; set +a
    printf 'Authorization: Bearer %s\nContent-Type: application/json\n' "$NOVITA_API_KEY" |
      curl -s -H @- https://api.novita.ai/openai/v1/chat/completions \
        -d '{"model": "qwen/qwen3.8-flash", "max_tokens": 2048, "messages": [{"role": "user", "content": "Answer with one line: VERDICT: OK"}]}' )
  ```

  Expect `finish_reason` to be `stop` and the answer in `message.content`. Novita returns this model's reasoning in a separate `reasoning_content` field (seen on 2026-12-15), so `content` stays clean for Cognee and for `_parse_verdict`. Reasoning tokens count against `max_tokens`: a 1-token test came back with empty `content` and `finish_reason: length`, so never set `LLM_MAX_COMPLETION_TOKENS` low (Cognee's default is 16384).
- [ ] Optional free checks. The balance API reports `availableBalance` in units of 1/10,000 USD (`"10000"` means $1.00), and the sandbox quota shows the account's tier. Today that's the free tier: 5 sandboxes at a time, at most 2 vCPU and 4 GiB each, 1-hour sessions. That's plenty for step 2.

  ```bash
  ( set -a; . ./.env.novita; set +a
    printf 'Authorization: Bearer %s\n' "$NOVITA_API_KEY" |
      curl -s -H @- https://api.novita.ai/openapi/v1/billing/balance/detail
    echo
    printf 'X-API-KEY: %s\n' "$NOVITA_API_KEY" |
      curl -s -H @- https://api.us-phx-1.sandbox.novita.ai/sandboxes/quota )
  ```

### 1. Inference: run AegisGraph on Novita models

`.env.novita.example` uses `qwen/qwen3.8-flash` as the LLM and `baai/bge-m3` for embeddings. Both IDs were in Novita's live model list on 2026-12-15. Qwen costs $0.15 per 1M input tokens and $0.47 per 1M output tokens, with a 1M-token context and structured outputs. bge-m3 costs $0.01 per 1M tokens and returns 1024-dimension vectors. `/openai/v1/models` lists only chat models by default, so add `?model_type=embedding` to see bge-m3.

- [x] Load memory into the separate Novita store:

  ```bash
  COGNEE_ENV_FILE=.env.novita uv run python aegis.py load
  ```

  Don't point this profile at the local-model `.cognee_*` folders, because bge-m3 vectors have 1024 dimensions and the local nomic vectors have 768. The first run also downloads the bge-m3 tokenizer from Hugging Face (about 17 MB, once).
- [x] In a fresh process, review both sample PRs:
  - `COGNEE_ENV_FILE=.env.novita uv run python aegis.py review data/pr_1042_payment_retry.diff` should print `VERDICT: BLOCK` and cite INC-2041, SUP-877 and the payment review rules.
  - `COGNEE_ENV_FILE=.env.novita uv run python aegis.py review data/pr_1043_readme_typo.diff` should print `VERDICT: OK`.
- [x] Ask the self-explain question and check that the answer cites `01M9XY9XNHXBRQNS2VX0BENTPQ`:

  ```bash
  COGNEE_ENV_FILE=.env.novita uv run python aegis.py ask --datasets checkpoints "Why did AegisGraph switch from one flat dataset to separate datasets, and which Entire checkpoint shows that decision?"
  ```

- [x] Record all three outputs in `docs/novita_demo_run.md`, laid out like `docs/hosted_demo_run.md`, and update the README's Novita section with what actually happened.
- [x] `ENV_FILE=.env.novita ./demo.sh` should run cleanly as the stage demo.

Done when both PRs get the expected verdict on Novita in a fresh process and the run is written down.

### 2. Sandbox: run the PR's tests in a Novita sandbox

Memory can tell the reviewer that a diff looks like INC-2041. Running the diff's tests in a Novita sandbox shows whether the change really breaks the retry rules, and the AI-written code runs in Novita's isolated sandbox instead of on the reviewer's machine. Keep it opt-in so the default review stays offline and free.

- [x] Add a small fixture, `fixtures/checkout-api/payment_client.py`, holding the pre-PR code. From line 12 on it must match the old side of `data/pr_1042_payment_retry.diff` exactly (`import time` on line 11, `GATEWAY_URL` defined above it), and the file must end at the final `raise RuntimeError(...)`. That hunk has no trailing context, so git anchors it at the end of the file.
- [x] Add `fixtures/checkout-api/test_payment_client.py`. It patches `requests.post` to always raise `requests.RequestException` and patches `time.sleep` to record the delays, calls `charge_gateway` inside `pytest.raises(Exception)`, and then asserts exactly 3 attempts and delays of 0.2 s and 0.4 s. It needs no network. The unpatched fixture passes, and the PR's version fails with 5 attempts and no delays (both checked against a scratch copy on 2026-12-15).
- [x] Fix the hunk header in `data/pr_1042_payment_retry.diff` from `@@ -12,13 +12,11 @@` to `@@ -12,15 +12,13 @@`. The body has 15 old and 13 new lines, so git reads only part of the hunk and then rejects it with `patch does not apply`. With the corrected header it applies cleanly to a matching fixture, and the result compiles. Change nothing else in the file. The review reads only the `PR:` line and the `+`/`-` lines, so the review input stays identical and every recorded demo run stays valid. `data/pr_1043_readme_typo.diff` has the same problem (its header says 7 and 7, the body has 5 and 5), but it touches no fixture file, so the sandbox should skip it.
- [x] Add the SDK with `uv add novita-sandbox==2.1.6`, then refresh the export with `uv export --no-dev --no-hashes --format requirements-txt -o requirements.txt`. Pin the version so a later upload can't change it (the newest PyPI uploads are pre-releases). On 2026-12-15, 2.1.6 resolved with every currently locked version held fixed (`uv pip compile` on Python 3.12 and 3.13) and added only `bracex`, `dockerfile-parse` and `wcmatch`. Re-run the Snyk dependency scan afterwards.
- [x] Add a `--sandbox` flag to `aegis.py review`:
  - Keep `subprocess` out of `aegis.py` by doing the patching inside the sandbox, and build every local path from `REPO_ROOT` plus a fixed name, the way `_safe_data_file` does. That keeps the path-traversal fixes from ed348a6 and 448c748 intact and Snyk Code clean.
  - Create the sandbox with `sbx = Sandbox.create(timeout=300, api_key=key)` from `novita_sandbox` (`timeout` is the sandbox lifetime in seconds), then, inside a `try` whose `finally` calls `sbx.kill()`, upload the fixture files and the diff to `/tmp/aegis` with `sbx.files.write(path, text)`.
  - Run three separate `sbx.commands.run(cmd, timeout=180)` calls: `cd /tmp/aegis && git apply --check pr.diff && git apply pr.diff`, then `python3 -m pip install -q pytest requests`, then `cd /tmp/aegis && python3 -m pytest -q`. Each call has its own 60-second default timeout, which a pip install can exceed, hence `timeout=180`.
  - Any non-zero exit raises `CommandExitException`, which carries `stdout`, `stderr` and `exit_code`. A failure in the first two calls means the sandbox setup failed: print the stderr tail and treat it as no evidence. For pytest, read `exit_code` from the result or the exception: 0 means the tests pass, 1 means they fail (evidence against the PR), and anything else is a sandbox error (no evidence).
  - Print the exit code and the last 30 or so lines of output under a `## sandbox` heading next to the memory evidence.
- [x] Read the key from `NOVITA_API_KEY` and never print it. Add the variable to `.env.novita.example` as a commented-out line, because a blank value would override an exported key. Don't fall back to `LLM_API_KEY`, which holds a different provider's key under the other profiles. Leave `NOVITA_DOMAIN` unset: setting it to `sandbox.novita.ai` picks the legacy v1 region, where some calls raise `NotImplementedError`. The older E2B-SDK route is legacy too.
- [x] With no key, `--sandbox` prints one clear skip line and the normal review still finishes. If the account has no credit, Novita's docs say creation fails with `SandboxException: 402: insufficient balance`, so report that once instead of retrying.
- [x] Treat the sandbox result as evidence first. A later change can stop a pytest exit code of 1 from ever ending in `VERDICT: OK` (downgrade it to REVIEW), but it shouldn't override the `review_rules` policy.
- [x] Unit-test the wrapper with a fake sandbox object and no network. Gate any live test behind an environment variable so a plain `pytest` run stays free and offline.
- [x] On the first live run, confirm that the default `base` template has `python3`, pip and `git`, since Novita's docs don't describe its contents. If it doesn't, try the `code-interpreter-v1` template (the name comes from the SDK's own tests).

Done when `COGNEE_ENV_FILE=.env.novita uv run python aegis.py review data/pr_1042_payment_retry.diff --sandbox` shows pytest exit code 1 from inside the sandbox, the typo PR's sandbox step is skipped, and a review without `--sandbox` makes no sandbox call and prints the same sections as before.

What the build changed from this plan:

- In the first version (`e9c8e8c`): `review` rejects unknown options and extra arguments instead of ignoring them.
- After a review of the first version (`81dbeea`, `db4ea7a`):
  - Added a text-based filter on `diff --git a/... b/...`, `---`, and `+++` headers to skip ordinary diffs that don't name `checkout-api/payment_client.py` alone (note: its skip message says `"does not touch a fixtures/checkout-api file"` even for a diff touching only `checkout-api/test_payment_client.py`).
  - Control characters in sandbox output are escaped (`\x1b`, C0/C1/DEL) and long lines are cut at 300 characters (last 30 lines). A PR can't clear the screen or move the cursor to overwrite the real verdict at the top.
  - Errors from the SDK are reported by type name only, and a timeout or dropped connection during pytest counts as "no evidence" instead of crashing the review.
  - There's no live test in the suite. The 50 unit tests in `tests/test_aegis.py` run offline (against a fake SDK, including 1 local `git apply` + `pytest` test on the sample diff), and root `pytest` also collects the 1 fixture retry test in `fixtures/checkout-api/test_payment_client.py` (51 collected total). The live run is written up in `docs/novita_sandbox_run.md`.

Known limitations (post-event audit, 2026-12-16; left unfixed as a hackathon demo):

- **Text-only diff gate is bypassable:** `_sandbox_diff_paths()` only reads `diff --git a/... b/...`, `---`, and `+++` lines. A crafted diff using git `copy`/`rename` extended headers or non-`a/`/`b/` headers passes the check and `git apply`, allowing it to alter `test_payment_client.py` or create `conftest.py` and print `"Sandbox pytest passed (exit 0)."`.
- **Exit 0 is forgeable in-process:** the PR's `payment_client.py` executes inside the pytest process, so even a single-file diff can force exit 0 (e.g. `os._exit(0)` or test-aware branching). Treat exit 0 as non-evidence rather than proof that a PR is safe; only exit 1 is useful negative evidence.
- **Unprefixed output tail and buffering:** sanitized sandbox output prints at column 0 after the memory sections, so PR stdout can append a literal `## sandbox` block or `VERDICT: OK` line at the end of the review (commit `81dbeea`'s message overstated this as "cannot ... spoof verdict lines", and also called the previously executed `mkdir -p` command "unused"). Unicode bidi/invisible format characters are not escaped, and `novita-sandbox` buffers full stdout/stderr in memory before `_format_sandbox_output` takes the 30-line tail.
- **Test coverage gaps:** the current suite passes offline (51 collected) but does not assert that `main()` defaults `--sandbox` to off, that sandbox outcomes cannot alter the `VERDICT:` line, or that `## sandbox` prints after the memory sections.

Cost is small: 2 vCPU and 4 GiB comes to about $0.117 an hour, so a two-minute run costs under half a cent. Sandboxes have internet access by default, which the pip install needs.

### Gotchas found while preparing this

- `GET https://api.novita.ai/openai/v1/models` returns 200 even with no key or a made-up key, so it can't tell you whether a key works. The balance and quota endpoints return 401 for a missing or wrong key.
- Before the credits landed, chat and embedding calls returned `403 NOT_ENOUGH_BALANCE`. Cognee's embedding calls stop on a 403, but its LLM retry doesn't treat a 403 as final, so an LLM call keeps backing off for at least four minutes before it fails. If `load` looks hung, run the chat call from step 0.
- Keep `AUTO_FEEDBACK=false` in the Novita profile. It's a real Cognee setting, and turning it on adds a paid feedback call to every `review` turn, because `review` passes a session ID.
- Don't add `HUGGINGFACE_TOKENIZER` to `.env.novita`. Cognee ignores it for `openai_compatible` embeddings and resolves the tokenizer from `EMBEDDING_MODEL` instead.

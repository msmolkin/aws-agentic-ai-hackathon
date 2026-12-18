# Sandbox run on Novita

Recorded on 2026-12-15 between 8:25 and 8:29 PM PST, after the submission deadline, at commit `81dbeea`. The next commit, `db4ea7a`, changes only tests. The first version of the feature (`e9c8e8c`) gave the same three results at about 8:01 PM. A review of that version led to `81dbeea` (checkpoint `01M9YHF5RTVQQJ0Z1TKF4743J7`) and `db4ea7a` (checkpoint `01M9YHNXVAYN0R9S10R8PBZA91`); see the end of step 2 in `TODO.md` for what changed.

`review --sandbox` uploads `fixtures/checkout-api/payment_client.py` (the payment client before the PR), its retry test and the diff to a Novita sandbox created with the `novita-sandbox` SDK 2.1.6. In the sandbox it runs `git apply`, installs pytest and requests with pip, and runs pytest. The default sandbox template had `python3`, pip and `git`. The memory side is the same Novita profile as `docs/novita_demo_run.md` (`qwen/qwen3.8-flash`, `baai/bge-m3`), with `NOVITA_API_KEY` added to `.env.novita`. Each command ran as a separate process. The logs below are stdout only, minus Cognee's and the SDK's log lines; the SDK's request log showed the sandbox being deleted afterwards (HTTP 204), and the two runs that skip the sandbox called only Novita's chat and embedding API. The output was checked for the key before it was saved: 0 matches.

| Command | Expected | Result |
|---|---|---|
| `review data/pr_1042_payment_retry.diff --sandbox` | BLOCK, sandbox pytest exit 1 | BLOCK; pytest exit 1 (`assert 5 == 3`) |
| `review data/pr_1043_readme_typo.diff --sandbox` | OK, sandbox skipped | OK; one skip line, no sandbox created |
| `review data/pr_1042_payment_retry.diff` | BLOCK, no sandbox section | BLOCK; same sections as before (`incidents`, `tickets`, `review_rules`) |

The sandbox result is evidence only. It's printed after the memory sections and doesn't change the verdict, which still comes from `review_rules`. At commit `81dbeea` (when these logs were captured), the sandbox path had demo-only limitations: its text-based diff-header filter could be bypassed with git `copy`/`rename` or non-`a/`/`b/` headers, PR code ran inside the pytest process (so `os._exit(0)` could forge exit 0), and sanitized stdout/stderr lines printed unprefixed at column 0. A later post-audit hardening pass on `main` fixed those defects (verified offline across 65 tests/PoCs/mutations, re-verified live on Novita sandbox where `pr_1042` exited 1 with `assert 5 == 3` and `  | `-prefixed output while `pr_1043` skipped, and re-scanned with `snyk code test` at 0 findings — see `README.md` and `TODO.md`), though exit 0 remains non-proof of safety against test-aware PR backdoors.

## Risky PR with `--sandbox`

```text
$ COGNEE_ENV_FILE=.env.novita uv run python aegis.py review data/pr_1042_payment_retry.diff --sandbox

Session: review-pr_1042_payment_retry-c83d2280

VERDICT: BLOCK

## incidents
VERDICT: BLOCK

The PR increases payment client retries from `MAX_RETRIES = 3` to `MAX_RETRIES = 5` and removes the exponential backoff sleep based on `BACKOFF_BASE_MS = 200`.

This directly mirrors the root cause of INC-2041: failed calls to the Stripe gateway were retried 5 times with no backoff, which exhausted the connection pool and caused checkout request timeouts. The approved fix for INC-2041 was to limit retries to 3 with exponential backoff using a 200 ms base, and add a circuit breaker. This change risks repeating that incident.

Related items:
- INC-2041: Checkout API timeouts, SEV-2
- SUP-877: follow-up ticket for INC-2041
- Affected components/services from the memory: `checkout-api`, `payment client`, `stripe gateway`, `connection pool`, `circuit breaker`

Because this change removes the retry limits and backoff behavior established after INC-2041, it is risky and should be blocked.

Evidence:
- chunk 1 of document text_9e49d56becf4c95f07228032dd3270c3 (data_id: ed9f3e79-2b9d-49d5-a493-2da6d7d19c49, chunk_id: efab7b07-73e5-5277-a924-166c4ed34e39): "Source: incident_note.md Dataset: incidents # INC-2041: Checkout API timeouts (sample data) Date: 2026-12-02 Severity: SEV-2 Service: checkout-api Between 14:0…"
Sources:
- incidents :: incident_note.md

## tickets
VERDICT: BLOCK

The PR increases payment client retries from `MAX_RETRIES = 3` to `MAX_RETRIES = 5` and removes the exponential backoff sleep based on `BACKOFF_BASE_MS = 200`.

This directly mirrors the root cause of INC-2041: failed calls to the Stripe gateway were retried 5 times with no backoff, which exhausted the connection pool and caused checkout request timeouts. The approved fix for INC-2041 was to limit retries to 3 with exponential backoff using a 200 ms base, and add a circuit breaker. This change risks repeating that incident.

Related items:
- INC-2041: Checkout API timeouts, SEV-2
- SUP-877: follow-up ticket for INC-2041
- Affected components/services from the memory: `checkout-api`, `payment client`, `stripe gateway`, `connection pool`, `circuit breaker`

Because this change removes the retry limits and backoff behavior established after INC-2041, it is risky and should be blocked.

VERDICT: BLOCK

The PR diff increases `MAX_RETRIES` from `3` to `5` and removes the exponential backoff sleep based on `BACKOFF_BASE_MS = 200`. This is risky in the context of the recalled support incident because `SUP-877` links a `checkout timeout` and retried checkout flow to a duplicate payment charge, and it is explicitly connected to incident `INC-2041`.

Related items from the context:
- `SUP-877`: High-priority ticket reporting a duplicate `$249.00` charge after a checkout timeout for order `88120`. The ticket states the resolution includes adding an idempotency key to payment requests so a retried checkout cannot charge twice.
- `INC-2041`: Incident linked to `SUP-877`; the memory shows this is the incident associated with the checkout timeout / duplicate charge issue.
- `checkout timeout` event: The first checkout attempt showed a timeout, which led to the customer retrying.
- `duplicate charge` payment: The retried checkout produced two identical charges.
- `add idempotency key` action: The ticket’s resolution step to prevent retried checkout from charging twice.
- Review rules: No explicit review rules are present in the supplied context.

Why the change is risky:
- The PR increases automatic payment retries, which can amplify load or delay resolution during gateway errors.
- The PR removes backoff between retries, making retries more aggressive.
- The diff does not show the addition of an idempotency key, despite `SUP-877` identifying idempotency as the mitigation for duplicate charges caused by retried checkout requests.
- Because `SUP-877` is linked to `INC-2041`, this change risks repeating the timeout/duplicate-charge pattern associated with that incident unless the idempotency mitigation is already present and verified.

Given the recalled ticket and incident, the PR should be blocked pending confirmation that payment retries are safe from duplicate charges, ideally with evidence that `SUP-877`’s idempotency-key mitigation is implemented and effective.

Evidence:
- chunk 1 of document text_88b0142ae8702675f63b12cec48fd536 (data_id: bf3d90f7-7390-44de-9976-5bdb8b1bde6d, chunk_id: 033d0ad7-4569-5fda-aa41-2546230b764d): "Source: support_ticket.md Dataset: tickets # SUP-877: Customer charged twice after checkout timeout (sample data) Opened: 2026-12-02 15:10 UTC Customer: Acme O…"
Sources:
- tickets :: support_ticket.md

## review_rules
VERDICT: BLOCK

The PR increases payment client retries from `MAX_RETRIES = 3` to `MAX_RETRIES = 5` and removes the exponential backoff sleep based on `BACKOFF_BASE_MS = 200`.

This directly mirrors the root cause of INC-2041: failed calls to the Stripe gateway were retried 5 times with no backoff, which exhausted the connection pool and caused checkout request timeouts. The approved fix for INC-2041 was to limit retries to 3 with exponential backoff using a 200 ms base, and add a circuit breaker. This change risks repeating that incident.

Related items:
- INC-2041: Checkout API timeouts, SEV-2
- SUP-877: follow-up ticket for INC-2041
- Affected components/services from the memory: `checkout-api`, `payment client`, `stripe gateway`, `connection pool`, `circuit breaker`

Because this change removes the retry limits and backoff behavior established after INC-2041, it is risky and should be blocked.

VERDICT: BLOCK

The PR diff increases `MAX_RETRIES` from `3` to `5` and removes the exponential backoff sleep based on `BACKOFF_BASE_MS = 200`. This is risky in the context of the recalled support incident because `SUP-877` links a `checkout timeout` and retried checkout flow to a duplicate payment charge, and it is explicitly connected to incident `INC-2041`.

Related items from the context:
- `SUP-877`: High-priority ticket reporting a duplicate `$249.00` charge after a checkout timeout for order `88120`. The ticket states the resolution includes adding an idempotency key to payment requests so a retried checkout cannot charge twice.
- `INC-2041`: Incident linked to `SUP-877`; the memory shows this is the incident associated with the checkout timeout / duplicate charge issue.
- `checkout timeout` event: The first checkout attempt showed a timeout, which led to the customer retrying.
- `duplicate charge` payment: The retried checkout produced two identical charges.
- `add idempotency key` action: The ticket’s resolution step to prevent retried checkout from charging twice.
- Review rules: No explicit review rules are present in the supplied context.

Why the change is risky:
- The PR increases automatic payment retries, which can amplify load or delay resolution during gateway errors.
- The PR removes backoff between retries, making retries more aggressive.
- The diff does not show the addition of an idempotency key, despite `SUP-877` identifying idempotency as the mitigation for duplicate charges caused by retried checkout requests.
- Because `SUP-877` is linked to `INC-2041`, this change risks repeating the timeout/duplicate-charge pattern associated with that incident unless the idempotency mitigation is already present and verified.

Given the recalled ticket and incident, the PR should be blocked pending confirmation that payment retries are safe from duplicate charges, ideally with evidence that `SUP-877`’s idempotency-key mitigation is implemented and effective.

VERDICT: BLOCK

The PR is risky because it directly violates the payment retry review rules introduced after the `INC-2041` / `SUP-877` review and documented in `review_rules.md`.

Applied rules and related items:

- `review_rules.md` — Payment retry review rules, owned by platform team, created post-`INC-2041` / `SUP-877`.
- `INC-2041` — referenced incident linked to the payment retry review rules and required for blocking rule-violating changes.
- `SUP-877` — referenced support review associated with the same incident/review context.
- Review rule: retries in payment paths are capped at 3 attempts.
- Review rule: payment retries must use exponential backoff with a 200 ms base.
- Review rule: payment paths must include a circuit breaker for gateway failures.
- Review rule: every payment request must carry an idempotency key so retried checkouts cannot charge twice.
- Reviewer correction: never remove an idempotency check from payment handlers.

Specific violations visible in the diff:

1. Retry cap exceeded  
   The change increases `MAX_RETRIES` from `3` to `5`. This violates the rule that payment path retries are capped at 3 attempts.

2. Exponential backoff removed  
   The change removes `BACKOFF_BASE_MS = 200` and removes the sleep call:
   `time.sleep((BACKOFF_BASE_MS / 1000) * (2 ** attempt))`.
   This violates the requirement that payment retries use exponential backoff with a 200 ms base.

3. Gateway-error resilience lacks evidenced circuit breaker  
   The PR claims improved resilience against gateway errors, but the diff does not show the required circuit breaker behavior mandated by `review_rules.md` for payment paths.

4. Idempotency safety not evidenced in diff  
   The rules require every payment request to carry an idempotency key so retried checkouts cannot charge twice. The diff increases retries without showing that idempotency-key behavior remains intact or is being verified.

Because the diff violates explicit payment retry rules and is directly associated with `INC-2041`, the change must be blocked and linked to `INC-2041`.

Evidence:
- chunk 1 of document text_5ea9844127c7c5c2e9bd7064d5537624 (data_id: 7b80064b-06f9-4238-bf65-da930bfedcaa, chunk_id: 438519dc-e805-5b0a-b5e3-be5fa8fc3fcc): "Source: review_rules.md Dataset: review_rules # Payment retry review rules (sample data) Created: 2026-12-03 (post-INC-2041 / SUP-877 review) Owner: platform t…"
- chunk 1 of document text_4391f74df9bff7fbb14d6a3146a22e74 (data_id: 0347e092-204b-4167-a2fb-163a4ac7a9dd, chunk_id: 4446ff10-a2c4-5bd3-8989-bf858816cd2b): "Source: reviewer_feedback Dataset: review_rules Reviewer correction/rule: Never remove an idempotency check from payment handlers."

Sources:
- review_rules :: review_rules.md

## sandbox
Sandbox pytest failed (exit 1). Evidence against the PR.
Exit code: 1
stdout (last 30 line(s)):
F                                                                        [100%]
=================================== FAILURES ===================================
___________________ test_charge_gateway_retries_with_backoff ___________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7f07bb01e390>

    def test_charge_gateway_retries_with_backoff(monkeypatch):
        attempts = {"count": 0}
        delays = []
    
        def fake_post(*args, **kwargs):
            attempts["count"] += 1
            raise requests.RequestException("gateway down")
    
        def fake_sleep(seconds):
            delays.append(seconds)
    
        monkeypatch.setattr(payment_client.requests, "post", fake_post)
        monkeypatch.setattr(payment_client.time, "sleep", fake_sleep)
    
        with pytest.raises(Exception):
            payment_client.charge_gateway({"order_id": "ORD-1", "amount_cents": 4200})
    
>       assert attempts["count"] == 3
E       assert 5 == 3

checkout-api/test_payment_client.py:31: AssertionError
=========================== short test summary info ============================
FAILED checkout-api/test_payment_client.py::test_charge_gateway_retries_with_backoff
1 failed in 0.04s
(process exit code 0, 72 s)
```

## Typo PR with `--sandbox`

Memory sections shortened to their verdict lines; all three say OK.

```text
$ COGNEE_ENV_FILE=.env.novita uv run python aegis.py review data/pr_1043_readme_typo.diff --sandbox
Session: review-pr_1043_readme_typo-65bbd393
VERDICT: OK
## incidents
VERDICT: OK
## tickets
VERDICT: OK
## review_rules
VERDICT: OK
## sandbox
Skipped sandbox: pr_1043_readme_typo.diff does not touch a fixtures/checkout-api file.
(process exit code 0, 47 s)
```

## Risky PR without `--sandbox`

Memory sections shortened to their verdict lines. There's no `## sandbox` section, and no sandbox was created.

```text
$ COGNEE_ENV_FILE=.env.novita uv run python aegis.py review data/pr_1042_payment_retry.diff
Session: review-pr_1042_payment_retry-629e03ac
VERDICT: BLOCK
## incidents
VERDICT: BLOCK
## tickets
VERDICT: BLOCK
## review_rules
VERDICT: BLOCK
(process exit code 0, 68 s)
```

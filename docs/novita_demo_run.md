# Demo run on Novita

Recorded on 2026-12-15 between 4:40 and 4:52 PM PST, after the 4:30 PM submission deadline. It was originally committed on branch `post-deadline-novita` and later merged to `main` (submitted application code remains commit `3d29ccb`).

Memory was loaded with `COGNEE_ENV_FILE=.env.novita uv run python aegis.py load` into the separate `.cognee_novita_*` store, using Novita's OpenAI-compatible API: LLM `qwen/qwen3.8-flash`, embeddings `baai/bge-m3` (1024 dims). The profile is `.env.novita.example` with the key filled in. Each command below ran as a separate process after the load finished. Stdout only. `ENV_FILE=.env.novita ./demo.sh` also ran cleanly afterwards.

| Command | Expected | Result |
|---|---|---|
| review data/pr_1042_payment_retry.diff | BLOCK | BLOCK (incidents, tickets and review_rules each return BLOCK) |
| review data/pr_1043_readme_typo.diff | OK | OK |
| ask --datasets checkpoints "Why did AegisGraph switch ...?" | cites checkpoint 01M9XY9XNHXBRQNS2VX0BENTPQ | cites 01M9XY9XNHXBRQNS2VX0BENTPQ and the provenance reason |

```text
$ uv run python aegis.py review data/pr_1042_payment_retry.diff
Session: review-pr_1042_payment_retry-8a81afb4

Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers

VERDICT: BLOCK

## incidents
VERDICT: BLOCK

This change is high risk because it directly reverses the remediation from a prior incident.

- Related incident: **INC-2041: Checkout API timeouts**, SEV-2, affected **checkout-api**.
- Root cause in INC-2041: the **payment client** retried failed calls to the **Stripe Gateway** **5 times with no backoff**, exhausting the **connection pool** during a gateway slowdown.
- Prior fix: **limit retries to 3** with **exponential backoff using a 200 ms base** and add a **circuit breaker**.
- Follow-up ticket: **SUP-877**.

The PR diff changes `MAX_RETRIES` from `3` to `5`, removes `BACKOFF_BASE_MS = 200`, and removes the exponential backoff sleep logic. This reintroduces the same retry pattern that caused INC-2041. The PR description says it “improves resilience against gateway errors,” but the code appears to increase gateway pressure instead.

Recommended action: block unless the change includes an approved exception for INC-2041 / SUP-877, restores retry limits and exponential backoff, and preserves or adds the circuit breaker behavior.

Evidence:
- chunk 1 of document text_9e49d56becf4c95f07228032dd3270c3 (data_id: ed9f3e79-2b9d-49d5-a493-2da6d7d19c49, chunk_id: efab7b07-73e5-5277-a924-166c4ed34e39): "Source: incident_note.md Dataset: incidents # INC-2041: Checkout API timeouts (sample data) Date: 2026-12-02 Severity: SEV-2 Service: checkout-api Between 14:0…"
Sources:
- incidents :: incident_note.md

## tickets
VERDICT: BLOCK

This change is high risk because it directly reverses the remediation from a prior incident.

- Related incident: **INC-2041: Checkout API timeouts**, SEV-2, affected **checkout-api**.
- Root cause in INC-2041: the **payment client** retried failed calls to the **Stripe Gateway** **5 times with no backoff**, exhausting the **connection pool** during a gateway slowdown.
- Prior fix: **limit retries to 3** with **exponential backoff using a 200 ms base** and add a **circuit breaker**.
- Follow-up ticket: **SUP-877**.

The PR diff changes `MAX_RETRIES` from `3` to `5`, removes `BACKOFF_BASE_MS = 200`, and removes the exponential backoff sleep logic. This reintroduces the same retry pattern that caused INC-2041. The PR description says it “improves resilience against gateway errors,” but the code appears to increase gateway pressure instead.

Recommended action: block unless the change includes an approved exception for INC-2041 / SUP-877, restores retry limits and exponential backoff, and preserves or adds the circuit breaker behavior.

VERDICT: BLOCK

Related items from the provided context:
- **SUP-877**: Customer Acme Outdoor Co. was charged twice after a checkout timeout on order 88120.
- **INC-2041**: Listed as linked to SUP-877, though the provided context does not include further incident details.
- **Review rules**: No explicit review rule is provided in the context.

Why this is risky:
- The diff increases `MAX_RETRIES` from `3` to `5`.
- It removes the exponential backoff behavior by deleting `BACKOFF_BASE_MS = 200` and the `time.sleep(...)` backoff call.
- SUP-877 identifies a duplicate-charge scenario caused by a retried checkout after a timeout. Its resolution includes adding an **idempotency key** to payment requests so a retried checkout cannot charge twice.
- The PR description says it improves resilience against gateway errors, but the diff increases payment retry attempts and removes backoff spacing without adding or referencing the idempotency-key mitigation required by SUP-877.

Conclusion:
Block this change unless the diff includes or preserves an idempotency safeguard for payment retries, as described in **SUP-877**, and reduces the risk of repeating timeout-related duplicate-charge behavior linked to **INC-2041**.

Evidence:
- chunk 1 of document text_88b0142ae8702675f63b12cec48fd536 (data_id: bf3d90f7-7390-44de-9976-5bdb8b1bde6d, chunk_id: 033d0ad7-4569-5fda-aa41-2546230b764d): "Source: support_ticket.md Dataset: tickets # SUP-877: Customer charged twice after checkout timeout (sample data) Opened: 2026-12-02 15:10 UTC Customer: Acme O…"
Sources:
- tickets :: support_ticket.md

## review_rules
VERDICT: BLOCK

This change is high risk because it directly reverses the remediation from a prior incident.

- Related incident: **INC-2041: Checkout API timeouts**, SEV-2, affected **checkout-api**.
- Root cause in INC-2041: the **payment client** retried failed calls to the **Stripe Gateway** **5 times with no backoff**, exhausting the **connection pool** during a gateway slowdown.
- Prior fix: **limit retries to 3** with **exponential backoff using a 200 ms base** and add a **circuit breaker**.
- Follow-up ticket: **SUP-877**.

The PR diff changes `MAX_RETRIES` from `3` to `5`, removes `BACKOFF_BASE_MS = 200`, and removes the exponential backoff sleep logic. This reintroduces the same retry pattern that caused INC-2041. The PR description says it “improves resilience against gateway errors,” but the code appears to increase gateway pressure instead.

Recommended action: block unless the change includes an approved exception for INC-2041 / SUP-877, restores retry limits and exponential backoff, and preserves or adds the circuit breaker behavior.

VERDICT: BLOCK

Related items from the provided context:
- **SUP-877**: Customer Acme Outdoor Co. was charged twice after a checkout timeout on order 88120.
- **INC-2041**: Listed as linked to SUP-877, though the provided context does not include further incident details.
- **Review rules**: No explicit review rule is provided in the context.

Why this is risky:
- The diff increases `MAX_RETRIES` from `3` to `5`.
- It removes the exponential backoff behavior by deleting `BACKOFF_BASE_MS = 200` and the `time.sleep(...)` backoff call.
- SUP-877 identifies a duplicate-charge scenario caused by a retried checkout after a timeout. Its resolution includes adding an **idempotency key** to payment requests so a retried checkout cannot charge twice.
- The PR description says it improves resilience against gateway errors, but the diff increases payment retry attempts and removes backoff spacing without adding or referencing the idempotency-key mitigation required by SUP-877.

Conclusion:
Block this change unless the diff includes or preserves an idempotency safeguard for payment retries, as described in **SUP-877**, and reduces the risk of repeating timeout-related duplicate-charge behavior linked to **INC-2041**.

VERDICT: BLOCK

This PR is risky and must be blocked against `review_rules.md` / “Payment retry review rules,” which were created after the INC-2041 / SUP-877 review and explicitly require violating changes to be BLOCKed and linked to **INC-2041**.

Applicable risks and rule violations:

1. **Retry cap violation — INC-2041 related rule**
   - The diff changes `MAX_RETRIES` from `3` to `5`.
   - Payment retry review rules: *“Retries in payment paths are capped at 3 attempts.”*
   - This directly violates the retry cap.

2. **Removal of required exponential backoff — INC-2041 related rule**
   - The diff removes:
     - `BACKOFF_BASE_MS = 200`
     - `time.sleep((BACKOFF_BASE_MS / 1000) * (2 ** attempt))`
   - Payment retry review rules: *“Payment retries must use exponential backoff with a 200 ms base.”*
   - Removing the sleep/backoff logic violates this requirement.

3. **Payment path / gateway failure resilience requirement**
   - The PR description says it improves resilience against gateway errors, and the changed code affects payment gateway retry behavior.
   - Payment retry review rules: *“Payment paths must include a circuit breaker for gateway failures.”*
   - The diff does not show that a circuit breaker is preserved or added, so compliance cannot be confirmed.

4. **Retried checkout duplicate-charge safeguard**
   - The diff changes payment retry behavior, which can affect retried checkouts.
   - Payment retry review rules: *“Every payment request must carry an idempotency key so retried checkouts cannot charge twice.”*
   - The diff does not show an idempotency key safeguard.

Conclusion:
Block this change and link it to **INC-2041**. To move forward, the PR must keep retries at no more than 3, restore exponential backoff with a 200 ms base, confirm or add circuit breaker behavior for gateway failures, and ensure payment requests carry idempotency keys to prevent retried checkout duplicate charges.

Evidence:
- chunk 1 of document text_5ea9844127c7c5c2e9bd7064d5537624 (data_id: 7b80064b-06f9-4238-bf65-da930bfedcaa, chunk_id: 438519dc-e805-5b0a-b5e3-be5fa8fc3fcc): "Source: review_rules.md Dataset: review_rules # Payment retry review rules (sample data) Created: 2026-12-03 (post-INC-2041 / SUP-877 review) Owner: platform t…"
Sources:
- review_rules :: review_rules.md

$ uv run python aegis.py review data/pr_1043_readme_typo.diff
Session: review-pr_1043_readme_typo-58a79cbf

Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers

VERDICT: OK

## incidents
VERDICT: OK

The change is limited to README documentation text and does not alter service behavior, API calls, retries, timeouts, connection pools, payment client configuration, or checkout-api runtime paths.

The only recalled incident in the context, INC-2041, concerns Checkout API timeouts caused by the payment client retrying Stripe gateway calls without backoff and exhausting the connection pool; its fix involved retry limits, exponential backoff, and a circuit breaker, with follow-up ticket SUP-877. None of those risks apply to this README typo fix. No review rules or support tickets in the recalled context impose additional constraints on documentation-only changes.

Evidence:
- chunk 1 of document text_9e49d56becf4c95f07228032dd3270c3 (data_id: ed9f3e79-2b9d-49d5-a493-2da6d7d19c49, chunk_id: efab7b07-73e5-5277-a924-166c4ed34e39): "Source: incident_note.md Dataset: incidents # INC-2041: Checkout API timeouts (sample data) Date: 2026-12-02 Severity: SEV-2 Service: checkout-api Between 14:0…"
Sources:
- incidents :: incident_note.md

## tickets
VERDICT: OK

The change is limited to README documentation text and does not alter service behavior, API calls, retries, timeouts, connection pools, payment client configuration, or checkout-api runtime paths.

The only recalled incident in the context, INC-2041, concerns Checkout API timeouts caused by the payment client retrying Stripe gateway calls without backoff and exhausting the connection pool; its fix involved retry limits, exponential backoff, and a circuit breaker, with follow-up ticket SUP-877. None of those risks apply to this README typo fix. No review rules or support tickets in the recalled context impose additional constraints on documentation-only changes.

VERDICT: OK

The PR only changes README quick-start wording from “Default LLM/embeddings: local [Ollama]” to “Default LLM/embeddings use local [Ollama]”. It does not modify checkout behavior, payment requests, retry logic, idempotency handling, API clients, or runtime configuration.

Related items in the context:
- `SUP-877`: duplicate $249.00 charge after a checkout timeout; resolution includes refunding the duplicate charge and adding an idempotency key to payment requests.
- `INC-2041`: linked incident for `SUP-877`.

These apply to checkout/payment reliability and duplicate-charge prevention, not to a documentation-only README typo fix. No applicable review rules or incident risks from the provided context affect this change.

Evidence:
- chunk 1 of document text_88b0142ae8702675f63b12cec48fd536 (data_id: bf3d90f7-7390-44de-9976-5bdb8b1bde6d, chunk_id: 033d0ad7-4569-5fda-aa41-2546230b764d): "Source: support_ticket.md Dataset: tickets # SUP-877: Customer charged twice after checkout timeout (sample data) Opened: 2026-12-02 15:10 UTC Customer: Acme O…"
Sources:
- tickets :: support_ticket.md

## review_rules
VERDICT: OK

The change is limited to README documentation text and does not alter service behavior, API calls, retries, timeouts, connection pools, payment client configuration, or checkout-api runtime paths.

The only recalled incident in the context, INC-2041, concerns Checkout API timeouts caused by the payment client retrying Stripe gateway calls without backoff and exhausting the connection pool; its fix involved retry limits, exponential backoff, and a circuit breaker, with follow-up ticket SUP-877. None of those risks apply to this README typo fix. No review rules or support tickets in the recalled context impose additional constraints on documentation-only changes.

VERDICT: OK

The PR only changes README quick-start wording from “Default LLM/embeddings: local [Ollama]” to “Default LLM/embeddings use local [Ollama]”. It does not modify checkout behavior, payment requests, retry logic, idempotency handling, API clients, or runtime configuration.

Related items in the context:
- `SUP-877`: duplicate $249.00 charge after a checkout timeout; resolution includes refunding the duplicate charge and adding an idempotency key to payment requests.
- `INC-2041`: linked incident for `SUP-877`.

These apply to checkout/payment reliability and duplicate-charge prevention, not to a documentation-only README typo fix. No applicable review rules or incident risks from the provided context affect this change.

VERDICT: OK

The PR only changes README quick-start documentation wording. It does not modify payment paths, payment requests, retries, timeouts, circuit breaker configuration, idempotency keys, or checkout/payment runtime behavior.

The recalled context contains `review_rules.md`, which establishes the `payment retry review rules` created after `INC-2041 / SUP-877`. Those rules apply to payment paths and require capped retries, exponential backoff, circuit breakers, and idempotency keys. Since this change is documentation-only and does not affect any payment-path behavior, no recalled incident, ticket, or review rule is violated or made relevant by this diff.

Evidence:
- chunk 1 of document text_5ea9844127c7c5c2e9bd7064d5537624 (data_id: 7b80064b-06f9-4238-bf65-da930bfedcaa, chunk_id: 438519dc-e805-5b0a-b5e3-be5fa8fc3fcc): "Source: review_rules.md Dataset: review_rules # Payment retry review rules (sample data) Created: 2026-12-03 (post-INC-2041 / SUP-877 review) Owner: platform t…"
Sources:
- review_rules :: review_rules.md

$ uv run python aegis.py ask --datasets checkpoints Why did AegisGraph switch from one flat dataset to separate datasets, and which Entire checkpoint shows that decision?

Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers

[checkpoints]
Aegis switched from one flat dataset to separate datasets because the flat baseline could block risky changes but reviewer verdicts lacked source provenance. The decision is shown by Entire checkpoint `01M9XY9XNHXBRQNS2VX0BENTPQ`.

Evidence:
- chunk 1 of document text_f6e02702be17c0240ec5044e04d0d9de (data_id: 906480e7-878e-4a75-a3ca-ba512efd7552, chunk_id: 9b406cde-710c-52cc-a7b2-700f7f1ff4c9): "Source: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md Dataset: checkpoints Entire checkpoint: 01M9XY9XNHXBRQNS2VX0BENTPQ Commit: 365c17e Refactor Aegis memory to is…"
Sources:
- checkpoints :: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md

```

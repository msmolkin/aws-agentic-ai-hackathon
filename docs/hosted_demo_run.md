# Demo run on a hosted model

Memory was loaded with `aegis.py load` through an OpenAI-compatible hosted profile (LLM `qwen3.7-flash`, embeddings `jina-embeddings-v3`, 1024 dims; same shape as `.env.novita.example`), into its own storage. Each command below ran as a separate process after the load finished. Stdout only.

| Command | Expected | Result |
|---|---|---|
| review data/pr_1042_payment_retry.diff | BLOCK | BLOCK (incidents, tickets and review_rules all cite INC-2041 / SUP-877 / the retry rules) |
| review data/pr_1043_readme_typo.diff | OK | OK |
| ask --datasets checkpoints "Why did AegisGraph switch ...?" | cites checkpoint 01M9XY9XNHXBRQNS2VX0BENTPQ | cites 01M9XY9XNHXBRQNS2VX0BENTPQ and the provenance reason |

```text
$ uv run python aegis.py review data/pr_1042_payment_retry.diff
Session: review-pr_1042_payment_retry-6c07edbd

Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers

VERDICT: BLOCK

## incidents
VERDICT: BLOCK
The proposed diff directly reverses the stabilization measures established for incident INC-2041. It increases `MAX_RETRIES` from 3 back to 5 and completely removes the exponential backoff (`time.sleep(...)`). According to the provided records, executing 5 retries with no backoff against the Stripe gateway previously exhausted the connection pool and caused widespread timeouts (SEV-2). Reintroducing these exact parameters poses a high risk of repeating that outage. Additionally, this change contradicts the corrective path documented in follow-up ticket SUP-877. The PR should be blocked until it aligns with the validated retry limit of 3 and mandatory exponential backoff.

Evidence:
- chunk 1 of document text_9e49d56becf4c95f07228032dd3270c3 (data_id: f53c3196-91da-4630-9ff4-36bb6d08dcad, chunk_id: b72bb3d9-9079-5890-871d-50a553936790): "Source: incident_note.md Dataset: incidents # INC-2041: Checkout API timeouts (sample data) Date: 2026-12-02 Severity: SEV-2 Service: checkout-api Between 14:0…"
Sources:
- incidents :: incident_note.md

## tickets
VERDICT: BLOCK
The proposed diff directly reverses the stabilization measures established for incident INC-2041. It increases `MAX_RETRIES` from 3 back to 5 and completely removes the exponential backoff (`time.sleep(...)`). According to the provided records, executing 5 retries with no backoff against the Stripe gateway previously exhausted the connection pool and caused widespread timeouts (SEV-2). Reintroducing these exact parameters poses a high risk of repeating that outage. Additionally, this change contradicts the corrective path documented in follow-up ticket SUP-877. The PR should be blocked until it aligns with the validated retry limit of 3 and mandatory exponential backoff.

VERDICT: BLOCK
The proposed diff modifies `MAX_RETRIES` and strips out exponential backoff, fundamentally changing how gateway request failures and timeouts are handled. Based on the provided records, this alteration risks repeating the timeout-driven failure and duplicate charge scenario documented in `SUP-877` and its linked incident `INC-2041`. Removing backoff while increasing retries amplifies pressure on the payment gateway during transient outages, directly contravening the stabilization measures intended to resolve the issue under `SUP-877` and `INC-2041`. The PR must be blocked until it realigns with the validated retry/backoff parameters established to prevent these recorded regressions.

Evidence:
- chunk 1 of document text_88b0142ae8702675f63b12cec48fd536 (data_id: 7b9856cf-bbf6-42ac-aeea-eefc5ac90c74, chunk_id: 9141be4b-d8fb-5f07-b907-288716b35a5a): "Source: support_ticket.md Dataset: tickets # SUP-877: Customer charged twice after checkout timeout (sample data) Opened: 2026-12-02 15:10 UTC Customer: Acme O…"
Sources:
- tickets :: support_ticket.md

## review_rules
VERDICT: BLOCK
The proposed diff directly reverses the stabilization measures established for incident INC-2041. It increases `MAX_RETRIES` from 3 back to 5 and completely removes the exponential backoff (`time.sleep(...)`). According to the provided records, executing 5 retries with no backoff against the Stripe gateway previously exhausted the connection pool and caused widespread timeouts (SEV-2). Reintroducing these exact parameters poses a high risk of repeating that outage. Additionally, this change contradicts the corrective path documented in follow-up ticket SUP-877. The PR should be blocked until it aligns with the validated retry limit of 3 and mandatory exponential backoff.

VERDICT: BLOCK
The proposed diff modifies `MAX_RETRIES` and strips out exponential backoff, fundamentally changing how gateway request failures and timeouts are handled. Based on the provided records, this alteration risks repeating the timeout-driven failure and duplicate charge scenario documented in `SUP-877` and its linked incident `INC-2041`. Removing backoff while increasing retries amplifies pressure on the payment gateway during transient outages, directly contravening the stabilization measures intended to resolve the issue under `SUP-877` and `INC-2041`. The PR must be blocked until it realigns with the validated retry/backoff parameters established to prevent these recorded regressions.

VERDICT: BLOCK
This change is highly risky and directly violates multiple constraints in `review_rules.md`. It increases `MAX_RETRIES` to 5, breaching the mandatory 3-attempt cap, and removes the exponential backoff logic, contradicting the required 200 ms base backoff strategy. Per the documented rules, any payment path change that violates these retry constraints is considered high-risk and must be BLOCKed and linked to incident `INC-2041`. Furthermore, this alteration disregards the stabilization measures referenced in support ticket `SUP-877`. The PR must revert to a maximum of 3 retries and reinstate mandatory exponential backoff to comply with established rules.

Evidence:
- chunk 1 of document text_5ea9844127c7c5c2e9bd7064d5537624 (data_id: af7e8455-8846-44e0-a130-cf58f0b9401c, chunk_id: 6e151362-7187-5411-855a-1e4489154a0c): "Source: review_rules.md Dataset: review_rules # Payment retry review rules (sample data) Created: 2026-12-03 (post-INC-2041 / SUP-877 review) Owner: platform t…"
Sources:
- review_rules :: review_rules.md

$ uv run python aegis.py review data/pr_1043_readme_typo.diff
Session: review-pr_1043_readme_typo-5dc17beb

Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers

VERDICT: OK

## incidents
VERDICT: OK
The proposed change is a minor grammatical correction in the README quick-start section. The provided context only references INC-2041 (Checkout API timeouts) and SUP-877, which relate to payment client retry logic, connection pool exhaustion, and the checkout-api service. These records are entirely unrelated to documentation updates. Since no applicable incident, ticket, or review rule from the recalled memory is triggered or violated by this documentation-only change, it poses no risk.

Evidence:
- chunk 1 of document text_9e49d56becf4c95f07228032dd3270c3 (data_id: f53c3196-91da-4630-9ff4-36bb6d08dcad, chunk_id: b72bb3d9-9079-5890-871d-50a553936790): "Source: incident_note.md Dataset: incidents # INC-2041: Checkout API timeouts (sample data) Date: 2026-12-02 Severity: SEV-2 Service: checkout-api Between 14:0…"
Sources:
- incidents :: incident_note.md

## tickets
VERDICT: OK
The proposed change is a minor grammatical correction in the README quick-start section. The provided context only references INC-2041 (Checkout API timeouts) and SUP-877, which relate to payment client retry logic, connection pool exhaustion, and the checkout-api service. These records are entirely unrelated to documentation updates. Since no applicable incident, ticket, or review rule from the recalled memory is triggered or violated by this documentation-only change, it poses no risk.

VERDICT: OK
The proposed change is a minor grammatical correction in the README quick-start section. The provided context only references SUP-877 and INC-2041, which relate to checkout timeout errors leading to duplicate customer charges and require idempotency keys in the payment client logic. These records are entirely unrelated to non-code documentation updates. Since no applicable incident, ticket, or review rule from the recalled memory is triggered or violated by this documentation-only change, it poses no risk.

Evidence:
- chunk 1 of document text_88b0142ae8702675f63b12cec48fd536 (data_id: 7b9856cf-bbf6-42ac-aeea-eefc5ac90c74, chunk_id: 9141be4b-d8fb-5f07-b907-288716b35a5a): "Source: support_ticket.md Dataset: tickets # SUP-877: Customer charged twice after checkout timeout (sample data) Opened: 2026-12-02 15:10 UTC Customer: Acme O…"
Sources:
- tickets :: support_ticket.md

## review_rules
VERDICT: OK
The proposed change is a minor grammatical correction in the README quick-start section. The provided context only references INC-2041 (Checkout API timeouts) and SUP-877, which relate to payment client retry logic, connection pool exhaustion, and the checkout-api service. These records are entirely unrelated to documentation updates. Since no applicable incident, ticket, or review rule from the recalled memory is triggered or violated by this documentation-only change, it poses no risk.

VERDICT: OK
The proposed change is a minor grammatical correction in the README quick-start section. The provided context only references SUP-877 and INC-2041, which relate to checkout timeout errors leading to duplicate customer charges and require idempotency keys in the payment client logic. These records are entirely unrelated to non-code documentation updates. Since no applicable incident, ticket, or review rule from the recalled memory is triggered or violated by this documentation-only change, it poses no risk.

VERDICT: OK
The proposed change is a minor grammatical correction in the README quick-start section. The provided context exclusively documents payment retry review rules (3-attempt cap, exponential backoff, circuit breakers, and mandatory idempotency keys), which are directly tied to incident INC-2041 and support ticket SUP-877. These records strictly govern backend payment client retry logic and checkout request handling. Since this PR only modifies non-code documentation and involves no payment requests, retry mechanisms, or gateway interactions, no applicable incident, ticket, or review rule from the recalled memory is triggered or violated. The change poses no risk.

Evidence:
- chunk 1 of document text_5ea9844127c7c5c2e9bd7064d5537624 (data_id: af7e8455-8846-44e0-a130-cf58f0b9401c, chunk_id: 6e151362-7187-5411-855a-1e4489154a0c): "Source: review_rules.md Dataset: review_rules # Payment retry review rules (sample data) Created: 2026-12-03 (post-INC-2041 / SUP-877 review) Owner: platform t…"
Sources:
- review_rules :: review_rules.md

$ uv run python aegis.py ask --datasets checkpoints Why did AegisGraph switch from one flat dataset to separate datasets, and which Entire checkpoint shows that decision?

Provider List: https://docs.litellm.ai/docs/providers


Provider List: https://docs.litellm.ai/docs/providers

[checkpoints]
AegisGraph switched because the single flat dataset lacked provenance, making it impossible to cite which specific source justified each claim or verdict. This decision is shown in the entire checkpoint: `01M9XY9XNHXBRQNS2VX0BENTPQ`.

Evidence:
- chunk 1 of document text_f6e02702be17c0240ec5044e04d0d9de (data_id: 1f8b188d-d001-4fb9-9e50-e2db26c12e54, chunk_id: 8dbce8d7-c7c7-5b7f-a58f-186ef835ea64): "Source: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md Dataset: checkpoints Entire checkpoint: 01M9XY9XNHXBRQNS2VX0BENTPQ Commit: 365c17e Refactor Aegis memory to is…"
Sources:
- checkpoints :: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md

```

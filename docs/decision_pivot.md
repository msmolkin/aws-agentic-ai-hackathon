# Decision pivot: flat baseline -> source-isolated, ontology-grounded memory

## What we tried (flat baseline)
- Stored all memory in one undifferentiated dataset (`aegis_flat`).
- Loaded incident and support-ticket markdown via `cognee.remember` with a `Source:` prefix in the text.
- Reviewed PR diffs by recalling from that single dataset and inferring a verdict from recalled text.

Evidence: `docs/flat_baseline_run.md` shows the baseline blocked PR #1042 correctly (it recalled INC-2041/SUP-877 context), but the CLI could not attribute where the memory came from (`Sources: (not identified in recall output)`).

## What we learned
- A correct BLOCK/OK verdict is not enough for review trust: reviewers need to know *which* source (incident, ticket, rule) justified it.
- A flat dataset mixes evidence types, so provenance is lost/ambiguous at recall time.
- Without explicit structure, "rules" are implicit in incident text rather than enforceable, reviewable policy.

## What changed
- **Source isolation:** each source is loaded into its own dataset: `incidents`, `tickets`, `review_rules` (`aegis.py load` maps files to datasets).
- **Ontology grounding:** added `ontology/aegis.owl` (small RDF/XML ontology) defining `Service`, `Incident`, `SupportTicket`, `Customer`, `ReviewRule`, `CodeChange` and properties (`causedBy`, `linkedIncident`, `governedBy`, `affectsService`, etc.). `load`/`teach` pass it to `cognee.remember` via `config={"ontology_config": {"ontology_resolver": RDFLibOntologyResolver(...), "ontology_mode": "annotate"}}`. If ontology loading fails, the CLI prints a one-line warning and continues without it.
- **Provenance in verdicts:** `review` recalls across all three datasets (`datasets=[...]`) with `include_references=True` and a per-review `session_id` (`review-<diff-stem>`). It prints `VERDICT`, the answer, and a `Sources:` list built from each result's `dataset_name` and evidence `document_name` from `metadata["evidence"]`.
- **Reviewer feedback loop:** new `teach "<correction>"` stores the correction into `review_rules` (with ontology config) then runs `cognee.improve(dataset="review_rules")` so feedback can influence future verdicts.
- **Kept:** `ask` (now queries across the isolated datasets with references) and clear one-line errors / non-zero exit codes.

## Before / after

### Before (flat baseline, no attributable sources)
From `docs/flat_baseline_run.md`:
```text
VERDICT: BLOCK
Recalled memory:
...recalled INC-2041 and SUP-877...
Sources:
- (not identified in recall output)
```

### After (isolated datasets + ontology + provenance)
Command run (separate process, after load):
```bash
uv run python aegis.py load
uv run python aegis.py review data/pr_1042_payment_retry.diff
```

Review output (captured):
```text
VERDICT: BLOCK
Based on the provided context and review rules, this PR diff appears to violate several established policies:

1. It increases MAX_RETRIES from 3 to 5, which exceeds the rule of capping retries at 3 attempts.
2. The change modifies the retry logic from exponential backoff to a linear retry pattern, violating the rule that payment retries must use exponential backoff with a 200 ms base.

Additionally, the PR description stating it "improves resilience against gateway errors" does not align with the rule that changes which violate these rules must be BLOCKed and linked to INC-2041.

Therefore, this change is risky and should be blocked according to the review rules. The related incidents (INC-2041) and support tickets (SUP-877) also suggest a history of issues with duplicate charges due to excessive retries, further supporting the need to block this PR as it violates important safety rules around payment retry handling.

Evidence:
- chunk 1 of document text_9e49d56becf4c95f07228032dd3270c3 (data_id: 81d3addb-6cbd-443e-8a1c-2759b8e241a7, chunk_id: b9fb939a-4504-5717-b9b0-5f50826da7d3): "Source: incident_note.md Dataset: incidents # INC-2041: Checkout API timeouts (sample data) Date: 2026-12-02 Severity: SEV-2 Service: checkout-api Between 14:0…"

Based on the provided context and review rules, this PR diff appears to violate several established policies:

1. It increases MAX_RETRIES from 3 to 5, which exceeds the rule of capping retries at 3 attempts.
2. The change modifies the retry logic from exponential backoff to a linear retry pattern, violating the rule that payment retries must use exponential backoff with a 200 ms base.

Additionally, the PR description stating it "improves resilience against gateway errors" does not align with the rule that changes which violate these rules must be BLOCKed and linked to INC-2041.

Therefore, this change is risky and should be blocked according to the review rules. The related incidents (INC-2041) and support tickets (SUP-877) also suggest a history of issues with duplicate charges due to excessive retries, further supporting the need to block this PR as it violates important safety rules around payment retry handling.

Evidence:
- chunk 1 of document text_5ea9844127c7c5c2e9bd7064d5537624 (data_id: 3a3c02ef-4c44-47f3-93db-c3b93023737c, chunk_id: 2e03e199-9896-57e3-a74b-1072a755a947): "Source: review_rules.md Dataset: review_rules # Payment retry review rules (sample data) Created: 2026-12-03 (post-INC-2041 / SUP-877 review) Owner: platform t…"

Based on the provided context, this PR diff appears to be related to the support ticket SUP-877, where a customer was charged twice after a checkout timeout. The incident linked to that ticket (INC-2041) involved a duplicate charge issue.

The change in the code - increasing MAX_RETRIES from 3 to 5 and modifying the retry logic - could potentially make it more likely for gateway errors to result in multiple charges being attempted, similar to the issue described in SUP-877. This suggests that the PR might introduce some risk of increased duplicate charges due to retries.

However, without more context about the specific rules governing payment retries and idempotency checks, it's difficult to say definitively whether this change violates any existing policies or introduces undue risk. More information would be needed from the review rules to make a fully informed assessment.

Evidence:
- chunk 1 of document text_88b0142ae8702675f63b12cec48fd536 (data_id: 7cb95c36-6377-4785-b936-d06b8e7064c9, chunk_id: 6fea2f6c-eada-5f72-ba81-e4c86804ce19): "Source: support_ticket.md Dataset: tickets # SUP-877: Customer charged twice after checkout timeout (sample data) Opened: 2026-12-02 15:10 UTC Customer: Acme O…"
Sources:
- incidents :: text_9e49d56becf4c95f07228032dd3270c3
- review_rules :: text_5ea9844127c7c5c2e9bd7064d5537624
- tickets :: text_88b0142ae8702675f63b12cec48fd536
```

Notes:
- The verdict is now grounded in **three isolated datasets** (incidents, review_rules, tickets) and the output lists each contributing dataset + evidence document name, so a reviewer can see provenance.
- The run used the local Ollama model configured in the repo (`hermes3:8b` / `nomic-embed-text`); cognee logged a non-fatal session-turn analysis timeout during recall, but the review completed and returned a sourced verdict.

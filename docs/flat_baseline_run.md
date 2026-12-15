# Flat baseline run (AegisGraph)

## Setup
- Memory dataset: `aegis_flat` (single flat dataset)
- Loaded sources: `data/incident_note.md`, `data/support_ticket.md` (each prefixed with `Source: <file name>` via `cognee.remember`)

## Command
```bash
uv run python aegis.py load
uv run python aegis.py review data/pr_1042_payment_retry.diff
```

## Review output
```text
VERDICT: BLOCK
Recalled memory:
Based on the provided context, the past incidents, tickets, or rules that relate to these retry and backoff changes are:

1. INC-2041: Checkout API timeouts - This incident from 2026 involved 18% of checkout requests timing out due to the payment client retrying failed calls to the Stripe gateway 5 times with no backoff, which exhausted the connection pool during a gateway slowdown.

2. SUP-877: Customer charged twice after checkout timeout - This support ticket from 2026 reports that a customer was charged twice on order 88120 because their first checkout attempt showed a timeout error and they retried. The issue was linked to incident INC-2041.

The changes in MAX_RETRIES and BACKOFF_BASE_MS values seem to be directly related to the findings and recommendations made during the investigation of these past incidents, specifically the excessive retries without backoff that led to the connection pool exhaustion and duplicate charges.
Sources:
- (not identified in recall output)
```

## Note (flat single-dataset memory)
- **Got right:** The flat memory recalled the relevant past incident (INC-2041) and linked ticket (SUP-877), and correctly connected the PR's retry/backoff changes to the known timeout/duplicate-charge failure mode. The verdict was BLOCK based on that recalled memory (not hard-coded diff rules).
- **Got wrong / weak:** The recall output did not surface explicit source file names in a parseable `Source:` form, so the CLI could not list which memory files it relied on (shows "(not identified in recall output)"). This is a limitation of the flat baseline's recall formatting/attribution, not of the underlying memory content.

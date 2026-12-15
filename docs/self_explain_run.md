# AegisGraph self-explain run

Captured stdout only (stderr redirected to `/dev/null`), ANSI codes stripped. Memory was already loaded; no reload.

## Ask (checkpoints only)

Command:
```bash
uv run python aegis.py ask --datasets checkpoints "Why did AegisGraph switch from one flat dataset to separate datasets, and which Entire checkpoint shows that decision?"
```

Output:
```text
[checkpoints]
AegisGraph switched from one flat dataset to separate datasets because the flat baseline could not provide provenance, i.e., it could not say which source each claim came from. This made reviewer verdicts untrustworthy. The entire checkpoint 01M9XY9XNHXBRQNS2VX0BENTPQ shows this decision and refactors memory to isolated datasets (incidents, tickets, review_rules) with ontology provenance.

The key reasons for the switch were:
1. Lack of provenance in flat baseline - could not specify source of each claim
2. Reviewer verdicts without provenance were untrustworthy
3. Refactor to source-isolated, ontology-grounded memory so every verdict cites its sources

This change was made in checkpoint 01M9XY9XNHXBRQNS2VX0BENTPQ and involved splitting memory into separate datasets for incidents, tickets, and review_rules, each loaded separately. A small Aegis OWL ontology was also added to ground entities/relations.

Evidence:
- chunk 1 of document text_f6e02702be17c0240ec5044e04d0d9de (data_id: e9f6d99e-295b-42ff-81db-f54eb631425d, chunk_id: fd78cb9d-54ab-5095-8891-dfa2d6acaaa4): "Source: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md Dataset: checkpoints Entire checkpoint: 01M9XY9XNHXBRQNS2VX0BENTPQ Commit: 365c17e Refactor Aegis memory to is…"
Sources:
- checkpoints :: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md
```

## Review (memory-backed)

Command:
```bash
uv run python aegis.py review data/pr_1042_payment_retry.diff
```

Output:
```text
VERDICT: BLOCK
Based on recalled memory, this PR is related to SUP-877 (customer charged twice after a checkout timeout) and INC-2041 (duplicate charge / retry storm).

The change increases MAX_RETRIES from 3 to 5 and replaces exponential backoff with linear backoff. This is risky because it can amplify duplicate-charge retries. It violates review rules: retries must be capped at 3 and must use exponential backoff with a 200 ms base. Per policy, changes that violate these rules must be BLOCKed and linked to INC-2041/SUP-877.
Sources:
- incidents :: incident_note.md
- review_rules :: review_rules.md
- tickets :: support_ticket.md
```

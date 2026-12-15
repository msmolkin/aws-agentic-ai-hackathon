Entire checkpoint: 01M9XY9XNHXBRQNS2VX0BENTPQ
Commit: 365c17e Refactor Aegis memory to isolated datasets with ontology provenance

## Intent

The flat baseline in `aegis.py` works (it BLOCKs the risky retry PR) but, as `docs/flat_baseline_run.md` records, it cannot say which source each claim came from, because everything sits in one undifferentiated dataset. A reviewer verdict without provenance is not trustworthy. Refactor to source-isolated, ontology-grounded memory so every verdict cites its sources.

## Files (4)

- `aegis.py`
- `data/review_rules.md`
- `docs/decision_pivot.md`
- `ontology/aegis.owl`

## Decision
- Tried: one flat dataset (`aegis_flat`) holding all incidents and tickets together.
- Learned: the reviewer could block risky changes, but verdicts could not cite which source justified them, so provenance was missing.
- Changed: split memory into isolated `incidents`, `tickets`, and `review_rules` datasets, each loaded separately.
- Added a small Aegis OWL ontology and passed it to `remember()` (annotate mode, safe fallback) to ground entities/relations.
- Review now recalls across datasets with references and reports dataset + evidence document names as sources.

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from aegis import (
    DATA_DIR,
    DOCS_DIR,
    _combine_review_verdicts,
    _dataset_for_file,
    _safe_data_file,
    _source_label,
    _source_name_from_text,
    _verdict_from_dataset_answers,
    _verdict_from_text,
    graph,
    review,
)


def test_dataset_mapping_known_files():
    assert _dataset_for_file(pathlib.Path("data/incident_note.md")) == "incidents"
    assert _dataset_for_file(pathlib.Path("data/support_ticket.md")) == "tickets"
    assert _dataset_for_file(pathlib.Path("data/review_rules.md")) == "review_rules"


def test_dataset_mapping_checkpoint_files():
    assert _dataset_for_file(pathlib.Path("data/checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md")) == "checkpoints"
    assert _dataset_for_file(pathlib.Path("checkpoint_abc.md")) == "checkpoints"


def test_dataset_mapping_unknown_defaults_to_review_rules():
    assert _dataset_for_file(pathlib.Path("data/random_note.md")) == "review_rules"


def test_source_name_from_text_prefers_source_line():
    text = "Source: incident_note.md\nDataset: incidents\n\n# INC-2041"
    assert _source_name_from_text(text) == "incident_note.md"


def test_source_name_from_text_fallback_markdown_name():
    assert _source_name_from_text("see checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md for details") == "checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md"


def test_source_name_from_text_none_when_missing():
    assert _source_name_from_text("") is None
    assert _source_name_from_text("no source here") is None


def test_source_label_uses_readable_name():
    assert _source_label("incidents", "text_abc123", "Source: incident_note.md\n...") == "incidents :: incident_note.md"


def test_source_label_falls_back_to_doc_name():
    assert _source_label("tickets", "text_abc123", "no source line") == "tickets :: text_abc123"


def test_source_label_no_evidence():
    assert _source_label("review_rules", None, None) == "review_rules :: (no document evidence)"


def test_source_label_from_realistic_evidence_dict():
    # Realistic evidence entry as stored in cognee recall result metadata
    evidence = {
        "document_name": "text_7f3a9c2b1d4e",
        "text": "Source: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md\nDataset: checkpoints\n\n# Checkpoint 01M9XY9XNHXBRQNS2VX0BENTPQ\nDecision: split flat dataset into isolated datasets.",
    }
    label = _source_label("checkpoints", evidence.get("document_name"), evidence.get("text"))
    assert label == "checkpoints :: checkpoint_01M9XY9XNHXBRQNS2VX0BENTPQ.md"


def test_verdict_from_text_parses_explicit_ok():
    # Honest case: answer mentions incidents in text but explicit verdict is OK.
    assert _verdict_from_text("VERDICT: OK\nLooks good, no related incidents found.") == "OK"


def test_verdict_from_text_parses_explicit_block():
    assert _verdict_from_text("VERDICT: BLOCK\nRelated to INC-2041 duplicate charge risk.") == "BLOCK"


def test_verdict_from_text_missing_verdict_is_review():
    assert _verdict_from_text("Looks good, no related issues found.") == "REVIEW"
    assert _verdict_from_text("") == "REVIEW"


def test_verdict_from_dataset_answers_block_wins_within_dataset():
    answers = ["VERDICT: OK\nfine", "VERDICT: BLOCK\nbad"]
    assert _verdict_from_dataset_answers(answers) == "BLOCK"


def test_verdict_from_dataset_answers_none_when_missing():
    assert _verdict_from_dataset_answers(["no verdict line"]) is None
    assert _verdict_from_dataset_answers([]) is None


def test_combine_review_verdicts_rules_block_decides():
    # review_rules has explicit BLOCK; incidents/tickets noise must not override.
    dataset_answers = {
        "incidents": ["VERDICT: OK\nno related incident"],
        "tickets": ["VERDICT: OK\nno related ticket"],
        "review_rules": ["VERDICT: BLOCK\nviolates INC-2041 retry cap"],
    }
    assert _combine_review_verdicts(dataset_answers) == "BLOCK"


def test_combine_review_verdicts_rules_ok_decides_over_hallucinated_block():
    # The reported bug: a single hallucinated BLOCK from incidents/tickets must not
    # flip a README-typo review when review_rules says OK.
    dataset_answers = {
        "incidents": ["VERDICT: BLOCK\nhallucinated payment issue"],
        "tickets": ["VERDICT: OK\nno related ticket"],
        "review_rules": ["VERDICT: OK\nNo applicable rule violated."],
    }
    assert _combine_review_verdicts(dataset_answers) == "OK"


def test_combine_review_verdicts_fallback_two_blocks_needed():
    # No explicit rules verdict: one BLOCK is not enough.
    dataset_answers = {
        "incidents": ["VERDICT: BLOCK\nmaybe related"],
        "tickets": ["VERDICT: OK\nnope"],
        "review_rules": ["No verdict line here."],
    }
    assert _combine_review_verdicts(dataset_answers) == "REVIEW"


def test_combine_review_verdicts_fallback_two_blocks_block():
    dataset_answers = {
        "incidents": ["VERDICT: BLOCK\nrelated"],
        "tickets": ["VERDICT: BLOCK\nrelated"],
        "review_rules": ["No verdict line here."],
    }
    assert _combine_review_verdicts(dataset_answers) == "BLOCK"


def test_combine_review_verdicts_fallback_two_ok():
    dataset_answers = {
        "incidents": ["VERDICT: OK\nno"],
        "tickets": ["VERDICT: OK\nno"],
        "review_rules": ["No verdict line here."],
    }
    assert _combine_review_verdicts(dataset_answers) == "OK"


def test_combine_review_verdicts_missing_everything_is_review():
    dataset_answers = {
        "incidents": ["no verdict"],
        "tickets": [],
        "review_rules": ["still no verdict"],
    }
    assert _combine_review_verdicts(dataset_answers) == "REVIEW"
import re

_DIFF_RE = re.compile(r"^[A-Za-z0-9._-]+\.diff$")
_HTML_RE = re.compile(r"^[A-Za-z0-9._-]+\.html$")


def test_safe_data_file_accepts_repo_data_basename():
    resolved = _safe_data_file(
        "pr_1042_payment_retry.diff",
        pattern=_DIFF_RE,
        allowed_dir=DATA_DIR,
        label="diff file",
        example="data/pr_1042_payment_retry.diff",
    )
    assert resolved == DATA_DIR / "pr_1042_payment_retry.diff"


def test_safe_data_file_accepts_existing_data_path_usage():
    # Existing documented usage passes a path; only the basename is used.
    resolved = _safe_data_file(
        "data/pr_1042_payment_retry.diff",
        pattern=_DIFF_RE,
        allowed_dir=DATA_DIR,
        label="diff file",
        example="data/pr_1042_payment_retry.diff",
    )
    assert resolved == DATA_DIR / "pr_1042_payment_retry.diff"


def test_safe_data_file_neutralizes_traversal_by_using_basename():
    # os.path.basename("../x.diff") == "x.diff" which is a valid plain name.
    # Traversal is neutralized by taking the basename and resolving under DATA_DIR.
    resolved = _safe_data_file(
        "../x.diff",
        pattern=__import__("re").compile(r"^[A-Za-z0-9._-]+\.diff$"),
        allowed_dir=DATA_DIR,
        label="diff file",
        example="data/pr_1042_payment_retry.diff",
    )
    assert resolved == DATA_DIR / "x.diff"


def test_safe_data_file_rejects_wrong_extension():
    with pytest.raises(SystemExit) as exc:
        _safe_data_file(
            "pr_1042_payment_retry.md",
            pattern=__import__("re").compile(r"^[A-Za-z0-9._-]+\.diff$"),
            allowed_dir=DATA_DIR,
            label="diff file",
            example="data/pr_1042_payment_retry.diff",
        )
    assert exc.value.code == 1


def test_safe_data_file_rejects_absolute_path_with_bad_extension():
    with pytest.raises(SystemExit) as exc:
        _safe_data_file(
            "/etc/passwd",
            pattern=__import__("re").compile(r"^[A-Za-z0-9._-]+\.diff$"),
            allowed_dir=DATA_DIR,
            label="diff file",
            example="data/pr_1042_payment_retry.diff",
        )
    assert exc.value.code == 1


def test_safe_data_file_rejects_graph_name_with_traversal_segments():
    # basename of "../outside.html" is outside.html which is a valid name; accepted as
    # docs/outside.html (safe). A name with a slash inside the basename is impossible from
    # os.path.basename, so we reject names containing disallowed chars/extensions instead.
    with pytest.raises(SystemExit) as exc:
        _safe_data_file(
            "../outside.txt",
            pattern=__import__("re").compile(r"^[A-Za-z0-9._-]+\.html$"),
            allowed_dir=DOCS_DIR,
            label="graph output",
            example="docs/memory_graph.html",
        )
    assert exc.value.code == 1


def test_review_rejects_wrong_extension():
    import asyncio

    with pytest.raises(SystemExit) as exc:
        asyncio.run(review("review_rules.md"))
    assert exc.value.code == 1


def test_review_rejects_missing_file_in_data():
    import asyncio

    with pytest.raises(SystemExit) as exc:
        asyncio.run(review("no_such_file.diff"))
    assert exc.value.code == 1


def test_graph_rejects_wrong_extension():
    import asyncio

    with pytest.raises(SystemExit) as exc:
        asyncio.run(graph("memory_graph.txt"))
    assert exc.value.code == 1

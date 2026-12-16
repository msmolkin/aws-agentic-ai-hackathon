import os
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from aegis import (
    REPO_ROOT,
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


# --- sandbox wrapper tests (no network) ---

from aegis import _fixture_diff_targets, _format_sandbox_output, _run_sandbox_check


class _FakeResult:
    def __init__(self, exit_code=0, stdout="", stderr=""):
        self.exit_code = exit_code
        self.stdout = stdout
        self.stderr = stderr


class _FakeFiles:
    def __init__(self):
        self.written = {}

    def write(self, path, content):
        self.written[path] = content


class _FakeCommands:
    def __init__(self, responses):
        # responses: list of response objects or exceptions to raise in order
        self.responses = list(responses)
        self.calls = []

    def run(self, cmd, timeout=None):
        self.calls.append({"cmd": cmd, "timeout": timeout})
        if not self.responses:
            return _FakeResult(exit_code=0, stdout="", stderr="")
        resp = self.responses.pop(0)
        if isinstance(resp, Exception):
            raise resp
        return resp


class _FakeSandbox:
    created = []
    killed = []

    def __init__(self, commands, files=None):
        self.commands = commands
        self.files = files or _FakeFiles()
        self._killed = False

    @classmethod
    def create(cls, timeout=None, api_key=None):
        cls.created.append({"timeout": timeout, "api_key": api_key})
        return cls._last_instance

    def kill(self):
        self._killed = True
        self.killed.append(True)


class _FakeCommandExitException(Exception):
    def __init__(self, exit_code=1, stdout="", stderr=""):
        super().__init__(f"command exited {exit_code}")
        self.exit_code = exit_code
        self.stdout = stdout
        self.stderr = stderr


def _install_fake_novita(monkeypatch, fake_sandbox, exc_class=_FakeCommandExitException):
    import types, sys

    mod = types.ModuleType("novita_sandbox")
    mod.Sandbox = fake_sandbox
    mod.CommandExitException = exc_class
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)
    return mod


def _payment_diff_text():
    return (DATA_DIR / "pr_1042_payment_retry.diff").read_text(encoding="utf-8")


def _typo_diff_text():
    return (DATA_DIR / "pr_1043_readme_typo.diff").read_text(encoding="utf-8")


def test_fixture_diff_targets_matches_payment_fixture():
    targets = _fixture_diff_targets(_payment_diff_text())
    names = [p.name for p in targets]
    assert "payment_client.py" in names
    # only files that exist as fixtures should be returned
    assert all(p.parent == (REPO_ROOT / "fixtures" / "checkout-api") for p in targets)


def test_fixture_diff_targets_skips_non_fixture_diff():
    targets = _fixture_diff_targets(_typo_diff_text())
    assert targets == []


def test_format_sandbox_output_tails_lines():
    out = _format_sandbox_output("a\nb\nc\n", "err1\nerr2\n", max_lines=2)
    assert "stdout (last 2 line(s)):" in out
    assert "b" in out
    assert "c" in out
    assert "a\nb\nc" not in out
    assert "stderr (last 2 line(s)):" in out


def test_run_sandbox_check_skips_when_no_key(monkeypatch):
    monkeypatch.delenv("NOVITA_API_KEY", raising=False)
    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    assert res["status"] == "skipped"
    assert "NOVITA_API_KEY" in res["message"]
    assert "skipped" in res["message"].lower()


def test_run_sandbox_check_skips_non_fixture_diff(monkeypatch):
    monkeypatch.setenv("NOVITA_API_KEY", "dummy")  # should not be used
    # Even with a key present, non-fixture diffs must skip before any sandbox call.
    res = _run_sandbox_check(DATA_DIR / "pr_1043_readme_typo.diff", _typo_diff_text())
    assert res["status"] == "skipped"
    assert "does not touch a fixtures/checkout-api file" in res["message"]


def test_run_sandbox_check_pass(monkeypatch):
    monkeypatch.setenv("NOVITA_API_KEY", "test-key")
    _FakeSandbox.created = []
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
        _FakeResult(0, "", ""),  # mkdir
        _FakeResult(0, "", ""),  # git apply --check && git apply
        _FakeResult(0, "installed", ""),  # pip install
        _FakeResult(0, "1 passed in 0.05s\n", ""),  # pytest
    ])
    fake = _FakeSandbox(fake_commands)
    _FakeSandbox._last_instance = fake
    _install_fake_novita(monkeypatch, _FakeSandbox)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())

    assert res["status"] == "pass"
    assert res["exit_code"] == 0
    assert "exit 0" in res["message"].lower()
    assert "1 passed" in res["output"]
    # key was passed to create but never printed; we only assert it was used
    assert _FakeSandbox.created == [{"timeout": 300, "api_key": "test-key"}]
    # files uploaded (fixture files + diff). Fixtures go under checkout-api/ to match diff paths.
    assert "/tmp/aegis/checkout-api/payment_client.py" in fake.files.written
    assert "/tmp/aegis/checkout-api/test_payment_client.py" in fake.files.written
    assert "/tmp/aegis/pr.diff" in fake.files.written
    # three command phases after mkdir: apply, pip install, pytest
    cmds = [c["cmd"] for c in fake.commands.calls]
    assert any("git apply --check pr.diff && git apply pr.diff" in c for c in cmds)
    assert any("python3 -m pip install -q pytest requests" in c for c in cmds)
    assert any("python3 -m pytest -q" in c for c in cmds)
    # sandbox cleaned up
    assert _FakeSandbox.killed == [True]


def test_run_sandbox_check_pytest_fail_is_evidence(monkeypatch):
    monkeypatch.setenv("NOVITA_API_KEY", "test-key")
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
        _FakeResult(0, "", ""),  # mkdir
        _FakeResult(0, "", ""),  # apply
        _FakeResult(0, "", ""),  # pip install
        _FakeCommandExitException(exit_code=1, stdout="FAILED test_payment_client.py::test_charge_gateway_retries_with_backoff\n1 failed\n", stderr=""),
    ])
    fake = _FakeSandbox(fake_commands)
    _FakeSandbox._last_instance = fake
    _install_fake_novita(monkeypatch, _FakeSandbox)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())

    assert res["status"] == "fail"
    assert res["exit_code"] == 1
    assert "evidence against the pr" in res["message"].lower()
    assert "1 failed" in res["output"]
    assert _FakeSandbox.killed == [True]


def test_run_sandbox_check_setup_failure_no_evidence(monkeypatch):
    monkeypatch.setenv("NOVITA_API_KEY", "test-key")
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
        _FakeResult(0, "", ""),  # mkdir
        _FakeCommandExitException(exit_code=1, stdout="", stderr="patch does not apply"),  # apply fails
    ])
    fake = _FakeSandbox(fake_commands)
    _FakeSandbox._last_instance = fake
    _install_fake_novita(monkeypatch, _FakeSandbox)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())

    assert res["status"] == "error"
    assert "setup failed" in res["message"].lower()
    assert "no evidence" in res["message"].lower()
    assert "patch does not apply" in (res.get("output") or "")
    # pip/pytest must not have run
    cmds = [c["cmd"] for c in fake.commands.calls]
    assert not any("pip install" in c for c in cmds)
    assert not any("pytest -q" in c for c in cmds)
    assert _FakeSandbox.killed == [True]


def test_run_sandbox_check_pytest_error_exit_is_no_evidence(monkeypatch):
    monkeypatch.setenv("NOVITA_API_KEY", "test-key")
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
        _FakeResult(0, "", ""),  # mkdir
        _FakeResult(0, "", ""),  # apply
        _FakeResult(0, "", ""),  # pip install
        _FakeCommandExitException(exit_code=2, stdout="", stderr="Interrupted"),
    ])
    fake = _FakeSandbox(fake_commands)
    _FakeSandbox._last_instance = fake
    _install_fake_novita(monkeypatch, _FakeSandbox)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())

    assert res["status"] == "error"
    assert res["exit_code"] == 2
    assert "no evidence" in res["message"].lower()
    assert _FakeSandbox.killed == [True]


def test_run_sandbox_check_create_402_reports_once(monkeypatch):
    monkeypatch.setenv("NOVITA_API_KEY", "test-key")
    _FakeSandbox.killed = []

    class _FakeSandbox402:
        @classmethod
        def create(cls, timeout=None, api_key=None):
            raise Exception("SandboxException: 402: insufficient balance")

    _install_fake_novita(monkeypatch, _FakeSandbox402)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())

    assert res["status"] == "error"
    assert "402" in res["message"]
    assert "insufficient" in res["message"].lower()
    # no retry / no kill because sandbox was never created
    assert _FakeSandbox.killed == []


def test_run_sandbox_check_no_key_does_not_import_or_create(monkeypatch):
    monkeypatch.delenv("NOVITA_API_KEY", raising=False)
    import sys, types

    # Make novita_sandbox import explode if called.
    mod = types.ModuleType("novita_sandbox")
    def _boom(*a, **k):
        raise AssertionError("sandbox should not be created without key")
    mod.Sandbox = type("S", (), {"create": staticmethod(_boom)})
    mod.CommandExitException = Exception
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    assert res["status"] == "skipped"
    assert "NOVITA_API_KEY" in res["message"]


def test_review_without_sandbox_flag_makes_no_sandbox_call(monkeypatch):
    # Ensure the CLI dispatch does not invoke sandbox when --sandbox is absent.
    import aegis as aegis_mod

    called = {}
    async def fake_review(diff, sandbox=False):
        called["diff"] = diff
        called["sandbox"] = sandbox
    monkeypatch.setattr(aegis_mod, "review", fake_review)
    monkeypatch.setattr(sys, "argv", ["aegis.py", "review", "data/pr_1042_payment_retry.diff"])

    aegis_mod.main()

    assert called["diff"] == "data/pr_1042_payment_retry.diff"
    assert called["sandbox"] is False


def test_review_with_sandbox_flag_passes_sandbox_true(monkeypatch):
    import aegis as aegis_mod

    called = {}
    async def fake_review(diff, sandbox=False):
        called["diff"] = diff
        called["sandbox"] = sandbox
    monkeypatch.setattr(aegis_mod, "review", fake_review)
    monkeypatch.setattr(sys, "argv", ["aegis.py", "review", "data/pr_1042_payment_retry.diff", "--sandbox"])

    aegis_mod.main()

    assert called["diff"] == "data/pr_1042_payment_retry.diff"
    assert called["sandbox"] is True


def test_run_sandbox_check_missing_fixture_file_is_error(monkeypatch, tmp_path):
    # If a fixture file is missing, report setup error (no sandbox call).
    monkeypatch.setenv("NOVITA_API_KEY", "test-key")
    import aegis as aegis_mod

    fake_fixture_dir = tmp_path / "fixtures" / "checkout-api"
    fake_fixture_dir.mkdir(parents=True)
    # only create one of the two required files
    (fake_fixture_dir / "payment_client.py").write_text("x", encoding="utf-8")
    monkeypatch.setattr(aegis_mod, "REPO_ROOT", tmp_path)

    # prevent any real sandbox import usage
    import sys, types
    mod = types.ModuleType("novita_sandbox")
    mod.Sandbox = type("S", (), {"create": staticmethod(lambda **k: (_ for _ in ()).throw(AssertionError("should not create")))})
    mod.CommandExitException = Exception
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)

    # diff targets will be empty because fixture files don't exist at fake root; so craft a target-aware case
    # by pointing targets to existing names: use real diff but our fixture dir lacks test file
    # _fixture_diff_targets will look under REPO_ROOT/fixtures/checkout-api; we have payment_client.py only
    res = aegis_mod._run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    assert res["status"] == "error"
    assert "missing fixture" in res["message"].lower()


@pytest.mark.skipif(not os.environ.get("NOVITA_API_KEY") or not os.environ.get("AEGIS_RUN_LIVE_SANDBOX"), reason="live Novita sandbox test disabled")
def test_live_sandbox_payment_retry_diff_fails():
    # Opt-in live test. Requires NOVITA_API_KEY and AEGIS_RUN_LIVE_SANDBOX=1.
    # Not run in CI/offline default runs.
    diff_path = DATA_DIR / "pr_1042_payment_retry.diff"
    diff_text = diff_path.read_text(encoding="utf-8")
    res = _run_sandbox_check(diff_path, diff_text)
    assert res["status"] == "fail"
    assert res["exit_code"] == 1

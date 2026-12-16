import os
import pathlib
import sys
import types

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

import asyncio
import shutil
import subprocess

from aegis import _format_sandbox_output, _print_sandbox_result, _run_sandbox_check, _sandbox_diff_paths


@pytest.fixture(autouse=True)
def _no_real_novita_sandbox(monkeypatch):
    """Prevent any sandbox test from reaching the real SDK/network."""
    mod = types.ModuleType("novita_sandbox")

    class _Sandbox:
        @staticmethod
        def create(*args, **kwargs):
            raise AssertionError("real novita_sandbox.Sandbox.create must not be called in tests")

    class _CommandExitException(Exception):
        def __init__(self, exit_code=1, stdout="", stderr=""):
            super().__init__(f"command exited {exit_code}")
            self.exit_code = exit_code
            self.stdout = stdout
            self.stderr = stderr

    mod.Sandbox = _Sandbox
    mod.CommandExitException = _CommandExitException
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)
    return mod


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
    mod = types.ModuleType("novita_sandbox")
    mod.Sandbox = fake_sandbox
    mod.CommandExitException = exc_class
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)
    return mod


def _payment_diff_text():
    return (DATA_DIR / "pr_1042_payment_retry.diff").read_text(encoding="utf-8")


def _typo_diff_text():
    return (DATA_DIR / "pr_1043_readme_typo.diff").read_text(encoding="utf-8")


def test_sandbox_diff_paths_collects_git_and_file_headers():
    diff = """diff --git a/checkout-api/payment_client.py b/checkout-api/payment_client.py
--- a/checkout-api/payment_client.py
+++ b/checkout-api/payment_client.py
@@ -1 +1 @@
-x
+y
"""
    assert _sandbox_diff_paths(diff) == ["checkout-api/payment_client.py"]


def test_sandbox_diff_selection_payment_only_selects(monkeypatch):
    assert _sandbox_diff_paths(_payment_diff_text()) == ["checkout-api/payment_client.py"]
    # eligible diff reaches the "no key" check (i.e. not skipped by diff selection)
    monkeypatch.delenv("NOVITA_API_KEY", raising=False)
    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    assert res["status"] == "skipped"
    assert res["message"] == "Skipped sandbox: NOVITA_API_KEY is not set (set it to run --sandbox)."


def test_sandbox_diff_selection_skips_unrelated_and_other_paths(monkeypatch):
    monkeypatch.setenv("NOVITA_API_KEY", "k")
    # README typo: does not touch target
    res = _run_sandbox_check(DATA_DIR / "pr_1043_readme_typo.diff", _typo_diff_text())
    assert res["status"] == "skipped"
    assert "does not touch" in res["message"]

    # same basename but different dir
    other_dir = """diff --git a/billing/payment_client.py b/billing/payment_client.py
--- a/billing/payment_client.py
+++ b/billing/payment_client.py
@@ -1 +1 @@
-a
+b
"""
    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", other_dir)
    assert res["status"] == "skipped"
    assert "does not touch" in res["message"]

    # touches target plus test file
    plus_test = _payment_diff_text() + """
diff --git a/checkout-api/test_payment_client.py b/checkout-api/test_payment_client.py
--- a/checkout-api/test_payment_client.py
+++ b/checkout-api/test_payment_client.py
@@ -1 +1 @@
-a
+b
"""
    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", plus_test)
    assert res["status"] == "skipped"
    assert "only tests diffs that change checkout-api/payment_client.py alone" in res["message"]

    # touches target plus new conftest
    plus_conf = _payment_diff_text() + """
diff --git a/conftest.py b/conftest.py
new file mode 100644
--- /dev/null
+++ b/conftest.py
@@ -0,0 +1 @@
+pass
"""
    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", plus_conf)
    assert res["status"] == "skipped"
    assert "only tests diffs that change checkout-api/payment_client.py alone" in res["message"]


def test_format_sandbox_output_tails_lines_and_sanitizes():
    out = _format_sandbox_output("".join(f"line{i}\n" for i in range(1, 41)), "err\x1b[2J\n", max_lines=30)
    # keeps exactly last 30 lines
    assert "stdout (last 30 line(s)):" in out
    assert "line10" not in out
    assert "line11" in out
    assert "line40" in out
    # escapes control chars
    assert "\\x1b[2J" in out
    assert "\x1b" not in out
    # long line cut
    long = "x" * 1000
    out2 = _format_sandbox_output(long + "\n", "", max_lines=30)
    # find the content line
    content_lines = [l for l in out2.splitlines() if l.startswith("xxx")]
    assert len(content_lines) == 1
    assert content_lines[0].endswith("...")
    assert len(content_lines[0]) == 303  # 300 + '...'


def test_print_sandbox_result_includes_heading_message_exit_and_output(capsys):
    _print_sandbox_result({"status": "fail", "message": "Sandbox pytest failed (exit 1). Evidence against the PR.", "exit_code": 1, "output": "stdout (last 1 line(s)):\n1 failed"})
    out = capsys.readouterr().out
    assert "## sandbox" in out
    assert "Sandbox pytest failed (exit 1). Evidence against the PR." in out
    assert "Exit code: 1" in out
    assert "1 failed" in out


def test_run_sandbox_check_skips_when_no_key_and_never_creates(monkeypatch):
    sentinel = "SENTINEL-KEY"
    monkeypatch.setenv("LLM_API_KEY", sentinel)
    monkeypatch.delenv("NOVITA_API_KEY", raising=False)
    calls = {"create": 0}

    class _Sandbox:
        @staticmethod
        def create(*args, **kwargs):
            calls["create"] += 1
            raise AssertionError("should not create")

    mod = types.ModuleType("novita_sandbox")
    mod.Sandbox = _Sandbox
    mod.CommandExitException = _FakeCommandExitException
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    assert res["status"] == "skipped"
    assert "NOVITA_API_KEY" in res["message"]
    assert calls["create"] == 0


def test_run_sandbox_check_pass(monkeypatch, capsys):
    secret = "SECRET-NOVITA-KEY"
    monkeypatch.setenv("NOVITA_API_KEY", secret)
    _FakeSandbox.created = []
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
        _FakeResult(0, "", ""),  # git apply --check && git apply
        _FakeResult(0, "installed", ""),  # pip install
        _FakeResult(0, "1 passed in 0.05s\n", ""),  # pytest
    ])
    fake = _FakeSandbox(fake_commands)
    _FakeSandbox._last_instance = fake
    _install_fake_novita(monkeypatch, _FakeSandbox)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    _print_sandbox_result(res)
    printed = capsys.readouterr().out

    assert res["status"] == "pass"
    assert res["exit_code"] == 0
    assert "exit 0" in res["message"].lower()
    # key was passed to create but never printed
    assert _FakeSandbox.created == [{"timeout": 300, "api_key": secret}]
    assert secret not in repr(res)
    assert secret not in printed
    # files uploaded (fixture files + diff). Fixtures go under checkout-api/.
    assert "/tmp/aegis/checkout-api/payment_client.py" in fake.files.written
    assert "/tmp/aegis/checkout-api/test_payment_client.py" in fake.files.written
    assert "/tmp/aegis/pr.diff" in fake.files.written
    assert fake.files.written["/tmp/aegis/checkout-api/payment_client.py"] == (REPO_ROOT / "fixtures/checkout-api/payment_client.py").read_text(encoding="utf-8")
    assert fake.files.written["/tmp/aegis/checkout-api/test_payment_client.py"] == (REPO_ROOT / "fixtures/checkout-api/test_payment_client.py").read_text(encoding="utf-8")
    assert fake.files.written["/tmp/aegis/pr.diff"] == _payment_diff_text()
    # exactly three command phases: apply, pip install, pytest (no mkdir)
    cmds = [c["cmd"] for c in fake.commands.calls]
    assert len(cmds) == 3
    assert "mkdir" not in " ".join(cmds)
    assert cmds[0] == "cd /tmp/aegis && git apply --check pr.diff && git apply pr.diff"
    assert cmds[1] == "python3 -m pip install -q pytest requests"
    assert cmds[2] == "cd /tmp/aegis && python3 -m pytest -q"
    assert all(c["timeout"] == 180 for c in fake.commands.calls)
    # sandbox cleaned up
    assert _FakeSandbox.killed == [True]


def test_run_sandbox_check_pytest_fail_is_evidence(monkeypatch, capsys):
    secret = "SECRET-NOVITA-KEY"
    monkeypatch.setenv("NOVITA_API_KEY", secret)
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
        _FakeResult(0, "", ""),  # apply
        _FakeResult(0, "", ""),  # pip install
        _FakeCommandExitException(exit_code=1, stdout="FAILED test_payment_client.py::test_charge_gateway_retries_with_backoff\n1 failed\n", stderr=""),
    ])
    fake = _FakeSandbox(fake_commands)
    _FakeSandbox._last_instance = fake
    _install_fake_novita(monkeypatch, _FakeSandbox)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    _print_sandbox_result(res)
    printed = capsys.readouterr().out

    assert res["status"] == "fail"
    assert res["exit_code"] == 1
    assert "evidence against the pr" in res["message"].lower()
    assert "1 failed" in res["output"]
    assert secret not in repr(res)
    assert secret not in printed
    assert _FakeSandbox.killed == [True]


def test_run_sandbox_check_pytest_timeout_exception_is_error(monkeypatch, capsys):
    secret = "SECRET-NOVITA-KEY"
    monkeypatch.setenv("NOVITA_API_KEY", secret)
    _FakeSandbox.killed = []

    class TimeoutException(Exception):
        pass

    fake_commands = _FakeCommands([
        _FakeResult(0, "", ""),  # apply
        _FakeResult(0, "", ""),  # pip install
        TimeoutException("deadline exceeded"),  # pytest hangs / times out
    ])
    fake = _FakeSandbox(fake_commands)
    _FakeSandbox._last_instance = fake
    _install_fake_novita(monkeypatch, _FakeSandbox)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    _print_sandbox_result(res)
    printed = capsys.readouterr().out

    assert res["status"] == "error"
    assert res["message"] == "Sandbox pytest did not complete (TimeoutException). No evidence."
    assert "exit_code" not in res
    assert secret not in repr(res)
    assert secret not in printed
    assert _FakeSandbox.killed == [True]


def test_run_sandbox_check_setup_failure_no_evidence(monkeypatch):
    secret = "SECRET-NOVITA-KEY"
    monkeypatch.setenv("NOVITA_API_KEY", secret)
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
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
    assert len(cmds) == 1
    assert not any("pip install" in c for c in cmds)
    assert not any("pytest -q" in c for c in cmds)
    assert secret not in repr(res)
    assert _FakeSandbox.killed == [True]


def test_run_sandbox_check_pytest_error_exit_is_no_evidence(monkeypatch):
    monkeypatch.setenv("NOVITA_API_KEY", "test-key")
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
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


def test_run_sandbox_check_create_402_reports_once(monkeypatch, capsys):
    secret = "SECRET-NOVITA-KEY"
    monkeypatch.setenv("NOVITA_API_KEY", secret)
    _FakeSandbox.created = []
    _FakeSandbox.killed = []

    class _FakeSandbox402:
        @classmethod
        def create(cls, timeout=None, api_key=None):
            _FakeSandbox.created.append({"timeout": timeout, "api_key": api_key})
            raise Exception(f"SandboxException: 402: insufficient balance for {api_key}")

    _install_fake_novita(monkeypatch, _FakeSandbox402)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    _print_sandbox_result(res)
    printed = capsys.readouterr().out

    assert res["status"] == "error"
    assert res["message"] == "Sandbox unavailable: insufficient Novita balance (402)."
    assert len(_FakeSandbox.created) == 1
    assert _FakeSandbox.killed == []
    assert secret not in repr(res)
    assert secret not in printed


def test_run_sandbox_check_sdk_exception_text_never_leaks_key(monkeypatch, capsys):
    secret = "SECRET-NOVITA-KEY"
    monkeypatch.setenv("NOVITA_API_KEY", secret)
    _FakeSandbox.killed = []
    fake_commands = _FakeCommands([
        Exception(f"boom with {secret}"),
    ])
    fake = _FakeSandbox(fake_commands)
    _FakeSandbox._last_instance = fake
    _install_fake_novita(monkeypatch, _FakeSandbox)

    res = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    _print_sandbox_result(res)
    printed = capsys.readouterr().out

    assert res["status"] == "error"
    assert secret not in repr(res)
    assert secret not in printed
    assert "Exception" in res["message"]
    assert _FakeSandbox.killed == [True]


def test_review_without_sandbox_flag_makes_no_sandbox_call(monkeypatch, capsys):
    # Ensure the real review() path does not invoke sandbox when sandbox=False.
    import aegis as aegis_mod

    calls = {"n": 0}

    def fake_run_sandbox_check(*args, **kwargs):
        calls["n"] += 1
        return {"status": "pass", "message": "should not run"}

    async def fake_recall(question, datasets, include_references=True, session_id=None, system_prompt=None):
        return [{"text": "VERDICT: OK\nNo issues.", "dataset_name": datasets[0], "metadata": {"evidence": []}}]

    monkeypatch.setattr(aegis_mod, "_run_sandbox_check", fake_run_sandbox_check)
    monkeypatch.setattr(aegis_mod, "_get_cognee", lambda: types.SimpleNamespace(recall=fake_recall))

    asyncio.run(aegis_mod.review("data/pr_1042_payment_retry.diff", sandbox=False))
    out = capsys.readouterr().out

    assert calls["n"] == 0
    assert "## sandbox" not in out


def test_review_with_sandbox_flag_calls_sandbox_once(monkeypatch, capsys):
    import aegis as aegis_mod

    calls = {"n": 0}

    def fake_run_sandbox_check(*args, **kwargs):
        calls["n"] += 1
        return {"status": "skipped", "message": "Skipped sandbox: test fake."}

    async def fake_recall(question, datasets, include_references=True, session_id=None, system_prompt=None):
        return [{"text": "VERDICT: OK\nNo issues.", "dataset_name": datasets[0], "metadata": {"evidence": []}}]

    monkeypatch.setattr(aegis_mod, "_run_sandbox_check", fake_run_sandbox_check)
    monkeypatch.setattr(aegis_mod, "_get_cognee", lambda: types.SimpleNamespace(recall=fake_recall))

    asyncio.run(aegis_mod.review("data/pr_1042_payment_retry.diff", sandbox=True))
    out = capsys.readouterr().out

    assert calls["n"] == 1
    assert "## sandbox" in out
    assert "Skipped sandbox: test fake." in out


def test_run_sandbox_check_missing_fixture_file_is_error(monkeypatch, tmp_path):
    # If a fixture file is missing, report setup error (no sandbox call).
    secret = "SECRET-NOVITA-KEY"
    monkeypatch.setenv("NOVITA_API_KEY", secret)
    import aegis as aegis_mod

    fake_fixture_dir = tmp_path / "fixtures" / "checkout-api"
    fake_fixture_dir.mkdir(parents=True)
    # only create one of the two required files
    (fake_fixture_dir / "payment_client.py").write_text("x", encoding="utf-8")
    monkeypatch.setattr(aegis_mod, "REPO_ROOT", tmp_path)

    created = {"n": 0}
    mod = types.ModuleType("novita_sandbox")
    mod.Sandbox = type("S", (), {"create": staticmethod(lambda **k: created.__setitem__("n", created["n"] + 1) or (_ for _ in ()).throw(AssertionError("should not create")))})
    mod.CommandExitException = _FakeCommandExitException
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)

    res = aegis_mod._run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    assert res["status"] == "error"
    assert "missing fixture" in res["message"].lower()
    assert created["n"] == 0
    assert secret not in repr(res)


@pytest.mark.skipif(shutil.which("git") is None, reason="git not installed")
def test_offline_fixture_diff_application_flips_pytest_result(tmp_path):
    """Offline: fixture passes before diff and fails after applying pr_1042."""
    fixture_dir = REPO_ROOT / "fixtures" / "checkout-api"
    target = tmp_path / "checkout-api"
    target.mkdir(parents=True)
    for name in ("payment_client.py", "test_payment_client.py"):
        shutil.copy2(fixture_dir / name, target / name)

    env = os.environ.copy()
    env.pop("NOVITA_API_KEY", None)

    before = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=tmp_path, capture_output=True, text=True, env=env)
    assert before.returncode == 0, before.stdout + before.stderr

    diff_path = REPO_ROOT / "data" / "pr_1042_payment_retry.diff"
    apply_check = subprocess.run(["git", "apply", "--check", str(diff_path)], cwd=tmp_path, capture_output=True, text=True)
    assert apply_check.returncode == 0, apply_check.stdout + apply_check.stderr
    apply_res = subprocess.run(["git", "apply", str(diff_path)], cwd=tmp_path, capture_output=True, text=True)
    assert apply_res.returncode == 0, apply_res.stdout + apply_res.stderr

    after = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=tmp_path, capture_output=True, text=True, env=env)
    assert after.returncode == 1, after.stdout + after.stderr


def test_format_sandbox_output_default_keeps_last_30_lines_in_order():
    stdout = "".join(f"line{i}\n" for i in range(1, 41))
    out = _format_sandbox_output(stdout, "")
    # default max_lines is 30: keep exactly lines 11..40, in order
    assert "stdout (last 30 line(s)):" in out
    assert "line10" not in out
    for i in range(11, 41):
        assert f"line{i}" in out
    kept = [line for line in out.splitlines() if line.startswith("line")]
    assert kept == [f"line{i}" for i in range(11, 41)]


def test_run_sandbox_check_create_failure_does_not_leak_key(monkeypatch, capsys):
    key = "nvta_TEST_KEY_123"
    monkeypatch.setenv("NOVITA_API_KEY", key)

    class _Sandbox:
        @staticmethod
        def create(*args, **kwargs):
            raise Exception(f"Illegal header value {key}")

    mod = types.ModuleType("novita_sandbox")
    mod.Sandbox = _Sandbox
    mod.CommandExitException = _FakeCommandExitException
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)

    result = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    _print_sandbox_result(result)
    printed = capsys.readouterr().out

    assert result["status"] == "error"
    assert key not in repr(result)
    assert key not in printed


def test_run_sandbox_check_create_402_does_not_leak_key(monkeypatch, capsys):
    key = "nvta_TEST_KEY_123"
    monkeypatch.setenv("NOVITA_API_KEY", key)

    class _Sandbox:
        @staticmethod
        def create(*args, **kwargs):
            raise Exception(f"402: insufficient balance for {key}")

    mod = types.ModuleType("novita_sandbox")
    mod.Sandbox = _Sandbox
    mod.CommandExitException = _FakeCommandExitException
    monkeypatch.setitem(sys.modules, "novita_sandbox", mod)

    result = _run_sandbox_check(DATA_DIR / "pr_1042_payment_retry.diff", _payment_diff_text())
    _print_sandbox_result(result)
    printed = capsys.readouterr().out

    assert result["status"] == "error"
    assert key not in repr(result)
    assert key not in printed

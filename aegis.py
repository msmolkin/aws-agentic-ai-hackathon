import asyncio
import os
import pathlib
import re
import sys
import unicodedata
import uuid

from dotenv import load_dotenv

load_dotenv(os.environ.get("COGNEE_ENV_FILE") or ".env")

_cognee = None


def _get_cognee():
    global _cognee
    if _cognee is None:
        import cognee as _cognee_mod

        _cognee = _cognee_mod
    return _cognee

DATASETS = {
    "incidents": "incidents",
    "tickets": "tickets",
    "review_rules": "review_rules",
    "checkpoints": "checkpoints",
}
REVIEW_DATASETS = ["incidents", "tickets", "review_rules"]
ASK_DATASETS = list(DATASETS.values())
ALL_DATASETS = list(DATASETS.values())
ONTOLOGY_PATH = pathlib.Path("ontology/aegis.owl")

# File-to-dataset mapping (by filename). Unknown .md files default to review_rules.
FILE_DATASET_MAP = {
    "incident_note.md": "incidents",
    "support_ticket.md": "tickets",
    "review_rules.md": "review_rules",
}


REPO_ROOT = pathlib.Path(__file__).resolve().parent
DATA_DIR = REPO_ROOT / "data"
DOCS_DIR = REPO_ROOT / "docs"
_DIFF_NAME_RE = re.compile(r"^[A-Za-z0-9._-]+\.diff$")
_HTML_NAME_RE = re.compile(r"^[A-Za-z0-9._-]+\.html$")


def _err(message: str, code: int = 1) -> None:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(code)


def _safe_data_file(user_arg: str, *, pattern: re.Pattern[str], allowed_dir: pathlib.Path, label: str, example: str) -> pathlib.Path:
    """Map a user-supplied file argument to a safe basename inside allowed_dir.

    Only the basename is used; the name must match the given pattern. This avoids
    constructing a path from attacker-controlled traversal segments.
    """
    name = os.path.basename(user_arg)
    if not name or not pattern.fullmatch(name) or name in {".", ".."}:
        _err(f"{label} must be a plain file name matching {pattern.pattern} in {allowed_dir} (example: {example})")
    return allowed_dir / name


def _build_ontology_config() -> dict | None:
    """Build cognee ontology config; return None (with warning) on failure."""
    if not ONTOLOGY_PATH.is_file():
        print(f"Warning: ontology not found at {ONTOLOGY_PATH}; continuing without ontology.")
        return None
    try:
        from cognee.modules.ontology.rdf_xml.RDFLibOntologyResolver import (
            RDFLibOntologyResolver,
        )

        resolver = RDFLibOntologyResolver(ontology_file=str(ONTOLOGY_PATH))
        return {"ontology_config": {"ontology_resolver": resolver, "ontology_mode": "annotate"}}
    except Exception as exc:
        print(f"Warning: ontology loading failed ({exc}); continuing without ontology.")
        return None


def _dataset_for_file(path: pathlib.Path) -> str:
    if path.name in FILE_DATASET_MAP:
        return FILE_DATASET_MAP[path.name]
    if path.name.startswith("checkpoint_") and path.suffix == ".md":
        return "checkpoints"
    return "review_rules"


def _source_name_from_text(text: str) -> str | None:
    """Extract a human-readable source file name from evidence/snippet text."""
    if not isinstance(text, str) or not text.strip():
        return None
    # Prefer explicit "Source: <name>" line we embed in loaded payloads.
    m = re.search(r"(?m)^\s*Source:\s*([A-Za-z0-9._-]+)\s*$", text)
    if m:
        return m.group(1)
    # Fallback: first markdown filename-looking token.
    m = re.search(r"\b([A-Za-z0-9_.-]+\.md)\b", text)
    if m:
        return m.group(1)
    return None


def _source_label(dataset_name: str | None, doc_name: str | None, evidence_text: str | None = None) -> str:
    """Format a source label as 'dataset :: file name' when possible."""
    readable = _source_name_from_text(evidence_text or "") or _source_name_from_text(doc_name or "")
    name = readable or (doc_name.strip() if isinstance(doc_name, str) and doc_name.strip() else None)
    if dataset_name and name:
        return f"{dataset_name} :: {name}"
    if name:
        return name
    if dataset_name:
        return f"{dataset_name.strip()} :: (no document evidence)"
    return ""


def _get_attr(obj: object, name: str, default=None):
    if isinstance(obj, dict):
        return obj.get(name, default)
    return getattr(obj, name, default)


def _result_text(result: object) -> str:
    """Extract readable text from a cognee recall result."""
    if isinstance(result, str):
        return result.strip()
    if isinstance(result, dict):
        for key in ("text", "content", "answer", "chunk", "result", "value"):
            value = result.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
        # graph/structured entries may carry nested payload
        raw = result.get("raw")
        if isinstance(raw, dict):
            for key in ("text", "content", "description"):
                value = raw.get(key)
                if isinstance(value, str) and value.strip():
                    return value.strip()
        return ""
    for attr in ("text", "content", "answer", "chunk", "result", "value"):
        value = getattr(result, attr, None)
        if isinstance(value, str) and value.strip():
            return value.strip()
    raw = getattr(result, "raw", None)
    if isinstance(raw, dict):
        for key in ("text", "content", "description"):
            value = raw.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
    # Avoid dumping whole objects; only stringify as last resort for simple cases
    return ""


def _collect_sources(results: list[object]) -> list[str]:
    """Build provenance list from dataset_name and evidence document_name/text."""
    sources: list[str] = []
    seen: set[str] = set()

    def add(label: str) -> None:
        label = " ".join(str(label).split())
        if label and label not in seen:
            seen.add(label)
            sources.append(label)

    for result in results:
        dataset_name = _get_attr(result, "dataset_name", None)
        metadata = _get_attr(result, "metadata", None) or {}
        if not isinstance(metadata, dict):
            # pydantic model or other mapping-like
            try:
                metadata = dict(metadata)
            except Exception:
                metadata = {}

        evidence = metadata.get("evidence")
        items: list[object] = []
        if isinstance(evidence, list):
            items = evidence
        elif isinstance(evidence, dict):
            items = [evidence]

        found = False
        for item in items:
            doc_name = None
            evidence_text = None
            if isinstance(item, dict):
                doc_name = item.get("document_name") or item.get("name") or item.get("source")
                # Prefer explicit text-like fields, then scan all string values for a Source: line.
                for key in ("text", "content", "chunk", "snippet", "raw_text"):
                    val = item.get(key)
                    if isinstance(val, str) and val.strip():
                        evidence_text = val
                        break
                if not _source_name_from_text(evidence_text or ""):
                    for val in item.values():
                        if isinstance(val, str) and _source_name_from_text(val):
                            evidence_text = val
                            break
            elif isinstance(item, str):
                evidence_text = item
            # Also try the full result text when evidence snippet lacks a Source: line.
            if not _source_name_from_text(evidence_text or ""):
                result_text = _result_text(result)
                if _source_name_from_text(result_text):
                    evidence_text = result_text
            label = _source_label(dataset_name, doc_name if isinstance(doc_name, str) else None, evidence_text)
            if label:
                add(label)
                found = True

        if not found:
            # Fall back to parsing the result text itself for an embedded Source: line.
            label = _source_label(dataset_name, None, _result_text(result))
            if label:
                add(label)
            elif isinstance(dataset_name, str) and dataset_name.strip():
                # At least attribute the dataset even if no document evidence is present
                add(f"{dataset_name.strip()} :: (no document evidence)")

    return sources


def _parse_verdict(text: str) -> str | None:
    """Return 'BLOCK' or 'OK' if an explicit VERDICT: line is present, else None."""
    if not isinstance(text, str):
        return None
    for line in text.splitlines():
        match = re.match(r"^VERDICT:\s*(.+?)\s*$", line.strip(), flags=re.IGNORECASE)
        if match:
            token = match.group(1).split()[0].upper() if match.group(1).split() else ""
            if token == "BLOCK":
                return "BLOCK"
            if token == "OK":
                return "OK"
    return None


def _verdict_from_text(answer_text: str) -> str:
    """Parse verdict from a single answer text. Missing explicit verdict => REVIEW."""
    verdict = _parse_verdict(answer_text)
    return verdict if verdict is not None else "REVIEW"


def _verdict_from_dataset_answers(answer_texts: list[str]) -> str | None:
    """Return explicit verdict from one dataset's answers, or None if absent.

    Within a single dataset, BLOCK wins if both BLOCK and OK appear.
    """
    found = [v for v in (_parse_verdict(t) for t in answer_texts) if v is not None]
    if not found:
        return None
    if "BLOCK" in found:
        return "BLOCK"
    return "OK"


def _combine_review_verdicts(dataset_answers: dict[str, list[str]]) -> str:
    """Combine per-dataset verdicts for a review.

    The review_rules dataset is the policy: when it has an explicit VERDICT line,
    it decides the outcome (incidents/tickets are supporting evidence only). If
    review_rules has no explicit verdict, fall back to: BLOCK only if at least two
    datasets say BLOCK, OK if at least two say OK, otherwise REVIEW.
    """
    rules_verdict = _verdict_from_dataset_answers(dataset_answers.get("review_rules", []))
    if rules_verdict is not None:
        return rules_verdict
    all_verdicts = [
        v
        for v in (_verdict_from_dataset_answers(texts) for texts in dataset_answers.values())
        if v is not None
    ]
    block_count = sum(1 for v in all_verdicts if v == "BLOCK")
    ok_count = sum(1 for v in all_verdicts if v == "OK")
    if block_count >= 2:
        return "BLOCK"
    if ok_count >= 2:
        return "OK"
    return "REVIEW"


async def load() -> None:
    data_dir = pathlib.Path("data")
    if not data_dir.is_dir():
        _err(f"data directory not found: {data_dir}")
    md_files = sorted(data_dir.glob("*.md"))
    if not md_files:
        _err("no Markdown files found in data/")

    ontology_config = _build_ontology_config()
    loaded = 0
    for path in md_files:
        dataset = _dataset_for_file(path)
        try:
            text = path.read_text(encoding="utf-8")
        except Exception as exc:
            _err(f"could not read {path}: {exc}")
        if not text.strip():
            print(f"Skipped {path.name} (empty)")
            continue
        payload = f"Source: {path.name}\nDataset: {dataset}\n\n{text}"
        try:
            kwargs = dict(dataset_name=dataset)
            if ontology_config:
                kwargs["config"] = ontology_config
            await _get_cognee().remember(payload, **kwargs)
            print(f"Loaded {path.name} -> {dataset}")
            loaded += 1
        except Exception as exc:
            _err(f"failed to load {path.name} into {dataset}: {exc}")

    print(f"Done. Loaded {loaded} file(s) into datasets: {', '.join(ALL_DATASETS)}.")


_SANDBOX_TARGET_FILE = "checkout-api/payment_client.py"
_MAX_SANDBOX_RAW_CHARS = 65536
_UNSAFE_DIFF_SEPS_RE = re.compile(r"[\x00\x0b\x0c\x1c-\x1e\x85\u2028\u2029]")
_HUNK_HEADER_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
_FORBIDDEN_DIFF_PREFIXES = (
    "copy from ",
    "copy to ",
    "rename from ",
    "rename to ",
    "similarity index ",
    "dissimilarity index ",
    "new file mode ",
    "deleted file mode ",
    "old mode ",
    "new mode ",
    "GIT binary patch",
    "Binary files ",
)
_SANDBOX_APPLY_CMD = (
    "cd /tmp/aegis && GIT_CEILING_DIRECTORIES=/tmp python3 -c '"
    "import hashlib, pathlib, subprocess; "
    "root = pathlib.Path(\"/tmp/aegis\"); "
    "target = root / \"checkout-api/payment_client.py\"; "
    "before = hashlib.sha256(target.read_bytes()).hexdigest(); "
    "ns = subprocess.run([\"git\", \"apply\", \"--numstat\", \"--summary\", \"-z\", \"pr.diff\"], capture_output=True, text=True); "
    "assert ns.returncode == 0, ns.stderr; "
    "parts = [p for p in ns.stdout.split(\"\\0\") if p]; "
    "assert len(parts) == 1 and parts[0].endswith(\"\\tcheckout-api/payment_client.py\"), f\"unexpected patch entries: {parts!r}\"; "
    "chk = subprocess.run([\"git\", \"apply\", \"--check\", \"pr.diff\"], capture_output=True, text=True); "
    "assert chk.returncode == 0, chk.stderr; "
    "ap = subprocess.run([\"git\", \"apply\", \"pr.diff\"], capture_output=True, text=True); "
    "assert ap.returncode == 0, ap.stderr; "
    "after = hashlib.sha256(target.read_bytes()).hexdigest(); "
    "assert after != before, \"patch made no change to payment_client.py\"; "
    "files = sorted(str(p.relative_to(root)) for p in root.rglob(\"*\") if p.is_file() or p.is_symlink()); "
    "assert files == [\"checkout-api/payment_client.py\", \"pr.diff\"], f\"unexpected files: {files!r}\"; "
    "assert not any(p.is_symlink() for p in root.rglob(\"*\")), \"symlink not allowed\""
    "'"
)
_SANDBOX_PIP_CMD = "python3 -m pip install -q pytest requests"
_SANDBOX_PYTEST_CMD = (
    "cd /tmp/aegis && python3 -I -m pytest -q -p no:cacheprovider --noconftest "
    "checkout-api/test_payment_client.py > /tmp/aegis_pytest.out 2> /tmp/aegis_pytest.err; "
    "ec=$?; "
    "tail -n 30 /tmp/aegis_pytest.out | cut -c1-300; "
    "tail -n 30 /tmp/aegis_pytest.err | cut -c1-300 >&2; "
    "exit $ec"
)
_STATUS_402_RE = re.compile(r"(?:^|[\s:(])402(?:$|[\s:)])")


def _parse_sandbox_diff(diff_text: str) -> tuple[list[str], bool]:
    """Structurally parse unified git diff headers outside hunk bodies.

    Returns (paths, strict_single_target_ok). strict_single_target_ok is True only
    when the diff contains a single standard `diff --git a/T b/T` section with
    matching `--- a/T` / `+++ b/T` headers, no extended copy/rename/mode/binary
    headers, no Python-only line separators, and well-formed unified hunks.
    """
    if _UNSAFE_DIFF_SEPS_RE.search(diff_text):
        return ([], False)

    paths: list[str] = []
    seen: set[str] = set()

    def add_path(name: str) -> None:
        if name and name not in seen:
            seen.add(name)
            paths.append(name)

    git_headers = 0
    minus_headers = 0
    plus_headers = 0
    hunk_count = 0
    strict_ok = True
    old_rem = 0
    new_rem = 0
    expected_git_header = f"diff --git a/{_SANDBOX_TARGET_FILE} b/{_SANDBOX_TARGET_FILE}"

    for raw_line in diff_text.split("\n"):
        line = raw_line[:-1] if raw_line.endswith("\r") else raw_line
        if old_rem > 0 or new_rem > 0:
            if line.startswith("\\"):
                continue
            if line.startswith(" "):
                old_rem -= 1
                new_rem -= 1
            elif line == "":
                old_rem -= 1
                new_rem -= 1
            elif line.startswith("-"):
                old_rem -= 1
            elif line.startswith("+"):
                new_rem -= 1
            else:
                strict_ok = False
                old_rem = 0
                new_rem = 0
            if old_rem < 0 or new_rem < 0:
                strict_ok = False
                old_rem = 0
                new_rem = 0
            continue

        if line.startswith(_FORBIDDEN_DIFF_PREFIXES):
            strict_ok = False
            if line.startswith(("copy from ", "copy to ", "rename from ", "rename to ")):
                target = line.split(" ", 2)[2].strip()
                add_path(target)
            continue

        if line.startswith("diff --git "):
            git_headers += 1
            if line != expected_git_header:
                strict_ok = False
            parts = line.split()
            for token in parts[2:]:
                cleaned = token.strip('"')
                if "/" in cleaned and len(cleaned) >= 2 and cleaned[1] == "/":
                    cleaned = cleaned[2:]
                add_path(cleaned)
            continue

        if line.startswith("--- "):
            minus_headers += 1
            token = line[4:].split("\t", 1)[0].strip()
            if token == "/dev/null":
                strict_ok = False
                continue
            if not token.startswith("a/"):
                strict_ok = False
                add_path(token)
                continue
            add_path(token[2:])
            continue

        if line.startswith("+++ "):
            plus_headers += 1
            token = line[4:].split("\t", 1)[0].strip()
            if token == "/dev/null":
                strict_ok = False
                continue
            if not token.startswith("b/"):
                strict_ok = False
                add_path(token)
                continue
            add_path(token[2:])
            continue

        if line.startswith("@@ "):
            m = _HUNK_HEADER_RE.match(line)
            if not m:
                strict_ok = False
                continue
            hunk_count += 1
            old_rem = int(m.group(2)) if m.group(2) is not None else 1
            new_rem = int(m.group(4)) if m.group(4) is not None else 1
            continue

    if (
        git_headers != 1
        or minus_headers != 1
        or plus_headers != 1
        or hunk_count < 1
        or old_rem != 0
        or new_rem != 0
        or paths != [_SANDBOX_TARGET_FILE]
    ):
        strict_ok = False

    return (paths, strict_ok)


def _sandbox_diff_paths(diff_text: str) -> list[str]:
    """Collect every file path named in diff headers outside hunk bodies."""
    paths, _ = _parse_sandbox_diff(diff_text)
    return paths


def _sandbox_skip_reason(diff_path: pathlib.Path, diff_text: str) -> str | None:
    """Return a skip reason, or None when the diff is eligible for sandbox run."""
    paths, strict_ok = _parse_sandbox_diff(diff_text)
    if _SANDBOX_TARGET_FILE not in paths:
        return f"Skipped sandbox: {diff_path.name} does not change {_SANDBOX_TARGET_FILE}."
    if not strict_ok or any(p != _SANDBOX_TARGET_FILE for p in paths):
        return f"Skipped sandbox: only tests diffs that change {_SANDBOX_TARGET_FILE} alone."
    return None


def _format_sandbox_output(stdout: object, stderr: object, *, max_lines: int = 30, max_line_chars: int = 300) -> str:
    if max_lines <= 0 or max_line_chars <= 0:
        return "(no output)"

    def _sanitize(text: str) -> str:
        out: list[str] = []
        for ch in text:
            if ch == "\t":
                out.append(ch)
            elif ch.isprintable() and unicodedata.category(ch) not in {"Cf", "Cc", "Cs", "Co", "Cn", "Zl", "Zp"}:
                out.append(ch)
            else:
                code = ord(ch)
                if code <= 0xFF:
                    out.append(f"\\x{code:02x}")
                elif code <= 0xFFFF:
                    out.append(f"\\u{code:04x}")
                else:
                    out.append(f"\\U{code:08x}")
        return "".join(out)

    parts: list[str] = []
    for label, value in (("stdout", stdout), ("stderr", stderr)):
        text = value if isinstance(value, str) else ""
        if len(text) > _MAX_SANDBOX_RAW_CHARS:
            text = text[-_MAX_SANDBOX_RAW_CHARS:]
        text = text.replace("\r\n", "\n").rstrip("\n")
        if not text.strip():
            continue
        lines = text.split("\n")
        tail = lines[-max_lines:]
        parts.append(f"{label} (last {len(tail)} line(s)):")
        for line in tail:
            raw_over = len(line) > max_line_chars
            safe = _sanitize(line[: max_line_chars + 1])
            if raw_over or len(safe) > max_line_chars:
                safe = safe[:max_line_chars] + "..."
            parts.append(f"  | {safe}")
    if not parts:
        return "(no output)"
    return "\n".join(parts)


def _run_sandbox_check(diff_path: pathlib.Path, diff_text: str) -> dict:
    """Run the fixture tests in a Novita sandbox. Returns a result dict.

    Keys: status ('pass'|'fail'|'error'|'skipped'), message, exit_code (optional),
    output (optional). Never includes secrets.
    """
    skip_reason = _sandbox_skip_reason(diff_path, diff_text)
    if skip_reason:
        return {"status": "skipped", "message": skip_reason}

    api_key = os.environ.get("NOVITA_API_KEY", "").strip()
    if not api_key:
        return {
            "status": "skipped",
            "message": "Skipped sandbox: NOVITA_API_KEY is not set (set it to run --sandbox).",
        }

    try:
        from novita_sandbox import CommandExitException, Sandbox
    except Exception as exc:
        return {"status": "error", "message": f"Sandbox unavailable (novita_sandbox import failed): {type(exc).__name__}"}

    fixture_dir = REPO_ROOT / "fixtures" / "checkout-api"
    fixture_contents: dict[str, str] = {}
    for name in ("payment_client.py", "test_payment_client.py"):
        p = fixture_dir / name
        if not p.is_file():
            return {"status": "error", "message": f"Sandbox setup failed: missing fixture {p.name}."}
        try:
            fixture_contents[name] = p.read_bytes().decode("utf-8")
        except Exception as exc:
            return {"status": "error", "message": f"Sandbox setup failed: could not read {p.name} ({type(exc).__name__})."}

    try:
        sbx = Sandbox.create(timeout=300, api_key=api_key)
    except Exception as exc:
        msg = str(exc)
        if _STATUS_402_RE.search(msg) or "insufficient balance" in msg.lower():
            return {"status": "error", "message": "Sandbox unavailable: insufficient Novita balance (402)."}
        return {"status": "error", "message": f"Sandbox unavailable: could not create sandbox ({type(exc).__name__})."}

    try:
        # Upload ONLY payment_client.py and pr.diff before git apply so pr.diff
        # cannot modify test_payment_client.py; verify git-reported touched paths
        # and file inventory before uploading the trusted test file.
        try:
            sbx.files.write("/tmp/aegis/checkout-api/payment_client.py", fixture_contents["payment_client.py"])
            sbx.files.write("/tmp/aegis/pr.diff", diff_text)
        except Exception as exc:
            return {"status": "error", "message": f"Sandbox setup failed while uploading files ({type(exc).__name__})."}

        try:
            sbx.commands.run(_SANDBOX_APPLY_CMD, timeout=180)
        except CommandExitException as exc:
            out = _format_sandbox_output(getattr(exc, "stdout", ""), getattr(exc, "stderr", ""))
            return {
                "status": "error",
                "message": f"Sandbox setup failed during 'apply patch' (exit {getattr(exc, 'exit_code', '?')}). No evidence.",
                "exit_code": getattr(exc, "exit_code", None),
                "output": out,
            }
        except Exception as exc:
            return {"status": "error", "message": f"Sandbox setup failed during 'apply patch' ({type(exc).__name__})."}

        try:
            sbx.files.write("/tmp/aegis/checkout-api/test_payment_client.py", fixture_contents["test_payment_client.py"])
        except Exception as exc:
            return {"status": "error", "message": f"Sandbox setup failed while uploading test file ({type(exc).__name__})."}

        try:
            sbx.commands.run(_SANDBOX_PIP_CMD, timeout=180)
        except CommandExitException as exc:
            out = _format_sandbox_output(getattr(exc, "stdout", ""), getattr(exc, "stderr", ""))
            return {
                "status": "error",
                "message": f"Sandbox setup failed during 'install test deps' (exit {getattr(exc, 'exit_code', '?')}). No evidence.",
                "exit_code": getattr(exc, "exit_code", None),
                "output": out,
            }
        except Exception as exc:
            return {"status": "error", "message": f"Sandbox setup failed during 'install test deps' ({type(exc).__name__})."}

        try:
            result = sbx.commands.run(_SANDBOX_PYTEST_CMD, timeout=180)
            exit_code = getattr(result, "exit_code", 0)
            out = _format_sandbox_output(getattr(result, "stdout", ""), getattr(result, "stderr", ""))
        except CommandExitException as exc:
            exit_code = getattr(exc, "exit_code", None)
            out = _format_sandbox_output(getattr(exc, "stdout", ""), getattr(exc, "stderr", ""))
        except Exception as exc:
            return {
                "status": "error",
                "message": f"Sandbox pytest did not complete ({type(exc).__name__}). No evidence.",
            }

        if exit_code == 0:
            return {
                "status": "pass",
                "message": "Sandbox pytest exited 0 (did not reproduce failure; not proof of safety against adversarial PRs).",
                "exit_code": 0,
                "output": out,
            }
        if exit_code == 1:
            return {
                "status": "fail",
                "message": "Sandbox pytest failed (exit 1). Evidence against the PR.",
                "exit_code": 1,
                "output": out,
            }
        return {
            "status": "error",
            "message": f"Sandbox pytest error (exit {exit_code}). No evidence.",
            "exit_code": exit_code,
            "output": out,
        }
    finally:
        try:
            sbx.kill()
        except Exception:
            pass


def _print_sandbox_result(result: dict) -> None:
    print()
    print("## sandbox")
    print(result.get("message", "No sandbox result."))
    exit_code = result.get("exit_code")
    if exit_code is not None:
        print(f"Exit code: {exit_code}")
    output = result.get("output")
    if output:
        print(output)


async def review(diff_path_str: str, *, sandbox: bool = False) -> None:
    diff_path = _safe_data_file(
        diff_path_str,
        pattern=_DIFF_NAME_RE,
        allowed_dir=DATA_DIR,
        label="diff file",
        example="data/pr_1042_payment_retry.diff",
    )
    if not diff_path.is_file():
        _err(f"diff file not found in data/: {diff_path.name}")
    try:
        diff_text = diff_path.read_bytes().decode("utf-8")
    except Exception as exc:
        _err(f"could not read diff file: {exc}")
    if not diff_text.strip():
        _err("diff file is empty")

    lines = diff_text.splitlines()
    pr_description = ""
    for line in lines:
        stripped = line.strip()
        if stripped.lower().startswith("pr:"):
            pr_description = stripped[3:].strip()
            break
    if not pr_description:
        for line in lines:
            if line.strip():
                pr_description = line.strip()
                break

    changed_lines = [
        line for line in lines
        if line.startswith(("+", "-")) and not line.startswith(("+++", "---"))
    ]
    changed_excerpt = "\n".join(changed_lines[:60])
    question = (
        "Review this PR diff against past incidents, support tickets, and review rules. "
        "Identify related incidents/tickets/rules, say whether the change is risky, and cite what applies. "
        f"PR description: {pr_description}\n"
        f"Changed lines:\n{changed_excerpt}"
    )
    system_prompt = (
        "You are AegisGraph, a memory-backed code review judge. "
        "Use ONLY the recalled memory provided to you. Do not guess or use outside knowledge. "
        "Your first line MUST be exactly one of: `VERDICT: BLOCK` or `VERDICT: OK`. "
        "If the recalled memory shows a related incident, ticket, or rule that the change violates or risks repeating, return VERDICT: BLOCK. "
        "If the recalled memory does not show an applicable risk, return VERDICT: OK. "
        "After the verdict line, briefly explain the reasons and cite the incident, ticket, or rule IDs you relied on."
    )
    # Fresh session id per run so a re-run never replays cached answers from earlier runs.
    session_id = f"review-{diff_path.stem}-{uuid.uuid4().hex[:8]}"
    print(f"Session: {session_id}")

    dataset_answers: dict[str, list[str]] = {}
    dataset_sources: dict[str, list[str]] = {}

    for dataset in REVIEW_DATASETS:
        try:
            results = await _get_cognee().recall(
                question,
                datasets=[dataset],
                include_references=True,
                session_id=session_id,
                system_prompt=system_prompt,
            )
        except Exception as exc:
            _err(f"recall failed for dataset {dataset}: {exc}")

        if results is None:
            results = []
        if not isinstance(results, (list, tuple)):
            results = [results]
        results = list(results)

        answer_parts: list[str] = []
        for result in results:
            text = _result_text(result)
            if not text:
                continue
            if text.lower() in {"none", "no relevant memory found."}:
                continue
            answer_parts.append(text)

        seen_text: set[str] = set()
        deduped: list[str] = []
        for t in answer_parts:
            key = t.strip()
            if key not in seen_text:
                seen_text.add(key)
                deduped.append(key)

        dataset_answers[dataset] = deduped
        dataset_sources[dataset] = _collect_sources(results)

    verdict = _combine_review_verdicts(dataset_answers)
    print(f"VERDICT: {verdict}")

    for dataset in REVIEW_DATASETS:
        answers = dataset_answers.get(dataset, [])
        print()
        print(f"## {dataset}")
        if answers:
            print("\n\n".join(answers))
        else:
            print("No relevant memory found.")
        sources = dataset_sources.get(dataset, [])
        print("Sources:")
        if sources:
            for s in sources:
                print(f"- {s}")
        else:
            print("- (none)")

    if sandbox:
        sandbox_result = _run_sandbox_check(diff_path, diff_text)
        _print_sandbox_result(sandbox_result)


async def teach(correction: str) -> None:
    correction = correction.strip()
    if not correction:
        _err("correction is empty")
    ontology_config = _build_ontology_config()
    try:
        kwargs = dict(dataset_name="review_rules")
        if ontology_config:
            kwargs["config"] = ontology_config
        await _get_cognee().remember(
            f"Source: reviewer_feedback\nDataset: review_rules\n\nReviewer correction/rule:\n{correction}",
            **kwargs,
        )
        print("Stored correction in review_rules.")
    except Exception as exc:
        _err(f"failed to store correction: {exc}")

    try:
        result = await _get_cognee().improve(dataset="review_rules")
        # improve may return an object/dict; print a concise confirmation
        status = _get_attr(result, "status", None)
        if status:
            print(f"Improved review_rules (status: {status}).")
        else:
            print("Improved review_rules.")
    except Exception as exc:
        _err(f"failed to improve review_rules: {exc}")


def _parse_datasets_arg(args: list[str], default: list[str]):
    """Parse optional --datasets a,b from args; returns (datasets, remaining_args)."""
    datasets = list(default)
    remaining: list[str] = []
    i = 0
    while i < len(args):
        if args[i] == "--datasets":
            if i + 1 >= len(args):
                _err("usage: python aegis.py ask --datasets a,b \"<question>\"")
            raw = args[i + 1]
            datasets = [d.strip() for d in raw.split(",") if d.strip()]
            if not datasets:
                _err("--datasets requires at least one dataset name")
            unknown = [d for d in datasets if d not in DATASETS]
            if unknown:
                _err(f"unknown dataset(s): {', '.join(unknown)}. Known: {', '.join(ALL_DATASETS)}")
            i += 2
            continue
        if args[i].startswith("--datasets="):
            raw = args[i].split("=", 1)[1]
            datasets = [d.strip() for d in raw.split(",") if d.strip()]
            if not datasets:
                _err("--datasets requires at least one dataset name")
            unknown = [d for d in datasets if d not in DATASETS]
            if unknown:
                _err(f"unknown dataset(s): {', '.join(unknown)}. Known: {', '.join(ALL_DATASETS)}")
            i += 1
            continue
        remaining.append(args[i])
        i += 1
    return datasets, remaining


async def ask(question: str, datasets: list[str] | None = None) -> None:
    question = question.strip()
    if not question:
        _err("question is empty")
    target_datasets = list(datasets) if datasets else list(ASK_DATASETS)
    try:
        results = await _get_cognee().recall(question, datasets=target_datasets, include_references=True)
    except Exception as exc:
        _err(f"recall failed: {exc}")
    if results is None:
        results = []
    if not isinstance(results, (list, tuple)):
        results = [results]
    results = list(results)

    # Group by dataset, preserving requested dataset order.
    grouped_texts: dict[str, list[str]] = {ds: [] for ds in target_datasets}
    grouped_results: dict[str, list[object]] = {ds: [] for ds in target_datasets}
    for result in results:
        ds = _get_attr(result, "dataset_name", None)
        ds_name = ds if isinstance(ds, str) and ds in grouped_texts else None
        # If result's dataset is unknown but we only queried one dataset, attribute it there.
        if ds_name is None and len(target_datasets) == 1:
            ds_name = target_datasets[0]
        if ds_name is None:
            # skip results we can't attribute when grouping multiple datasets
            continue
        grouped_results[ds_name].append(result)
        text = _result_text(result)
        if text:
            grouped_texts[ds_name].append(text)

    any_answer = False
    for ds in target_datasets:
        print(f"[{ds}]")
        seen: set[str] = set()
        out: list[str] = []
        for t in grouped_texts.get(ds, []):
            if t not in seen:
                seen.add(t)
                out.append(t)
        if out:
            any_answer = True
            # One answer per dataset: join deduped chunks into a single block.
            print("\n\n".join(out))
        else:
            print("No relevant memory found.")
        sources = _collect_sources(grouped_results.get(ds, []))
        print("Sources:")
        if sources:
            for s in sources:
                print(f"- {s}")
        else:
            print("- (none)")
        # blank line between dataset sections (but not required after last; harmless)
        if ds != target_datasets[-1]:
            print()

    if not any_answer:
        # still printed per-dataset "No relevant memory found." above; nothing extra needed.
        return


async def graph(out_path_str: str) -> None:
    out_path = _safe_data_file(
        out_path_str,
        pattern=_HTML_NAME_RE,
        allowed_dir=DOCS_DIR,
        label="graph output",
        example="docs/memory_graph.html",
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # cognee.visualize_graph in 1.6.13 accepts destination_file_path and dataset.
    # Try a single combined graph first; fall back to per-dataset graphs if needed.
    try:
        result = await _get_cognee().visualize_graph(destination_file_path=str(out_path))
        # Some versions return path/None; verify file exists.
        if out_path.is_file():
            print(f"Wrote graph to {out_path}")
            return
        # if no file but result points somewhere, report it
        if isinstance(result, str) and pathlib.Path(result).is_file():
            print(f"Wrote graph to {result}")
            return
    except TypeError:
        # Older/newer signature mismatch; try minimal call.
        pass
    except Exception:
        # Fall back to per-dataset below.
        pass

    # Fallback: generate one file per dataset and also an index if multiple.
    generated: list[pathlib.Path] = []
    for dataset in ALL_DATASETS:
        target = out_path if len(ALL_DATASETS) == 1 else out_path.with_name(f"{out_path.stem}_{dataset}{out_path.suffix}")
        try:
            await _get_cognee().visualize_graph(destination_file_path=str(target), dataset=dataset)
        except TypeError:
            # Some APIs use dataset_name.
            await _get_cognee().visualize_graph(destination_file_path=str(target), dataset_name=dataset)
        if target.is_file():
            generated.append(target)

    if not generated:
        _err("graph visualization failed: no output file was created")

    if len(generated) == 1:
        # Ensure requested name exists.
        if generated[0] != out_path and not out_path.exists():
            generated[0].replace(out_path)
            print(f"Wrote graph to {out_path}")
        else:
            print(f"Wrote graph to {generated[0]}")
        return

    # Build a simple index page linking per-dataset graphs.
    links = "\n".join(
        f'<li><a href="{p.name}">{p.stem.replace(out_path.stem + "_", "")}</a></li>' for p in generated
    )
    html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>AegisGraph Memory Graph</title></head>
<body>
<h1>AegisGraph Memory Graph</h1>
<p>Per-dataset views:</p>
<ul>
{links}
</ul>
</body></html>
"""
    out_path.write_text(html, encoding="utf-8")
    print(f"Wrote graph index to {out_path}")
    for p in generated:
        print(f"- {p}")


def main() -> None:
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "load":
        asyncio.run(load())
    elif command == "review":
        args = sys.argv[2:]
        use_sandbox = False
        diff_arg = None
        for arg in args:
            if arg == "--sandbox":
                use_sandbox = True
            elif arg.startswith("--"):
                _err(f"unknown option: {arg}")
            elif diff_arg is None:
                diff_arg = arg
            else:
                _err("usage: python aegis.py review <diff-file> [--sandbox]")
        if diff_arg is None:
            _err("usage: python aegis.py review <diff-file> [--sandbox]")
        asyncio.run(review(diff_arg, sandbox=use_sandbox))
    elif command == "teach":
        if len(sys.argv) < 3:
            _err('usage: python aegis.py teach "<correction>"')
        asyncio.run(teach(" ".join(sys.argv[2:])))
    elif command == "ask":
        args = sys.argv[2:]
        datasets, remaining = _parse_datasets_arg(args, ASK_DATASETS)
        if not remaining:
            _err('usage: python aegis.py ask [--datasets a,b] "<question>"')
        asyncio.run(ask(" ".join(remaining), datasets=datasets))
    elif command == "graph":
        out_path = "docs/memory_graph.html"
        args = sys.argv[2:]
        if "--out" in args:
            i = args.index("--out")
            if i + 1 >= len(args):
                _err("usage: python aegis.py graph --out <file.html>")
            out_path = args[i + 1]
        elif len(args) == 1:
            out_path = args[0]
        asyncio.run(graph(out_path))
    else:
        print('Usage: python aegis.py load | review <diff-file> [--sandbox] | teach "<correction>" | ask [--datasets a,b] "<question>" | graph --out <file.html>')
        sys.exit(1)


if __name__ == "__main__":
    main()

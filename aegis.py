import asyncio
import pathlib
import re
import sys

from dotenv import load_dotenv

load_dotenv()

import cognee

DATASET = "aegis_flat"


def _err(message: str, code: int = 1) -> None:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(code)


def _result_text(result: object) -> str:
    """Extract readable text from a cognee recall result."""
    if isinstance(result, str):
        return result.strip()
    if isinstance(result, dict):
        for key in ("text", "content", "chunk", "result", "value"):
            value = result.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
        return str(result).strip()
    for attr in ("text", "content", "chunk", "result", "value"):
        value = getattr(result, attr, None)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return str(result).strip()


def _source_names(text: str) -> list[str]:
    """Return source file names referenced in recalled text."""
    names = re.findall(r"Source:\s*([^\n]+)", text)
    seen: set[str] = set()
    ordered: list[str] = []
    for name in names:
        name = name.strip()
        if name and name not in seen:
            seen.add(name)
            ordered.append(name)
    return ordered


def _verdict_from_memory(answer_text: str) -> str:
    """Decide verdict from recalled memory content, not diff rules."""
    if not answer_text.strip():
        return "OK"
    lowered = answer_text.lower()
    # Block when recalled memory links the change to a past incident/risk.
    risk_markers = [
        "inc-",
        "sev-",
        "incident",
        "timeout",
        "duplicate charge",
        "exhausted the connection pool",
        "root cause",
        "outage",
        "charged twice",
        "sup-",
    ]
    if any(marker in lowered for marker in risk_markers):
        return "BLOCK"
    return "OK"


async def load() -> None:
    data_dir = pathlib.Path("data")
    if not data_dir.is_dir():
        _err(f"data directory not found: {data_dir}")
    md_files = sorted(data_dir.glob("*.md"))
    if not md_files:
        _err("no Markdown files found in data/")
    try:
        for path in md_files:
            text = path.read_text(encoding="utf-8")
            if not text.strip():
                print(f"Skipped {path.name} (empty)")
                continue
            await cognee.remember(
                f"Source: {path.name}\n\n{text}",
                dataset_name=DATASET,
            )
            print(f"Loaded {path.name}")
    except Exception as exc:
        _err(f"failed to load memory: {exc}")
    print(f"Done. Loaded {len(md_files)} Markdown file(s) into {DATASET}.")


async def review(diff_path_str: str) -> None:
    diff_path = pathlib.Path(diff_path_str)
    if not diff_path.is_file():
        _err(f"diff file not found: {diff_path}")
    try:
        diff_text = diff_path.read_text(encoding="utf-8")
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
        # Fall back to first non-empty line as description.
        for line in lines:
            if line.strip():
                pr_description = line.strip()
                break

    changed_lines = [
        line for line in lines
        if line.startswith(("+", "-")) and not line.startswith(("+++", "---"))
    ]
    changed_excerpt = "\n".join(changed_lines[:40])
    question = (
        "Which past incidents, tickets, or rules relate to these retry and backoff changes? "
        f"PR description: {pr_description}\n"
        f"Changed lines:\n{changed_excerpt}"
    )

    try:
        results = await cognee.recall(question)
    except Exception as exc:
        _err(f"recall failed: {exc}")

    if results is None:
        results = []
    if not isinstance(results, (list, tuple)):
        results = [results]

    texts = [t for t in (_result_text(r) for r in results) if t and t.lower() != "none"]
    if not texts:
        print("VERDICT: OK")
        print("No relevant memory found.")
        print("Sources: (none)")
        return

    answer_text = "\n\n".join(texts)
    verdict = _verdict_from_memory(answer_text)
    sources = _source_names(answer_text)

    print(f"VERDICT: {verdict}")
    print("Recalled memory:")
    print(answer_text)
    print("Sources:")
    if sources:
        for name in sources:
            print(f"- {name}")
    else:
        print("- (not identified in recall output)")


async def ask(question: str) -> None:
    question = question.strip()
    if not question:
        _err("question is empty")
    try:
        results = await cognee.recall(question)
    except Exception as exc:
        _err(f"recall failed: {exc}")
    if not results:
        print("No relevant memory found.")
        return
    if not isinstance(results, (list, tuple)):
        results = [results]
    printed = False
    for result in results:
        text = _result_text(result)
        if text:
            print(text)
            printed = True
    if not printed:
        print("No relevant memory found.")


def main() -> None:
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "load":
        asyncio.run(load())
    elif command == "review":
        if len(sys.argv) < 3:
            _err("usage: python aegis.py review <diff-file>")
        asyncio.run(review(sys.argv[2]))
    elif command == "ask":
        if len(sys.argv) < 3:
            _err('usage: python aegis.py ask "<question>"')
        asyncio.run(ask(" ".join(sys.argv[2:])))
    else:
        print("Usage: python aegis.py load | review <diff-file> | ask \"<question>\"")
        sys.exit(1)


if __name__ == "__main__":
    main()

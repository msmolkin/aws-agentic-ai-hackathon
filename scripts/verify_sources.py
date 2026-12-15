"""Verify sample data files by printing each filename and its first Markdown heading.

No network calls and no cognee imports.
"""

from pathlib import Path


def first_heading(text: str) -> str | None:
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("#"):
            return line.lstrip("#").strip()
    return None


def main() -> None:
    data_dir = Path("data")
    for path in sorted(data_dir.iterdir()):
        if not path.is_file():
            continue
        title = first_heading(path.read_text())
        print(f"{path.name}: {title if title is not None else '(no heading)'}")


if __name__ == "__main__":
    main()

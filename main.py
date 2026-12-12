"""Write the Works on My Machine excuse line to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "It worked because my Desktop CSV had 12 tidy rows, all named Test; "
    "at 9:03 production met José, whose address had a comma, and while "
    "Priya watched, split him into two customers."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()

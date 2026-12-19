from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from tabulate import tabulate


VERSION = "0.1.1"


def inspect_file(path: Path) -> dict[str, Any]:
    content = path.read_text(encoding="utf-8")
    return {
        "file": str(path),
        "lines": len(content.splitlines()),
        "words": len(content.split()),
        "characters": len(content),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="text-stats",
        description="Count lines, words, and characters in UTF-8 text files.",
    )
    parser.add_argument(
        "files",
        metavar="FILE",
        nargs="+",
        type=Path,
        help="one or more text files to inspect",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print the results as JSON instead of a table",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    results: list[dict[str, Any]] = []
    for path in args.files:
        try:
            results.append(inspect_file(path))
        except (OSError, UnicodeError) as error:
            parser.exit(2, f"{parser.prog}: error: {error}\n")

    if args.json:
        json.dump(results, sys.stdout, ensure_ascii=False, indent=2)
        print()
        return 0

    rows = [
        [result["file"], result["lines"], result["words"], result["characters"]]
        for result in results
    ]
    print(
        tabulate(
            rows,
            headers=("File", "Lines", "Words", "Characters"),
            tablefmt="rounded_outline",
            colalign=("left", "right", "right", "right"),
        )
    )

    totals = {
        key: sum(int(result[key]) for result in results)
        for key in ("lines", "words", "characters")
    }
    if len(results) > 1:
        print(
            f"Total: {totals['lines']} lines, {totals['words']} words, "
            f"{totals['characters']} characters"
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

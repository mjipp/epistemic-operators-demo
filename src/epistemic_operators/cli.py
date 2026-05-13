"""Command-line entry point for the demo pipeline."""

from __future__ import annotations

import argparse
from pathlib import Path

from epistemic_operators.demo_data import build_demo_state
from epistemic_operators.operators import run_pipeline, summarize_state


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the epistemic operators demo.")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional markdown output path. If omitted, prints to stdout.",
    )
    args = parser.parse_args(argv)

    final_state = run_pipeline(build_demo_state())
    markdown = summarize_state(final_state)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(markdown, encoding="utf-8")
    else:
        print(markdown, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

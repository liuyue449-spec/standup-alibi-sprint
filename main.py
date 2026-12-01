#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
to entry.txt inside the output directory, where the sealed scorer
reads it.

Output directory resolution, in order:
  1. --out <dir> on the command line
  2. $MAKEFUN_OUTPUT_DIR
  3. /output (the sandbox default)

The output is fully deterministic: the same fixed sentence on every
run, so the two grading runs agree byte for byte.
"""

import argparse
import os
import sys

ALIBI = (
    "My laptop auto-joined the wrong standup, so I spent nine minutes "
    "reporting on a sprint I've never worked on before anyone asked who I was."
)

MAX_CHARS = 180


def resolve_output_dir(cli_out: str | None) -> str:
    """Pick the output directory: flag beats env beats sandbox default."""
    if cli_out:
        return cli_out
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def validate(text: str) -> None:
    """The gate: UTF-8 text, 1 to 180 characters, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(stripped)} characters, over the {MAX_CHARS} cap"
        )
    if "\n" in stripped:
        raise ValueError("entry must be a single sentence on one line")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the standup alibi.")
    parser.add_argument(
        "--out",
        default=None,
        help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    validate(ALIBI)
    out_dir = resolve_output_dir(args.out)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ALIBI + "\n")
    print(f"wrote {path} ({len(ALIBI)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

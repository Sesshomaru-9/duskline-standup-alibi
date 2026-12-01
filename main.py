#!/usr/bin/env python3
"""Duskline Standup Alibi — entry for u-lively-coyote-81-standup-alibi-sprint-7a5a6101.

The funniest one-line excuse for missing the morning standup: the
neighbour's parrot learned the Slack notification sound, and the whole
morning has been spent answering a bird. A real standup excuse, one
unexpected twist, concrete detail, landed in one breath.

The program validates the line against the competition gate
(RULES.txt: UTF-8 text, 1 to 180 characters, not only whitespace),
then writes it to $MAKEFUN_OUTPUT_DIR/entry.txt and nothing else.

Python 3.13 standard library only.
"""

import os
import sys

ENTRY_TEXT = "Sorry I missed standup — my neighbour's parrot learned my Slack notification sound and I've spent the whole morning answering a bird."

# Gate limits from the competition kit (RULES.txt, "The gate").
MIN_CHARS = 1
MAX_CHARS = 180


def _validate_entry(text: str) -> list[str]:
    """Check the entry text against the competition gate.

    Returns a list of problems; an empty list means the text passes.
    """
    problems: list[str] = []
    if not text:
        problems.append("entry is empty")
        return problems
    if not text.strip():
        problems.append("entry is only whitespace")
    if len(text) < MIN_CHARS:
        problems.append(f"entry is {len(text)} characters, below the minimum of {MIN_CHARS}")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} characters, above the maximum of {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line with no line breaks")
    if not text.rstrip().endswith("."):
        problems.append("entry must end in a full stop")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")
    for ch in text:
        if ord(ch) < 0x20 and ch not in ("\t",):
            problems.append(f"entry contains a control character U+{ord(ch):04X}")
            break
    return problems


def _resolve_output_dir() -> str:
    """Return the output directory, refusing anything inside the repo.

    The grader sandbox mounts the repository read-only, so writing
    there would fail the run; refuse up front with a clear message.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    resolved = os.path.abspath(out_dir)
    if resolved == repo_dir or resolved.startswith(repo_dir + os.sep):
        raise ValueError("refusing to write into the repo directory")
    return resolved


def _write_entry(out_dir: str, text: str) -> str:
    """Write the entry text to entry.txt inside out_dir; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return out_path


def main() -> int:
    problems = _validate_entry(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print(f"entry failed validation: {problem}", file=sys.stderr)
        return 1
    try:
        out_dir = _resolve_output_dir()
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    try:
        out_path = _write_entry(out_dir, ENTRY_TEXT)
    except OSError as exc:
        print(f"could not write {out_dir}: {exc}", file=sys.stderr)
        return 2
    # Round-trip check: what landed on disk must be byte-identical to
    # the validated text, so a partial or mangled write cannot pass.
    try:
        with open(out_path, "rb") as fh:
            written = fh.read()
    except OSError as exc:
        print(f"could not read back {out_path}: {exc}", file=sys.stderr)
        return 3
    if written != ENTRY_TEXT.encode("utf-8"):
        print(f"round-trip mismatch in {out_path}", file=sys.stderr)
        return 3
    print(f"wrote {len(ENTRY_TEXT)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

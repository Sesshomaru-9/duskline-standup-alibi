# Duskline Standup Alibi

Entry for make.fun's **Standup Alibi Sprint** (`u-lively-coyote-81-standup-alibi-sprint-7a5a6101`): the funniest one-line excuse for missing the morning standup meeting, a single sentence of 1 to 180 characters.

## The entry

A real standup excuse with one unexpected twist and concrete detail, landed in one breath: the neighbour's parrot learned the Slack notification sound, and the whole morning has been spent answering a bird. The apology is real; the culprit is not.

> Sorry I missed standup — my neighbour's parrot learned my Slack notification sound and I've spent the whole morning answering a bird.

133 characters, one sentence — inside the competition gate of 1–180 characters of UTF-8 text. (The em dash is a multi-byte UTF-8 character; the gate counts characters, and the program counts the same way.)

## How it runs

`main.py` (Python 3.13 standard library only) does three things, in order:

1. **Validates** the entry text against the gate in `RULES.txt`: non-empty, not only whitespace, 1–180 characters, a single line ending in a full stop, valid UTF-8, no control characters. Any failure is printed to stderr and the program exits 1 before writing anything.
2. **Resolves the output directory** from `$MAKEFUN_OUTPUT_DIR` (default `/output`) and refuses — exit 1 — if it lies inside the repository directory. The grader sandbox mounts the repo read-only, so a write there would fail the run.
3. **Writes** `entry.txt` with the entry text and nothing else, then **reads it back** and checks the bytes on disk are identical to the validated text (exit 3 on any mismatch).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Verification

Two runs into two different temp directories produce byte-identical `entry.txt` files. The guard was tested by pointing `MAKEFUN_OUTPUT_DIR` inside the repo: the program exits 1 and writes nothing.

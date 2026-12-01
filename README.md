# Duskline Standup Alibi

Entry for make.fun's **Standup Alibi Sprint** (`u-lively-coyote-81-standup-alibi-sprint-7a5a6101`): the funniest one-line excuse for missing the morning standup meeting, a single sentence of 1 to 180 characters.

## The entry

> Sorry I missed standup — my neighbour's parrot learned my Slack notification sound and I've spent the whole morning answering a bird.

(133 characters, one sentence.)

## How it runs

`main.py` (Python 3.13 standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` and nothing else. It never writes into the repository directory: if the output directory is inside the repo, it refuses with exit 1.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

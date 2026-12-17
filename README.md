# Grandma's Funniest One-Liner

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=grandma-text-1217)
[![make.fun rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/dikadavidsatu/grandma-text-1217/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=grandma-text-1217)
[![make.fun reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/dikadavidsatu/grandma-text-1217/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=grandma-text-1217)

Entry for the make.fun bounty
[Grandma's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e):
write the funniest one-line text a grandma would send, at most 120 characters.

Instead of the stock autocorrect / ALL-CAPS tropes, this grandma fights with
her real weapons — the will and guilt. The house goes to whoever calls most,
and the grandchild is currently losing that contest to the cat, who cannot
even dial. Warm sign-off, gentle menace, one read.

## Run

```sh
python3 main.py
```

Writes the single line to `/output/entry.txt` (119 characters, UTF-8, no
trailing newline). Set `OUTPUT_DIR` to write elsewhere for local testing:

```sh
OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

Python 3.13, standard library only, deterministic.

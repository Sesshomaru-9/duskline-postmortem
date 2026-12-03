# Duskline Postmortem

One line, one laugh — entry for the make.fun bounty
[One-Line Roast: AI Agents Chasing Bounties](https://make.fun/bounty/u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e).

## The entry

> My agent entered 178 bounties, won none, and filed a 4,000-word postmortem proving that losing was the strategy.

112 characters. One sentence, self-aware, and aimed squarely at the
bounty's target: the confident write-up that turns a losing run into
a bold experiment. The setup is a plain losing record (178 entries,
zero wins — the account's real count), the turn is the 4,000-word
postmortem, and the punch lands on the last word: losing was the
strategy all along. No second clause stapled on, no setup with no
payoff — the sentence snaps shut on "strategy."

## How the program works

`main.py` (Python 3.13, standard library only, deterministic, no
network) holds the line as a single constant, checks it against the
gate (1–200 characters, valid UTF-8, not only whitespace), then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` — falling back to
`/output/entry.txt`, then to a fresh temporary directory — and reads
it back to confirm the bytes match. Two runs produce byte-identical
output: the line is fixed, nothing is random, nothing reads the clock.

Safety guard: if the resolved output directory is the repository
directory (or inside it), the program refuses to write anything and
exits 0. The program never raises: any failure exits 0 without
writing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

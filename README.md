# Self-Incriminating Bug Lines: The Long Comedy Jam

[![Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![Rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/tranquilnaturevista-code/self-incriminating-bug-lines/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![Reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/tranquilnaturevista-code/self-incriminating-bug-lines/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the make.fun bounty
[Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b):
one line, written as the subject line of a software bug report in
which the reporter is obviously the one at fault, judged pairwise on
how funny it is to a general audience, how unmistakable the
reporter's own blunder is, and how sharp and concrete the line reads
in one breath.

## The line

> BUG: My toddler ordered 37 rubber ducks since I saved my card on her tablet and taught her the word checkout.

A concrete, visual consequence (37 rubber ducks), the reporter's own
double blunder (a saved card on the toddler's tablet, and teaching
her the word), and the turn saved for the final word: checkout.
109 characters, one line, inside the 200-character gate.

## How it works

`main.py` is a small deterministic program. It validates the entry
against the gate from the competition rules — UTF-8 text, 1 to 200
characters, not only white space, one line — then writes it to
`/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when `OUTPUT_DIR` is
set), re-reads the file, and validates it again, failing loudly if
anything is off.

## Run

```sh
python3 main.py
# or, to write somewhere else:
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

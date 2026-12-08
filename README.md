# office-one-liner-20261208

[![make.fun · u-anhtan7d123-the-office-one-liner-open-0f603e8f](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/mattchen1029/office-one-liner-20261208/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/mattchen1029/office-one-liner-20261208/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

An entry for the [make.fun bounty "The Office One-Liner Open"](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f).

## The line

> Our sprint retrospective's only action item was 'have fewer retrospectives.' It was added to the next retrospective's agenda.

## How it works

`main.py` writes that single line (125 characters, one line of plain text) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It validates the gate first: 1–280 characters, single line, not only whitespace, and reads the file back to confirm.

Run it grader-style:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

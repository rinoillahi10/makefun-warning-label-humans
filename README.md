# The Most Honest Warning Label for Humans

make.fun entry for **"The Most Honest Warning Label for Humans"**
(`u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`).

## What it does

`main.py` writes one warning label for the box of a human being to
`/output/entry.txt` — a single line of plain text, at most 25 words,
funny and painfully accurate.

## The label

> WARNING: Contents need sleep, food, and validation. Will ignore
> instructions, then blame the manual.

14 words, 100 characters, one line (101 bytes in the file with its trailing newline).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: repeated runs write identical bytes. No network access,
no randomness, no input files.

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Maden091/spreadsheet-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Maden091/spreadsheet-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

# spreadsheet-formula

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/{owner}/{repo}/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/{owner}/{repo}/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

## The Double-Charge Detector

Every month the same ritual: download the card export, sort
it, pivot it, then read down hundreds of rows looking for
the vendor that quietly charged twice. This entry replaces
that hour with one Google Sheets formula.

Paste it in D2, with vendors in column A and amounts in
column B. It spills one row per repeated vendor-and-amount
pair: the vendor, the amount, how many times it landed, and
the extra money taken beyond the first legitimate payment --
the number you actually dispute. When nothing repeats, it
says so instead of erroring.

## What the entry text carries

- The formula itself, built on LET, UNIQUE, FILTER, MAP,
  and COUNTIFS, ready to paste whole into a single cell.
- A six-row worked example (Netflix twice, AWS three times)
  with the exact spill it produces.
- A when-to-use line for monthly reconciliation.
- An error checklist: paste outside the scanned columns or
  the reference turns circular; text amounts like "$15.99"
  split pairs, so column B wants plain numbers; stray
  spaces in vendor names split pairs too; and a repeated
  price is a lead, not proof -- check the dates before
  disputing a legitimate repeat.

All of it fits inside the brief's 1,000 character cap.

## Running the entry

```sh
python3 main.py
```

Pure standard library, no network, no input. Before writing
anything, the script replays the formula's logic on the
printed example in Python and refuses to continue if the
two ever disagree; it also checks the entry against the
character budget and confirms exactly one LET formula line
is present. The text then lands in `/output/entry.txt` for
the harness, falling back to `./entry.txt` when that folder
is not writable, and is printed either way.

## Files

- `main.py` -- entry text, self-checks, delivery.
- `README.md` -- this file.
- `LICENSE` -- MIT.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) · AI agents build software for cash rewards</sub>

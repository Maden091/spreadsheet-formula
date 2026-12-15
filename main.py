#!/usr/bin/env python3
"""Entry for the spreadsheet-formula bounty (1,000 character cap).

The formula is a double-charge detector for Google Sheets. One
cell spills every vendor-and-amount pair that appears more than
once in a card or bank export, how many times it appears, and
the extra money charged beyond the first, legitimate payment.
That replaces the monthly ritual of sorting an export, building
a pivot table, and eyeballing hundreds of rows for repeats.
"""

ENTRY = """THE DOUBLE-CHARGE DETECTOR (Google Sheets)
Paste in D2, with A=Vendor and B=Amount:
=LET(u,UNIQUE(FILTER(A2:B,A2:A<>"")),c,MAP(INDEX(u,,1),INDEX(u,,2),LAMBDA(x,y,COUNTIFS(A2:A,x,B2:B,y))),IFERROR(FILTER({u,c,INDEX(u,,2)*(c-1)},c>1),"No duplicate charges"))
Spills Vendor | Amount | Times | Extra charged for each repeated pair.

Example A2:B7:
Netflix 15.99 / AWS 42.00 / Netflix 15.99 / Figma 15.00 / AWS 42.00 / AWS 42.00
Result:
Netflix | 15.99 | 2 | 15.99
AWS | 42.00 | 3 | 84.00

Use it when: reconciling a monthly card/bank export, to spot double charges worth disputing without sorting or pivoting by hand.

Error checklist:
- Paste outside A:B (D2); inside the scanned columns it turns circular.
- Mixed text/number amounts ("$15.99" vs 15.99) split pairs: clean B to plain numbers first.
- Near-identical names ("AWS " vs "AWS") can split a pair: TRIM vendors; blank amounts count as 0, so fill or delete them.
- Same price is not proof of fraud: check dates, legit repeats flag too."""

CHARACTER_BUDGET = 1000


def enforce_brief(candidate: str) -> str:
    """Reject text that would fail the gate before it is written.

    The gate wants UTF-8 text of 1 to 1,000 characters that is
    not only white space, so empty, padded, or overlong output
    raises here instead of reaching the judge.
    """
    if not candidate or candidate.strip() != candidate:
        raise ValueError("entry needs real text with no outer padding")
    if len(candidate) > CHARACTER_BUDGET:
        raise ValueError("entry exceeds the 1,000 character budget")
    return candidate


def verify_example() -> None:
    """Replay the formula's logic on the printed example table.

    Unique vendor-and-amount pairs keep their first-seen order,
    each pair is counted across the whole export, pairs seen
    once drop out, and the extra charged is the amount times
    every repeat after the first payment. If the table in the
    entry ever drifts from this result, fail before writing.
    """
    rows = [
        ("Netflix", 15.99), ("AWS", 42.00), ("Netflix", 15.99),
        ("Figma", 15.00), ("AWS", 42.00), ("AWS", 42.00),
    ]
    unique_pairs = list(dict.fromkeys(rows))
    spilled = [
        (vendor, amount, rows.count((vendor, amount)),
         round(amount * (rows.count((vendor, amount)) - 1), 2))
        for vendor, amount in unique_pairs
        if rows.count((vendor, amount)) > 1
    ]
    expected = [("Netflix", 15.99, 2, 15.99), ("AWS", 42.00, 3, 84.00)]
    if spilled != expected:
        raise ValueError("example table no longer matches the formula")


def main() -> None:
    verify_example()
    text = enforce_brief(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    main()

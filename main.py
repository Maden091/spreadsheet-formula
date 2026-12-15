from __future__ import annotations

from datetime import date
from pathlib import Path

ENTRY_TEXT = """\
**Invoice Chase List: 1 Formula, 1 Hour Saved Every Monday**

**Formula (paste in F2):**
```
=LET(r,FILTER(HSTACK(A2:C,TODAY()-C2:C),A2:A<>"",D2:D<>"Paid",C2:C<=TODAY()+7),s,SORT(r,4,0),VSTACK({"Client","Amount","Due","Days Late (- = due soon)"},s,{"TOTAL TO CHASE",SUM(INDEX(s,,2)),"",""}))
```

**Example (TODAY = 2026-12-15):**
Input A2:D5: Acme | 1200 | 2026-12-10 | Sent; Beta | 800 | 2026-12-18 | Sent; Gamma | 500 | 2026-12-01 | Paid; Delta | 400 | 2026-12-25 | Sent
Spill F2:I5:
Client | Amount | Due | Days Late (- = due soon)
Acme | 1200 | 2026-12-10 | 5
Beta | 800 | 2026-12-18 | -3
TOTAL TO CHASE | 2000 | |

**When to use:**
Every Monday morning instead of manually filtering, sorting, and summing unpaid invoices.

**Error checklist:**
- Dates in C2:C must be real date values, not text.
- Status must be exact `"Paid"` (case/spaces matter).
- Paste outside `A:D` (e.g. `F2`) to avoid `#REF!`.
- `TODAY()` uses sheet timezone (File > Settings).
"""


def build_entry() -> str:
    return ENTRY_TEXT.strip() + "\n"


def write_output(text: str) -> Path:
    output_dir = Path("/output")
    target = output_dir / "entry.txt" if output_dir.exists() else Path("entry.txt")
    target.write_text(text, encoding="utf-8")
    return target


def self_check(entry: str) -> None:
    """Verify example spill logic and entry length constraints."""
    if not (1 <= len(entry) <= 1000):
        raise ValueError(f"Entry length {len(entry)} outside 1..1000")

    today = date(2026, 12, 15)
    rows = [
        ("Acme", 1200, date(2026, 12, 10), "Sent"),
        ("Beta", 800, date(2026, 12, 18), "Sent"),
        ("Gamma", 500, date(2026, 12, 1), "Paid"),
        ("Delta", 400, date(2026, 12, 25), "Sent"),
    ]
    chase = [
        (client, amount, due, (today - due).days)
        for client, amount, due, status in rows
        if status != "Paid" and (due - today).days <= 7
    ]
    chase.sort(key=lambda r: r[3], reverse=True)
    assert [(r[0], r[3]) for r in chase] == [("Acme", 5), ("Beta", -3)]
    assert sum(r[1] for r in chase) == 2000


def main() -> int:
    entry = build_entry()
    self_check(entry)
    target = write_output(entry)
    print(f"Wrote {target} ({len(entry)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

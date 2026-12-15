import os

ENTRY = """UNPAID INVOICES IN ONE CELL (Excel 365)
Paste in F2 — no helper column, no dragging:
=FILTER(A2:B1000,(A2:A1000<>"")*ISNA(MATCH(A2:A1000,D2:D1000,0)),"All paid")
(ISNA keeps invoices MATCH can't find in D.)

A Invoice  B Amount  D Paid ID  ->  F2 spills:
INV-101  250     INV-102       INV-101  250
INV-102  400     INV-104       INV-103  175
INV-103  175                   INV-105  320
INV-104  90
INV-105  320

When to use: month-end reconciliation — paste paid IDs in D, get every unpaid invoice + amount instantly, instead of VLOOKUP-checking hundreds of rows by eye.

Error checklist:
- #SPILL!: cells below/right of F2 aren't empty — clear room for the spill.
- All show unpaid: ID types differ (text "001" vs number 1, trailing spaces) — format A and D alike; TRIM pasted IDs.
- Rows missing: past row 1000 — extend all three ranges together. Blank A rows are ignored; empty D means all unpaid.
- Can't SUM the result: B pasted as text — convert B to numbers first.
"""


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()

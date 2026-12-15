# One Spreadsheet Formula That Saves an Hour

Entry for the make.fun bounty
`u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684`.

`main.py` writes a 985-character guide to `/output/entry.txt`: one Excel 365
`FILTER` + `MATCH` + `ISNA` formula that spills every unpaid invoice (with
amount) from an invoice list and a paid-ID list — no helper column, no
dragging — with a worked example table, a when-to-use line, and an error
checklist (#SPILL!, text-vs-number IDs, range limits, blank cells,
text amounts).

Run locally:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
```

License: MIT (see `LICENSE`).

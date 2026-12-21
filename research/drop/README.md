# Drop folder for source files (brief 457r)

Put any file you can get here. One folder, no sorting needed.

## How

1. Open `WANTED.csv` (or run `python3 project/tools/drop_status.py`). Each row is one file: a code (D01 ...), the expected file name, what it is, where to get it, and the ledger rows it settles.
2. Save the file in this folder. Name it with the expected name, or just start the name with the code (`D05 ofgem.xlsx` works). The extension does not matter.
3. Commit and push, or attach to the chat. Agent 5 then reads each file, quotes the passage or cell, hashes it and updates the ledger.
4. Cannot get one? Skip it. If you want, say so in the chat and the row stays open with that reason.

## Priority

- **1** settles the most rows or a headline figure (D01 to D06).
- **2** settles one or two register or bibliography rows (D07 to D17).
- **3** bibliography entries with no record (D18 to D21): even a title page is enough.
- **4** (P01 to P34) the papers behind the 45 parked paper rows. Not needed until the papers are rebuilt; drop them only if they are to hand.

## Notes

- `python3 project/tools/drop_status.py` lists present and missing; `--write` saves `STATUS.md` here.
- Files here are the author's own copies; the repository keeps them, agent 5 hashes them. Do not put anything paywalled where it would be published (the repository is private to the agents).
- Still open from the brief: the pack file not in the manifest. Say in the chat whether it should be added.
- The seven public pages are not yours: they are 465r (the reader).

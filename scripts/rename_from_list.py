# /// script
# requires-python = ">=3.12"
# ///
import csv
from pathlib import Path

DRY_RUN = True
FOLDER = Path("to_rename")
RENAME_LIST = Path("rename_list.csv")  # columns: old,new

with RENAME_LIST.open(encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        old = FOLDER / row["old"].strip()
        new = FOLDER / row["new"].strip()
        if not old.exists():
            print(f"[MISSING] {old.name}")
        elif new.exists():
            print(f"[SKIPPED] {new.name} already exists")
        elif DRY_RUN:
            print(f"[PREVIEW] {old.name} -> {new.name}")
        else:
            old.rename(new)
            print(f"[DONE] {old.name} -> {new.name}")

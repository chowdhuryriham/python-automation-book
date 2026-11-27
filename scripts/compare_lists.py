# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=3.1", "openpyxl"]
# ///
import pandas as pd

KEY = "CustomerID"
VALUE = "Balance"
old = pd.read_excel("January.xlsx")
new = pd.read_excel("February.xlsx")

both = old.merge(new, on=KEY, how="outer",
                 suffixes=("_old", "_new"), indicator=True)
added = both[both["_merge"] == "right_only"]
removed = both[both["_merge"] == "left_only"]
kept = both[both["_merge"] == "both"]
changed = kept[kept[f"{VALUE}_old"] != kept[f"{VALUE}_new"]]

with pd.ExcelWriter("Changes.xlsx") as xw:
    added.to_excel(xw, sheet_name="Added", index=False)
    removed.to_excel(xw, sheet_name="Removed", index=False)
    changed.to_excel(xw, sheet_name="Changed", index=False)
print(f"Added {len(added)}, removed {len(removed)}, "
      f"changed {len(changed)} -> Changes.xlsx")

# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=3.1", "openpyxl"]
# ///
from pathlib import Path

import pandas as pd

SOURCE = Path("Budget.xlsx")
OUT = Path("Budget_All_Tabs.xlsx")

# sheet_name=None reads every tab into a {name: table} dict
tabs = pd.read_excel(SOURCE, sheet_name=None)
frames = [df.assign(Tab=name) for name, df in tabs.items()]
combined = pd.concat(frames, ignore_index=True)
combined.to_excel(OUT, index=False)
print(f"Combined {len(tabs)} tabs, {len(combined)} rows -> {OUT}")

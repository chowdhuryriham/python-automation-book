# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=3.1", "openpyxl"]
# ///
import re
from pathlib import Path

import pandas as pd

SOURCE = Path("Sales.xlsx")
COLUMN = "Region"
OUT_DIR = Path("by_region")

OUT_DIR.mkdir(exist_ok=True)
df = pd.read_excel(SOURCE)
for value, part in df.groupby(COLUMN):
    safe = re.sub(r"[^\w-]+", "_", str(value)).strip("_")
    out = OUT_DIR / f"{SOURCE.stem}_{safe}.xlsx"
    part.to_excel(out, index=False)
    print(f"{out.name}: {len(part)} rows")

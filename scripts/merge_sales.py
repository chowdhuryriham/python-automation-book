# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas>=3.1", "openpyxl"]
# ///
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

RAW_DIR = Path("raw_sales")
OUT_XLSX = Path("Master_Sales_Report.xlsx")
COLUMNS = ["OrderID", "Region", "Product", "Qty", "UnitPrice"]


def tidy_headers(df: pd.DataFrame) -> pd.DataFrame:
    # "Order ID", "order_id" and "orderid" all become OrderID
    lookup = {c.lower(): c for c in COLUMNS}
    clean = {}
    for col in df.columns:
        key = col.strip().replace(" ", "").replace("_", "")
        clean[col] = lookup.get(key.lower(), col.strip())
    return df.rename(columns=clean)


def build_report(raw_dir: Path, out_file: Path) -> None:
    files = sorted(raw_dir.glob("*.csv"))
    if not files:
        raise FileNotFoundError(f"No CSV files in {raw_dir}")

    frames = [tidy_headers(pd.read_csv(f)) for f in files]
    df = pd.concat(frames, ignore_index=True)

    # Clean text, drop repeated orders, add revenue
    df["Region"] = df["Region"].str.strip().str.title()
    df["Product"] = df["Product"].str.strip()
    df = df.drop_duplicates(subset=["OrderID"])
    df = df.assign(Revenue=pd.col("Qty") * pd.col("UnitPrice"))

    summary = (
        df.groupby("Region", as_index=False)
        .agg(
            Orders=("OrderID", "count"),
            Units=("Qty", "sum"),
            Revenue=("Revenue", "sum"),
        )
        .sort_values("Revenue", ascending=False)
    )

    with pd.ExcelWriter(out_file, engine="openpyxl") as xw:
        summary.to_excel(xw, sheet_name="Summary", index=False)
        df.to_excel(xw, sheet_name="Clean Orders", index=False)

    style_summary(out_file)
    print(f"Saved {out_file}: {len(df)} orders "
          f"from {len(files)} files")


def style_summary(out_file: Path) -> None:
    wb = load_workbook(out_file)
    ws = wb["Summary"]
    for cell in ws[1]:
        cell.fill = PatternFill("solid", fgColor="1F2937")
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(horizontal="center")

    last = ws.max_row
    total = last + 1
    ws[f"A{total}"] = "TOTAL"
    for col in ("B", "C", "D"):
        ws[f"{col}{total}"] = f"=SUM({col}2:{col}{last})"
    for col in ("A", "B", "C", "D"):
        ws[f"{col}{total}"].font = Font(bold=True)
    for row in range(2, total + 1):
        ws[f"D{row}"].number_format = "$#,##0.00"

    # Widen columns so Excel never shows ####
    for col in ws.columns:
        longest = max(len(str(c.value or "")) for c in col)
        letter = col[0].column_letter
        ws.column_dimensions[letter].width = min(longest + 4, 32)
    wb.save(out_file)


if __name__ == "__main__":
    build_report(RAW_DIR, OUT_XLSX)

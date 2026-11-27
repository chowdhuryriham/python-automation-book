# /// script
# requires-python = ">=3.12"
# dependencies = ["pypdf"]
# ///
import csv
import re
from pathlib import Path

from pypdf import PdfReader

INV_RE = re.compile(
    r"Invoice\s*(?:No\.?|#)?:?\s*([A-Z0-9-]+)", re.IGNORECASE)
TOTAL_RE = re.compile(
    r"Total\s*(?:Due)?:?\s*\$\s*([\d,]+\.\d{2})", re.IGNORECASE)
FIELDS = ["File", "Pages", "InvoiceNumber", "TotalUSD"]


def read_pdf_text(path: Path) -> tuple[str, int]:
    reader = PdfReader(path)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages), len(reader.pages)


def extract_invoice_table(folder: Path, out_csv: Path) -> None:
    rows = []
    for pdf_path in sorted(folder.glob("*.pdf")):
        text, pages = read_pdf_text(pdf_path)
        row = {"File": pdf_path.name, "Pages": pages}
        if not text.strip():
            # A scanned photo: there is no text to read
            row["InvoiceNumber"] = "NEEDS_OCR"
            row["TotalUSD"] = ""
        else:
            inv = INV_RE.search(text)
            total = TOTAL_RE.search(text)
            row["InvoiceNumber"] = (
                inv.group(1) if inv else "CHECK_MANUALLY")
            row["TotalUSD"] = (
                total.group(1).replace(",", "") if total else "")
        rows.append(row)

    with out_csv.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Extracted {len(rows)} invoices to {out_csv}")


if __name__ == "__main__":
    extract_invoice_table(Path("invoices"),
                          Path("invoice_tracker.csv"))

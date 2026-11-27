# /// script
# requires-python = ">=3.12"
# dependencies = ["pypdf", "pandas>=3.1", "openpyxl"]
# ///
import logging
import re
import shutil
from datetime import datetime
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

DRY_RUN = True
INBOX = Path("inbox_invoices")
ARCHIVE = Path("processed_invoices")
LEDGER = Path("Invoice_Master_Ledger.xlsx")

INV_RE = re.compile(
    r"Invoice\s*(?:No\.?|#)?:?\s*([A-Z0-9-]+)", re.IGNORECASE)
AMT_RE = re.compile(
    r"Total\s*(?:Due)?:?\s*\$\s*([\d,]+\.\d{2})", re.IGNORECASE)

logging.basicConfig(
    filename="invoice_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def read_invoice(path: Path) -> dict:
    reader = PdfReader(path)
    text = "\n".join(p.extract_text() or "" for p in reader.pages)
    inv = INV_RE.search(text)
    amt = AMT_RE.search(text)
    if not text.strip():
        number = "NEEDS_OCR"  # scanned photo, no text
    else:
        number = inv.group(1) if inv else "MANUAL_CHECK"
    return {
        "ProcessedDate": datetime.now().strftime("%Y-%m-%d"),
        "FileName": path.name,
        "InvoiceNo": number,
        "AmountUSD": (float(amt.group(1).replace(",", ""))
                      if amt else None),
    }


def archive_path(name: str) -> Path:
    target = ARCHIVE / name
    stamp = datetime.now().strftime("%H%M%S")
    return target.with_stem(f"{target.stem}_{stamp}") \
        if target.exists() else target


def process_inbox() -> int:
    INBOX.mkdir(exist_ok=True)
    ARCHIVE.mkdir(exist_ok=True)
    rows, done = [], []
    for pdf_path in sorted(INBOX.glob("*.pdf")):
        try:
            rows.append(read_invoice(pdf_path))
            done.append(pdf_path)
        except Exception as exc:
            logging.error("Failed on %s: %s", pdf_path.name, exc)
    if not rows:
        logging.info("Inbox empty. Nothing to process.")
        return 0
    if DRY_RUN:
        for row in rows:
            print(f"[PREVIEW] {row}")
        return len(rows)

    # 1) Save the ledger FIRST. If Excel has it open, this
    #    fails and no PDF is moved, so nothing is lost.
    new = pd.DataFrame(rows)
    if LEDGER.exists():
        new = pd.concat([pd.read_excel(LEDGER), new],
                        ignore_index=True)
    new = new.drop_duplicates(subset=["FileName", "InvoiceNo"])
    new.to_excel(LEDGER, index=False)

    # 2) Only now archive the PDFs we recorded
    for pdf_path in done:
        shutil.move(pdf_path, archive_path(pdf_path.name))
        logging.info("Processed and archived %s", pdf_path.name)
    print(f"Recorded {len(rows)} invoice(s). "
          f"Ledger now has {len(new)} rows.")
    return len(rows)


if __name__ == "__main__":
    process_inbox()

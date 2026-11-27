# /// script
# requires-python = ">=3.12"
# dependencies = ["pypdf"]
# ///
from pathlib import Path

from pypdf import PdfWriter


def merge_pdfs(input_dir: Path, output_pdf: Path) -> None:
    pdfs = sorted(input_dir.glob("*.pdf"))
    if not pdfs:
        raise FileNotFoundError(f"No PDFs found in {input_dir}")
    writer = PdfWriter()
    for pdf_path in pdfs:
        writer.append(pdf_path)
        print(f"Added: {pdf_path.name}")
    with output_pdf.open("wb") as fh:
        writer.write(fh)
    print(f"Combined {len(pdfs)} files into {output_pdf.name}")


if __name__ == "__main__":
    merge_pdfs(Path("receipts"), Path("Expense_Packet.pdf"))

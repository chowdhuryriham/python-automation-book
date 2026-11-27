# /// script
# requires-python = ">=3.12"
# dependencies = ["pypdf"]
# ///
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def split_pdf(source: Path, out_dir: Path) -> int:
    out_dir.mkdir(exist_ok=True)
    reader = PdfReader(source)
    for number, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        out = out_dir / f"{source.stem}_page_{number:03}.pdf"
        with out.open("wb") as fh:
            writer.write(fh)
    return len(reader.pages)


if __name__ == "__main__":
    count = split_pdf(Path("statements.pdf"), Path("pages"))
    print(f"Saved {count} single-page PDFs")

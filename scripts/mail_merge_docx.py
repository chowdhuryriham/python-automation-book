# /// script
# requires-python = ">=3.12"
# dependencies = ["python-docx"]
# ///
import csv
from pathlib import Path

from docx import Document

TEMPLATE = Path("welcome_template.docx")
CONTACTS = Path("contacts.csv")
OUT_DIR = Path("letters")


def all_paragraphs(doc):
    yield from doc.paragraphs
    for table in doc.tables:  # placeholders inside tables too
        for row in table.rows:
            for cell in row.cells:
                yield from cell.paragraphs


def fill_template(template: Path, contacts: Path,
                  out_dir: Path) -> int:
    out_dir.mkdir(exist_ok=True)
    created = 0
    with contacts.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            doc = Document(template)
            values = {
                "{{NAME}}": row["Name"],
                "{{PLAN}}": row["Plan"],
                "{{START_DATE}}": row["StartDate"],
            }
            for para in all_paragraphs(doc):
                for token, value in values.items():
                    if token in para.text:
                        new = para.text.replace(token, value)
                        para.text = new
            safe = row["Name"].strip().replace(" ", "_")
            doc.save(out_dir / f"Welcome_{safe}.docx")
            created += 1
    return created


if __name__ == "__main__":
    made = fill_template(TEMPLATE, CONTACTS, OUT_DIR)
    print(f"Created {made} letters in {OUT_DIR}")

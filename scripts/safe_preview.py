# /// script
# requires-python = ">=3.12"
# ///
from pathlib import Path

DRY_RUN = True  # Change to False after checking the preview
folder = Path.home() / "Desktop" / "test_invoices"

for pdf in sorted(folder.glob("*.pdf")):
    clean_name = pdf.stem.strip().replace(" ", "_") + ".pdf"
    target = pdf.with_name(clean_name)
    if target == pdf:
        continue  # name is already clean
    if DRY_RUN:
        print(f"[PREVIEW] {pdf.name} -> {target.name}")
        continue
    try:
        pdf.rename(target)
        print(f"[DONE] Renamed: {target.name}")
    except PermissionError:
        print(f"[SKIPPED] Open in another app: {pdf.name}")

# /// script
# requires-python = ">=3.12"
# ///
import shutil
from pathlib import Path

DRY_RUN = True
SOURCE_DIR = Path.home() / "Downloads"

RULES = {
    "Spreadsheets": {".xlsx", ".xls", ".csv"},
    "PDFs": {".pdf"},
    "Documents": {".docx", ".doc", ".txt", ".md"},
    "Images": {".png", ".jpg", ".jpeg", ".webp"},
    "Archives": {".zip", ".tar", ".gz"},
}


def category_for(ext: str) -> str | None:
    for category, extensions in RULES.items():
        if ext in extensions:
            return category
    return None  # unknown types stay where they are


def unique_destination(dest_dir: Path, name: str) -> Path:
    candidate = dest_dir / name
    stem, suffix = Path(name).stem, Path(name).suffix
    counter = 1
    while candidate.exists():
        candidate = dest_dir / f"{stem}_{counter}{suffix}"
        counter += 1
    return candidate


def sort_folder(folder: Path) -> None:
    moved = 0
    for item in sorted(folder.iterdir()):
        if not item.is_file() or item.name.startswith("."):
            continue
        category = category_for(item.suffix.lower())
        if category is None:
            continue
        dest_dir = folder / category
        dest = unique_destination(dest_dir, item.name)
        if DRY_RUN:
            print(f"[PREVIEW] {item.name} -> {category}/")
            continue
        dest_dir.mkdir(exist_ok=True)
        shutil.move(item, dest)
        moved += 1
    print(f"Finished. Files moved: {moved} (DRY_RUN={DRY_RUN})")


if __name__ == "__main__":
    sort_folder(SOURCE_DIR)

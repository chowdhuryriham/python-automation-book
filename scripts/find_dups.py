# /// script
# requires-python = ">=3.12"
# ///
from hashlib import file_digest
from pathlib import Path


def find_duplicates(root: Path) -> dict[str, list[Path]]:
    groups: dict[str, list[Path]] = {}
    for path in root.rglob("*"):
        if not path.is_file() or path.stat().st_size == 0:
            continue
        with path.open("rb") as fh:
            digest = file_digest(fh, "sha256").hexdigest()
        groups.setdefault(digest, []).append(path)
    return {h: p for h, p in groups.items() if len(p) > 1}


if __name__ == "__main__":
    dups = find_duplicates(Path.home() / "Documents")
    for files in dups.values():
        size = files[0].stat().st_size
        print(f"{len(files)} copies, {size:,} bytes each:")
        for f in files:
            print(f"    {f}")

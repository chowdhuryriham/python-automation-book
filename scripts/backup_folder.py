# /// script
# requires-python = ">=3.12"
# ///
import shutil
from datetime import datetime
from pathlib import Path

DRY_RUN = True
SOURCE = Path.home() / "Documents" / "Contracts"
BACKUP_DIR = Path.home() / "Backups"
KEEP = 7  # how many backups to keep

BACKUP_DIR.mkdir(exist_ok=True)
stamp = datetime.now().strftime("%Y-%m-%d_%H%M")
target = BACKUP_DIR / f"{SOURCE.name}_{stamp}"

if DRY_RUN:
    print(f"[PREVIEW] Would zip {SOURCE} -> {target}.zip")
else:
    shutil.make_archive(str(target), "zip", SOURCE)
    print(f"[DONE] Saved {target}.zip")

# Remove only our own oldest backups, beyond the newest KEEP
ours = sorted(BACKUP_DIR.glob(f"{SOURCE.name}_*.zip"))
for old in ours[:-KEEP]:
    if DRY_RUN:
        print(f"[PREVIEW] Would delete old backup {old.name}")
    else:
        old.unlink()
        print(f"[DELETED] {old.name}")

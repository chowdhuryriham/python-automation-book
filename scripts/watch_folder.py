# /// script
# requires-python = ">=3.12"
# dependencies = ["watchdog"]
# ///
import time
from pathlib import Path

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

WATCH_DIR = Path("inbox_invoices")
PARTIAL = {".crdownload", ".part", ".tmp"}


class NewFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        path = Path(event.src_path)
        if event.is_directory or path.suffix in PARTIAL:
            return
        time.sleep(2)  # let the file finish copying
        print(f"New file arrived: {path.name}")
        # Call your own function here, for example:
        # process_inbox()


if __name__ == "__main__":
    WATCH_DIR.mkdir(exist_ok=True)
    observer = Observer()
    observer.schedule(NewFileHandler(), str(WATCH_DIR))
    observer.start()
    print(f"Watching {WATCH_DIR}. Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

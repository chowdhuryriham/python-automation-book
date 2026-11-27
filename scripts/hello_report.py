# /// script
# requires-python = ">=3.12"
# dependencies = ["rich"]
# ///
from datetime import datetime

from rich.console import Console

console = Console()
today = datetime.now().strftime("%A, %B %d, %Y")
console.print("[bold green]Setup verified![/bold green]")
console.print(f"Ready to automate on {today}.")

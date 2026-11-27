# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx", "python-dotenv"]
# ///
import os
from pathlib import Path

import httpx
from dotenv import load_dotenv

# Read the .env file that sits next to this script
load_dotenv(Path(__file__).with_name(".env"))


def send_alert(text: str) -> None:
    url = os.environ["WEBHOOK_URL"]
    # Slack reads "text"; Discord reads "content"
    key = "content" if "discord" in url else "text"
    resp = httpx.post(url, json={key: text}, timeout=10)
    resp.raise_for_status()


if __name__ == "__main__":
    send_alert("Daily invoice script finished: 0 errors.")

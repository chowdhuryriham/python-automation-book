# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright"]
# ///
# First time only, run:
#   uv run --with playwright playwright install chromium
from playwright.sync_api import sync_playwright


def read_headlines(url: str) -> list[str]:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=30_000)
        # Wait until the data you need is actually on screen
        page.locator("h1, h2").first.wait_for()
        texts = page.locator("h1, h2").all_inner_texts()
        browser.close()
    return [t.strip() for t in texts if t.strip()]


if __name__ == "__main__":
    titles = read_headlines("https://quotes.toscrape.com/js/")
    for n, title in enumerate(titles, start=1):
        print(f"{n}. {title}")

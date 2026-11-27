# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx", "beautifulsoup4"]
# ///
import csv
import time

import httpx
from bs4 import BeautifulSoup

# A practice site built for learning to scrape
BASE = "https://books.toscrape.com/catalogue/page-{}.html"


def scrape(pages: int) -> list[dict]:
    rows = []
    with httpx.Client(timeout=15.0) as client:
        for n in range(1, pages + 1):
            resp = client.get(BASE.format(n))
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "html.parser")
            for book in soup.select("article.product_pod"):
                rows.append({
                    "Title": book.h3.a["title"],
                    "Price": book.select_one(".price_color").text,
                })
            time.sleep(1.5)  # be polite to the server
    return rows


if __name__ == "__main__":
    books = scrape(pages=2)
    with open("books.csv", "w", newline="",
              encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["Title", "Price"])
        writer.writeheader()
        writer.writerows(books)
    print(f"Saved {len(books)} books to books.csv")

# Python Automation for Non-Programmers — Companion Code

All **22 ready-to-run scripts** from the book *Python Automation for Non-Programmers: Practical Scripts for Excel, PDFs, Emails, Files and Web Tasks* (2027 Edition) by **Riham Chowdhury & Fahim Azmol**.

**Website:** https://chowdhuryriham.github.io/python-automation-book/
**Get the book:** [search on Amazon](https://www.amazon.com/s?k=Python+Automation+for+Non-Programmers+Riham+Chowdhury)
**Free 3-page sample (PDF):** [samples/Python-Automation_free-3-page-sample.pdf](samples/Python-Automation_free-3-page-sample.pdf), free to print for personal, family and classroom use.

---

## Download everything (no Git needed)

1. Press the green **Code** button at the top of this page, then **Download ZIP**,
   or use this direct link: [python-automation-book-main.zip](https://github.com/chowdhuryriham/python-automation-book/archive/refs/heads/main.zip)
2. Unzip it and copy the `scripts` folder into your `office-scripts` folder (Chapter 1).

## Run a script

You only need **uv** (Chapter 1 shows how to install it in one line). Each script lists the libraries it needs at the top, so uv installs them for you:

```
uv run hello_report.py
```

The first run of a script takes a few seconds while uv downloads its libraries; after that it starts instantly.

> **Practice on copies, always.** Several scripts rename, move, delete or send things. Point a new script at a test folder with a few copied files first, exactly as the book shows.

## The scripts

| Script | What it does | Chapter | Book page |
|---|---|---|---|
| [hello_report.py](scripts/hello_report.py) | Your first self-contained uv script | 1 · Your 10-Minute Setup | 9 |
| [safe_preview.py](scripts/safe_preview.py) | The seven building blocks in one safe script | 2 · The 20% of Python You Need | 13 |
| [sort_downloads.py](scripts/sort_downloads.py) | Safe, collision-proof folder organizer | 3 · Taming Messy Folders | 15 |
| [find_dups.py](scripts/find_dups.py) | Spot exact duplicate files across subfolders | 3 · Taming Messy Folders | 17 |
| [watch_folder.py](scripts/watch_folder.py) | Run code the moment a file arrives | 3 · Taming Messy Folders | 18 |
| [merge_sales.py](scripts/merge_sales.py) | Combine CSVs into a styled Excel workbook | 4 · Excel and CSV Automation | 22 |
| [merge_pdfs.py](scripts/merge_pdfs.py) | Combine every PDF in a folder | 5 · PDF Wrangling | 26 |
| [split_pdf.py](scripts/split_pdf.py) | One file per page | 5 · PDF Wrangling | 27 |
| [extract_invoices.py](scripts/extract_invoices.py) | Invoice fields from 100 PDFs in seconds | 5 · PDF Wrangling | 28 |
| [send_report.py](scripts/send_report.py) | Email a file over a secure connection | 6 · Emails and Instant Alerts | 32 |
| [chat_alert.py](scripts/chat_alert.py) | Post a message to Slack or Discord | 6 · Emails and Instant Alerts | 34 |
| [fetch_rates.py](scripts/fetch_rates.py) | Live currency rates in a few lines | 7 · Pulling Data from the Web | 36 |
| [scrape_books.py](scripts/scrape_books.py) | Turn a web page into a CSV | 7 · Pulling Data from the Web | 36 |
| [browser_pull.py](scripts/browser_pull.py) | Read a page the way a person sees it | 7 · Pulling Data from the Web | 38 |
| [batch_images.py](scripts/batch_images.py) | Fix, resize and compress product photos | 8 · Images and Word Documents in Bulk | 40 |
| [mail_merge_docx.py](scripts/mail_merge_docx.py) | A mail merge for Word, without Word | 8 · Images and Word Documents in Bulk | 42 |
| [invoice_autopilot.py](scripts/invoice_autopilot.py) | End-to-end invoice intake pipeline | 10 · Your Scripts on Autopilot | 49 |
| [rename_from_list.py](scripts/rename_from_list.py) | Rename files from an old,new list | 11 · Five Quick Wins | 54 |
| [combine_tabs.py](scripts/combine_tabs.py) | Stack all tabs into one sheet | 11 · Five Quick Wins | 55 |
| [compare_lists.py](scripts/compare_lists.py) | Added, removed and changed rows | 11 · Five Quick Wins | 56 |
| [split_by_column.py](scripts/split_by_column.py) | One Excel file per value in a column | 11 · Five Quick Wins | 57 |
| [backup_folder.py](scripts/backup_folder.py) | Dated zip backups that clean up after themselves | 11 · Five Quick Wins | 57 |

## Your passwords stay yours

`send_report.py` and `chat_alert.py` read your email app password and webhook URL from a `.env` file on your own computer (Chapter 6). Never paste real passwords into a script, and never upload your `.env` file anywhere.

## Support this project

Everything here is free and always will be. If it saved you time or helped you pass, you can leave a small **voluntary** gift to say thanks. It is never required.

<img src="support-qr.png" alt="QR code: scan with your bank's app to send a gift to Riham Chowdhury" width="180">

Scan the code with your bank's app. You can also help for free: **star this repository**, share it with a friend, or leave an honest review of the book on Amazon.

## Found a problem?

Libraries and websites change. If a script stops working, open an [issue](https://github.com/chowdhuryriham/python-automation-book/issues) with the script name and the error message, and we will update the code here.

---

Code: MIT License (see [LICENSE](LICENSE)). The book text and diagrams are © 2026 Riham Chowdhury & Fahim Azmol, all rights reserved.
Python is a registered trademark of the Python Software Foundation. This project is not affiliated with or endorsed by any of the companies whose products are mentioned.

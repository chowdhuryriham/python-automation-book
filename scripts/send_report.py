# /// script
# requires-python = ">=3.12"
# dependencies = ["python-dotenv"]
# ///
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

from dotenv import load_dotenv

DRY_RUN = True
XLSX = "vnd.openxmlformats-officedocument.spreadsheetml.sheet"
# Read the .env file that sits next to this script
load_dotenv(Path(__file__).with_name(".env"))


def send_report(subject: str, body: str, attachment: Path):
    if not attachment.exists():
        raise FileNotFoundError(attachment)
    sender = os.environ["SENDER_EMAIL"]
    password = os.environ["SENDER_APP_PASSWORD"]
    recipient = os.environ["REPORT_RECIPIENT"]

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body)
    msg.add_attachment(
        attachment.read_bytes(),
        maintype="application",
        subtype=XLSX,
        filename=attachment.name,
    )

    if DRY_RUN:
        print(f"[PREVIEW] Would send '{subject}' to {recipient}")
        return
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)
    print(f"Sent '{subject}' to {recipient}")


if __name__ == "__main__":
    send_report(
        subject="Weekly Regional Sales Summary",
        body="Hi team,\n\nThis week's report is attached.\n",
        attachment=Path("Master_Sales_Report.xlsx"),
    )

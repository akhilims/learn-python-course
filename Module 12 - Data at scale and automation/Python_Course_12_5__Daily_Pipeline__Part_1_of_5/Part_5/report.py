# report = the e-mail read at nine
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv


def report(table, day):
    """Write the e-mail of the day."""
    msg = EmailMessage()
    msg["Subject"] = f"Bike report {day}"
    lines = ["Emptiest stations:"]
    for r in table.head(3).itertuples():
        lines.append(f"{r.name}: {r.bikes}")
    msg.set_content(os.linesep.join(lines))
    return msg


def send(msg):
    """Hand the e-mail to the post office."""
    load_dotenv()
    msg["From"] = os.environ["MAIL_FROM"]
    msg["To"] = os.environ["MAIL_TO"]
    host = os.environ["MAIL_HOST"]
    port = int(os.environ["MAIL_PORT"])
    user = os.environ.get("MAIL_USER")
    pw = os.environ.get("MAIL_PASS")
    with smtplib.SMTP(host, port) as box:
        if user:
            box.starttls()
            box.login(user, pw)
        box.send_message(msg)

if __name__ == "__main__":
    from fetch import fetch
    from clean import clean
    from checks import check
    rows = fetch(range(1, 13))
    table = check(clean(rows, "2026-12-12"))
    send(report(table, "2026-12-12"))
    print("report sent")

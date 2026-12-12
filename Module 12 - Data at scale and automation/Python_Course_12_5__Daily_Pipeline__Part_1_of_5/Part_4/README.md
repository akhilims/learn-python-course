# Python Course 12.5: Daily Pipeline, Part 4 of 5

This part: report.py e-mails the report (smtplib, EmailMessage, .env).

Every file this part needs is in this folder (files from earlier parts are copied here too), so it runs on its own.

## Files

- `checks.py`
- `clean.py`
- `fetch.py`
- `polite.py`
- `report.py`
- `stations.py`
- `example_email_message.py`
- `.env.example`: copy it to `.env` (the video types `.env`; Git never copies it)
- `Python_Course_12_5_Part_4__Mini_Project_in_Python_Topic_notes.pdf`: the notes

## Run

Set up the venv once (see the lesson README one folder up), then in this folder:

```
.venv\Scripts\activate
pip install python-dotenv aiosmtpd
python report.py
python -m aiosmtpd -n -l localhost:1025
```

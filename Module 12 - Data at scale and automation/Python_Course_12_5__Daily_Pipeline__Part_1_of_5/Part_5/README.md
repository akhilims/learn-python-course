# Python Course 12.5: Daily Pipeline, Part 5 of 5

This part: run_daily.py runs the whole pipeline with one command; daily.bat + Task Scheduler run it every day.

Every file this part needs is in this folder (files from earlier parts are copied here too), so it runs on its own.

## Files

- `checks.py`
- `clean.py`
- `fetch.py`
- `polite.py`
- `report.py`
- `run_daily.py`
- `stations.py`
- `example_isoformat.py`
- `daily.bat`
- `.env.example`: copy it to `.env` (the video types `.env`; Git never copies it)
- `Python_Course_12_5_Part_5__Mini_Project_in_Python_Topic_notes.pdf`: the notes

## Run

Set up the venv once (see the lesson README one folder up), then in this folder:

```
.venv\Scripts\activate
python -m aiosmtpd -n -l localhost:1025
python run_daily.py --day 2026-12-13
```

To run it every day at 08:30 (Windows), as in the video:

```
schtasks /create /tn BikeReport /sc daily /st 08:30 /tr "$PWD\daily.bat"
```

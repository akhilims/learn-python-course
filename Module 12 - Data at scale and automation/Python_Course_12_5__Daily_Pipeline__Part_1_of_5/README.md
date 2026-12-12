# Python Course 12.5: Daily Pipeline


## Parts

Each part has its own folder with every file it needs (also the ones made in earlier parts):

- [Part_1](Part_1): fetch.py asks 12 bike stations for today's numbers (asyncio.run)
- [Part_2](Part_2): clean.py turns the raw rows into a tidy pandas table and saves a Parquet file
- [Part_3](Part_3): checks.py checks the table with pandera rules
- [Part_4](Part_4): report.py e-mails the report (smtplib, EmailMessage, .env)
- [Part_5](Part_5): run_daily.py runs the whole pipeline with one command; daily.bat + Task Scheduler run it every day
The code of this lesson, exactly as typed and run in the video (a lesson in 5 parts).

## Examples

- `example_email_message.py`: a small example of a new function the video showed (run it: `python example_email_message.py`).
- `example_ge.py`: a small example of a new function the video showed (run it: `python example_ge.py`).
- `example_isoformat.py`: a small example of a new function the video showed (run it: `python example_isoformat.py`).

## Python files

- `checks.py`
- `clean.py`
- `fetch.py`
- `polite.py`
- `report.py`
- `run_daily.py`
- `stations.py`

## Setup (once)

You need Python 3.10 or newer and VS Code with the Python and Jupyter extensions. Open a terminal in this folder.

Windows (PowerShell or Command Prompt):

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

(PowerShell says running scripts is disabled? Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate again.)

macOS / Linux:

```
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

requirements.txt pins the exact versions the video ran: aiolimiter==1.3.0, httpx==0.29.0, pandas==3.1.1, pandera==0.36.0, pyarrow==26.0.1, python-dotenv==1.2.4.

## Run it

- Part 1, typed in the terminal: `.venv\Scripts\activate` (Windows) / `source .venv/bin/activate` (macOS / Linux)
- Part 1, typed in the terminal: `python fetch.py` (Windows) / `python3 fetch.py` (macOS / Linux)
- Part 1, typed in the terminal: `python fetch.py` (Windows) / `python3 fetch.py` (macOS / Linux)
- Part 2, typed in the terminal: `.venv\Scripts\activate` (Windows) / `source .venv/bin/activate` (macOS / Linux)
- Part 2, typed in the terminal: `python clean.py` (Windows) / `python3 clean.py` (macOS / Linux)
- Part 2, typed in the terminal: `python clean.py` (Windows) / `python3 clean.py` (macOS / Linux)
- Part 3, typed in the terminal: `.venv\Scripts\activate` (Windows) / `source .venv/bin/activate` (macOS / Linux)
- Part 3, typed in the terminal: `pip install pandera` (Windows) / `python3 -m pip install pandera` (macOS / Linux)
- Part 3, typed in the terminal: `python checks.py` (Windows) / `python3 checks.py` (macOS / Linux)
- Part 3, typed in the terminal: `python checks.py` (Windows) / `python3 checks.py` (macOS / Linux)
- Part 4, typed in the terminal: `.venv\Scripts\activate` (Windows) / `source .venv/bin/activate` (macOS / Linux)
- Part 4, typed in the terminal: `pip install python-dotenv aiosmtpd` (Windows) / `python3 -m pip install python-dotenv aiosmtpd` (macOS / Linux)
- Part 4, typed in the terminal: `python report.py` (Windows) / `python3 report.py` (macOS / Linux)
- Part 4, typed in the terminal: `python -m aiosmtpd -n -l localhost:1025` (Windows) / `python3 -m aiosmtpd -n -l localhost:1025` (macOS / Linux)
- Part 4, typed in the terminal: `.venv\Scripts\activate` (Windows) / `source .venv/bin/activate` (macOS / Linux)
- Part 4, typed in the terminal: `python report.py` (Windows) / `python3 report.py` (macOS / Linux)
- Part 4, typed in the terminal: `python -m aiosmtpd -n -l localhost:1025` (Windows) / `python3 -m aiosmtpd -n -l localhost:1025` (macOS / Linux)
- Part 5, typed in the terminal: `.venv\Scripts\activate` (Windows) / `source .venv/bin/activate` (macOS / Linux)
- Part 5, typed in the terminal: `python -m aiosmtpd -n -l localhost:1025` (Windows) / `python3 -m aiosmtpd -n -l localhost:1025` (macOS / Linux)
- Part 5, typed in the terminal: `.venv\Scripts\activate` (Windows) / `source .venv/bin/activate` (macOS / Linux)
- Part 5, typed in the terminal: `python run_daily.py --day 2026-12-13` (Windows) / `python3 run_daily.py --day 2026-12-13` (macOS / Linux)
- Part 5, typed in the terminal: `python -m aiosmtpd -n -l localhost:1025` (Windows) / `python3 -m aiosmtpd -n -l localhost:1025` (macOS / Linux)
- Part 5, typed in the terminal: `schtasks /create /tn BikeReport /sc daily /st 08:30 /tr "$PWD\daily.bat"` (Windows) / `schtasks /create /tn BikeReport /sc daily /st 08:30 /tr "$PWD\daily.bat"` (macOS / Linux)
- Part 5, typed in the terminal: `schtasks /query /tn BikeReport` (Windows) / `schtasks /query /tn BikeReport` (macOS / Linux)
- Part 5, typed in the terminal: `schtasks /delete /tn BikeReport /f` (Windows) / `schtasks /delete /tn BikeReport /f` (macOS / Linux)
- Run the parts in order: a later part reads files an earlier part made (they are in this folder too).

## Live web data

The code asks a real website. Today's answer can differ from the one in the video (new data, a different time);
the answer saved in the video run is in this folder, so you can compare or run the later cells with it.

- GET https://api.tfl.gov.uk/BikePoint/BikePoints_{1..12}

## Keys

`.env` holds FAKE values only. Put your own key there; never share or commit it.

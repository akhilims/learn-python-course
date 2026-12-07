# Python Course 12.1: Parquet vs CSV

The code of this lesson, exactly as typed and run in the video (a lesson in 2 parts).

## Notebooks

- Part 1: `Parquet_vs_CSV.ipynb` (also as `Parquet_vs_CSV.py`)
- Part 2: `Memory_and_chunks.ipynb` (also as `Memory_and_chunks.py`). Run Part 1 first.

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

requirements.txt pins the exact versions the video ran: ipykernel==7.4.0, pandas==3.1.1, pyarrow==26.0.1.

## Run it

- Notebook: open the `.ipynb` file in VS Code, pick the `.venv` interpreter (top right, Select Kernel) and run the cells from top to bottom.
- Or the whole notebook as one script: `python <name>.py` (Windows) / `python3 <name>.py` (macOS / Linux).
- Run the parts in order: a later part reads files an earlier part made (they are in this folder too).

## Data file

Unzip `../rides_may.zip` into this folder first (it gives `rides_may.csv`, London cycle hire journeys, 1 to 15 May 2026). Powered by TfL Open Data.

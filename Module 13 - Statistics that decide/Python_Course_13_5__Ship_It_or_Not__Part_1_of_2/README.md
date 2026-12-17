# Python Course 13.5: Ship It or Not

The code of this lesson, exactly as typed and run in the video (a lesson in 2 parts).

## Notebooks (one per video part)

- `Ship_It_or_Not.ipynb`: Ship It or Not (the same cells as a plain script: `Ship_It_or_Not.py`)
- `Ship_It_or_Not__Part_2_of_2.ipynb`: Ship It or Not (Part 2 of 2) (the same cells as a plain script: `Ship_It_or_Not__Part_2_of_2.py`)

## Examples

- `scratchpad.ipynb`: the small examples of new functions the video showed, one cell each.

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

requirements.txt pins the exact versions the video ran: great-tables==1.3.0, ipykernel==7.4.0, numpy==2.5.4, pandas==3.1.1, scipy==1.18.1.

## Run it

- Notebook: open the `.ipynb` file in VS Code, pick the `.venv` interpreter (top right, Select Kernel) and run the cells from top to bottom.
- Or the whole notebook as one script: `python <name>.py` (Windows) / `python3 <name>.py` (macOS / Linux).
- Part 2, typed in the terminal: `python -m http.server 8000` (Windows) / `python3 -m http.server 8000` (macOS / Linux)
- Run the parts in order: a later part reads files an earlier part made (they are in this folder too).

## Data files

- `checkout_test.csv`: a ready data file the lesson opens (given, not typed in the video)
- `result.csv`: written by the code of Part 1; the copy from the video run is included, so later parts run without it

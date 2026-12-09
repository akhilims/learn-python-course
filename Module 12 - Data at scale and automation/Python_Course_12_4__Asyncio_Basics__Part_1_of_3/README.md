# Python Course 12.4: Asyncio Basics

The code of this lesson, exactly as typed and run in the video (a lesson in 3 parts).

## Notebooks (one per video part)

- `Asking_stations_politely.ipynb`: Asking stations politely (the same cells as a plain script: `Asking_stations_politely.py`)
- `Asyncio_Basics.ipynb`: Asyncio Basics (the same cells as a plain script: `Asyncio_Basics.py`)
- `Asyncio_Basics__a_speed_limit_and_a_timeout.ipynb`: Asyncio Basics: a speed limit and a timeout (the same cells as a plain script: `Asyncio_Basics__a_speed_limit_and_a_timeout.py`)
- `Python_Course_12_4__Asyncio_Basics__Part_2_of_3.ipynb`: Python Course 12.4: Asyncio Basics (Part 2 of 3) (the same cells as a plain script: `Python_Course_12_4__Asyncio_Basics__Part_2_of_3.py`)

## Examples

- `example_async_limiter.py`: a small example of a new function the video showed (run it: `python example_async_limiter.py`).

## Python files

- `polite.py`
- `stations.py`
- `waits.py`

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

requirements.txt pins the exact versions the video ran: aiolimiter==1.3.0, httpx==0.29.0, ipykernel==7.4.0.

## Run it

- Notebook: open the `.ipynb` file in VS Code, pick the `.venv` interpreter (top right, Select Kernel) and run the cells from top to bottom.
- Or the whole notebook as one script: `python <name>.py` (Windows) / `python3 <name>.py` (macOS / Linux).
- Part 1, typed in the terminal: `python waits.py` (Windows) / `python3 waits.py` (macOS / Linux)
- Part 1, typed in the terminal: `python waits.py` (Windows) / `python3 waits.py` (macOS / Linux)
- Part 2, typed in the terminal: `venv\Scripts\activate` (Windows) / `source venv/bin/activate` (macOS / Linux)
- Part 2, typed in the terminal: `pip install httpx` (Windows) / `python3 -m pip install httpx` (macOS / Linux)
- Part 2, typed in the terminal: `python stations.py` (Windows) / `python3 stations.py` (macOS / Linux)
- Part 3, typed in the terminal: `venv\Scripts\activate` (Windows) / `source venv/bin/activate` (macOS / Linux)
- Part 3, typed in the terminal: `pip install aiolimiter` (Windows) / `python3 -m pip install aiolimiter` (macOS / Linux)
- Part 3, typed in the terminal: `python polite.py` (Windows) / `python3 polite.py` (macOS / Linux)
- Part 3, typed in the terminal: `python polite.py` (Windows) / `python3 polite.py` (macOS / Linux)
- Run the parts in order: a later part reads files an earlier part made (they are in this folder too).

## Live web data

The code asks a real website. Today's answer can differ from the one in the video (new data, a different time);
the answer saved in the video run is in this folder, so you can compare or run the later cells with it.

- GET https://api.tfl.gov.uk/BikePoint/BikePoints_{1..12}

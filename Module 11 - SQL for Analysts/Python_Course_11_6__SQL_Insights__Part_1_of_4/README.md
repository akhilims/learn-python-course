# Python Course 11.6: SQL Insights

The code of this lesson, exactly as typed and run in the video (a lesson in 4 parts): the Module 11 mini project. Ten business questions about India's power data are answered with SQL (DuckDB), saved to a CSV file and shown on a Streamlit dashboard.

## Python files

- `insights.py`: built in Parts 1-3. Part 1: a DuckDB view `g` on `generation.csv` and the helper functions `one()` and `total()`; Part 2: `share()` and `top()`; Part 3: the ten questions in the dictionary `Q`, printed as a report and saved to `insights.csv`. The test prints of Parts 1 and 2 stay in the file as comments, as in the video.
- `dashboard.py`: Part 4, the manager's Streamlit page that reads `insights.csv`.

## Setup (once)

You need Python 3.10 or newer and VS Code with the Python extension. Open a terminal in this folder.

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

requirements.txt pins the exact versions the video ran: duckdb==2.0.1, ipykernel==7.4.0, pandas==3.1.1, streamlit==1.67.0.

## Run it

With the `.venv` from Setup active, in this folder:

- Parts 1-3, the report: `python insights.py` (Windows) / `python3 insights.py` (macOS / Linux). It prints the ten answers and writes `insights.csv`:

```
Coal 2019 %       72.5
Coal 2024 %       73.6
Solar 2019 %      3.4
Solar 2024 %      7.4
Wind 2024 %       4.5
Hydro 2024 %      8.6
Total 2024 TWh    1804
Top solar state   RJ
Best solar month  2025-03
States            36
```

- Part 4, the dashboard: `streamlit run dashboard.py` (Windows, macOS and Linux). Streamlit opens the page "Is India's power getting cleaner?" in your browser (usually http://localhost:8501): three cards (Coal 2024 %, Solar 2024 %, Top solar) and a bar chart of the 2024 shares. Stop it with Ctrl+C in the terminal.
- Run the parts in order: `dashboard.py` reads `insights.csv`, which `insights.py` writes (a copy is in this folder too, so Part 4 also runs on its own).

## Data files

- `generation.csv`: India's monthly electricity generation per state and fuel, January 2019 to July 2025 (a public Kaggle dataset, licence CC0); a ready data file the lesson opens (given, not typed in the video).
- `insights.csv`: the ten questions and their answers, written by `insights.py` (Part 3) and read by `dashboard.py` (Part 4).

## Notes

One PDF of notes per video part: `Python_Course_11_6_Part_1__Mini_Project_in_Python_Topic_notes.pdf` to `Python_Course_11_6_Part_4__Mini_Project_in_Python_Topic_notes.pdf`.

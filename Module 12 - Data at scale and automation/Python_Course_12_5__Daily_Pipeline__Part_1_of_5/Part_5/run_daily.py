# run_daily = the whole pipeline, one command
import argparse
import datetime
from pathlib import Path
from fetch import fetch
from clean import clean
from checks import check
from report import report, send

parser = argparse.ArgumentParser()
today = datetime.date.today().isoformat()
parser.add_argument("--day", default=today)
day = parser.parse_args().day

rows = fetch(range(1, 13))
table = check(clean(rows, day))
Path("data").mkdir(exist_ok=True)
table.to_parquet(f"data/{day}.parquet")
send(report(table, day))
print(len(table), "stations sent for", day)

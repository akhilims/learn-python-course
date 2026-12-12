# checks = rules a good table must follow
import pandas as pd
import pandera.pandas as pa
from fetch import fetch
from clean import clean

rules = pa.DataFrameSchema({
    "name": pa.Column(str),
    "bikes": pa.Column(int, pa.Check.ge(0)),
})


def check(table):
    """Give back the table only if it is good."""
    return rules.validate(table)

if __name__ == "__main__":
    rows = fetch(range(1, 13))
    table = clean(rows, "2026-12-11")
    good = check(table)
    print(len(good), "good rows")

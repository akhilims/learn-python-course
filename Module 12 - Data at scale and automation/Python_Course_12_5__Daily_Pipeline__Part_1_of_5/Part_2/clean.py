# clean = raw rows to a tidy table
import pandas as pd
from fetch import fetch


def clean(rows, day):
    """A table, fewest bikes first."""
    cols = ["name", "bikes"]
    table = pd.DataFrame(rows, columns=cols)
    table = table.astype({"bikes": int})
    table["day"] = day
    return table.sort_values("bikes")

if __name__ == "__main__":
    rows = fetch(range(1, 13))
    table = clean(rows, "2026-12-10")
    # print(table.head(5))

    path = "2026-12-10.parquet"
    table.to_parquet(path, index=False)
    print("saved", path)

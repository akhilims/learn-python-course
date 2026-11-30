import duckdb
db = duckdb.connect()
db.sql("""CREATE VIEW g AS
SELECT *, left(month, 4) AS yr
FROM 'generation.csv'""")


def one(sql, *args):
    """First value of one SQL answer."""
    row = db.execute(sql, args).fetchone()
    return row[0]


ask = "SELECT COUNT(DISTINCT state) FROM g"
# print(one(ask))


def total(yr):
    """Year's total GWh (uses one)."""
    return one("SELECT SUM(gwh) FROM g"
        " WHERE yr = ?", yr)


# print(round(total("2024")))


def share(fuel, yr):
    """Percent of a year (uses total)."""
    part = one("SELECT SUM(gwh) FROM g"
        " WHERE fuel = ? AND yr = ?",
        fuel, yr)
    return round(100*part/total(yr), 1)


# print(share("Coal", "2019"))


def top(col):
    """Biggest solar group (uses one)."""
    return one(f"SELECT {col} FROM g"
        " WHERE fuel = 'Solar'"
        f" GROUP BY {col}"
        " ORDER BY SUM(gwh) DESC LIMIT 1")


# print(top("state"))

Q = {}
Q["Coal 2019 %"] = share("Coal", "2019")
Q["Coal 2024 %"] = share("Coal", "2024")
Q["Solar 2019 %"] = share("Solar", "2019")
Q["Solar 2024 %"] = share("Solar", "2024")
Q["Wind 2024 %"] = share("Wind", "2024")
Q["Hydro 2024 %"] = share("Hydro", "2024")
Q["Total 2024 TWh"] = round(
    total("2024")/1000)
Q["Top solar state"] = top("state")
Q["Best solar month"] = top("month")
Q["States"] = one(ask)

for k, v in Q.items():
    print(f"{k:<18}{v}")

import pandas as pd
df = pd.DataFrame(Q.items(),
    columns=["question", "answer"])
df.to_csv("insights.csv", index=False)

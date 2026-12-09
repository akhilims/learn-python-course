# Polars, the Fast Table
# Every cell of the notebook, in order, as one script (run: python Polars__the_Fast_Table.py)

# ## Read with Polars

# Polars: a table library built for speed
import pandas as pd
import polars as pl
rides = pl.read_csv("rides_may.csv")
print("Rides, columns:", rides.shape)

# ## A fair race

import time
start = time.perf_counter()
pl.read_csv("rides_may.csv")
middle = time.perf_counter()
pd.read_csv("rides_may.csv")
end = time.perf_counter()
fast = middle - start
slow = end - middle
print("Polars faster:", fast < slow)

# ## A new column

# The mistake shown in the video (Polars does not allow this). Commented out so the script runs to the end; the notebook keeps it.
# ms = "Total duration (ms)"
# minutes = rides[ms]/60000
# rides["Minutes"] = minutes
# mid = rides["Minutes"].median()
# print("Middle ride:", round(mid, 1))

ms = "Total duration (ms)"
minutes = rides[ms]/60000
rides = rides.with_columns(Minutes=minutes)
mid = rides["Minutes"].median()
print("Middle ride:", round(mid, 1))

# ## A lazy query

lazy = pl.scan_csv("rides_may.csv")
hour = 3_600_000
over_hour = lazy.filter(pl.col(ms) > hour)
busy = over_hour.group_by("Start station")
top = busy.len().sort("len", descending=True)
print(top.head(3).collect())

# ## One function, both

import narwhals as nw
def per_model(table):
    """Count rides for each bike model."""
    frame = nw.from_native(table)
    column = frame["Bike model"]
    counts = column.value_counts(sort=True)
    return counts.to_native()

print(per_model(rides))
old = pd.read_csv("rides_may.csv")
print(per_model(old))

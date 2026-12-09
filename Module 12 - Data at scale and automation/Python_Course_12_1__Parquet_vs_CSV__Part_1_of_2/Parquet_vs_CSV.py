# Parquet vs CSV
# Every cell of the notebook, in order, as one script (run: python Parquet_vs_CSV.py)

# Read the big CSV

# Parquet: a table stored column by column
import pandas as pd
rides = pd.read_csv("rides_may.csv")
print("Rides, columns:", rides.shape)

# Write a Parquet copy

rides.to_parquet("rides_may.parquet")

# Compare file sizes

import os

def mb(name):
    """Size of a file in megabytes."""
    return os.path.getsize(name) // 10**6

print("CSV:", mb("rides_may.csv"))
print("Parquet:", mb("rides_may.parquet"))

# Read two columns

cols = ["Start station", "Bike model"]
pq = "rides_may.parquet"
small = pd.read_parquet(pq, columns=cols)
print("Read:", small.shape)

# Busiest stations

starts = small["Start station"]
print(starts.value_counts().head(3))

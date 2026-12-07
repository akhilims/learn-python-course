# Memory and chunks
# Every cell of the notebook, in order, as one script (run: python Memory_and_chunks.py)

# ## Memory of rides

# memory_usage: bytes each column takes
import pandas as pd
rides = pd.read_parquet("rides_may.parquet")
used = rides.memory_usage(deep=True)
print(used.sum() // 10**6)

# ## One column

print(used["Bike model"] // 1000)

# ## Category column

bm = rides["Bike model"]
rides["Bike model"] = bm.astype("category")
used = rides.memory_usage(deep=True)
print(used["Bike model"] // 1000)
print(used.sum() // 10**6)

# ## Read in chunks

ebikes = 0
for part in pd.read_csv("rides_may.csv",
        chunksize=100_000,
        usecols=["Bike Model"]):
    print(len(part))
    bm = part["Bike model"]
    ebikes += (bm == "PBSC_EBIKE").sum()
print(ebikes)

# ## Fixed chunk loop

ebikes = 0
for part in pd.read_csv("rides_may.csv",
        chunksize=100_000,
        usecols=["Bike model"]):
    print(len(part))
    bm = part["Bike model"]
    ebikes += (bm == "PBSC_EBIKE").sum()
print(ebikes)

# Ride Times
# Every cell of the notebook, in order, as one script (run: python Ride_Times.py)

# Ride times as text

# Brackets in a regex keep what you want
import pandas as pd
rides = pd.read_csv("rides_may.csv")
ride = rides["Total duration"]
print(ride.iloc[1])

mins = ride.str.extract("([0-9]+)m")[0]
print(mins.astype(int).median())

mins = ride.str.extract("([0-9]+)m")[0]
mins = mins.fillna("0")
print(mins.astype(int).median())

# One part function

def part(unit):
    """Number written before d, h or m."""
    hit = ride.str.extract(f"([0-9]+){unit}")
    return hit[0].fillna("0").astype(int)

minutes = part("h") * 60 + part("m")
minutes = minutes + part("d") * 1440
print(minutes.max())

# Check the result

check = rides["Total duration (ms)"] // 60000
same = minutes == check
print("Rides that match:", same.sum())

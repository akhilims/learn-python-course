# Python Course 12.3: Dates and Times (Part 3 of 3)
# Every cell of the notebook, in order, as one script (run: python Python_Course_12_3__Dates_and_Times__Part_3_of_3.py)

# A time zone says which clock a time uses
import pandas as pd
rides = pd.read_csv("rides_may.csv")
when = rides["Start date"]
print(when.dtype)

start = pd.to_datetime(when)
print(start.dtype)
print(start.dt.day_name().iloc[0])

uk = start.dt.tz_localize("Europe/London")
delhi = uk.dt.tz_convert("Asia/Kolkata")
print(uk.iloc[0])
print(delhi.iloc[0])

timed = rides.set_index(start).sort_index()
print(timed.index[0])
daily = timed.resample("D").size()
print(daily.head(3))
print(daily.idxmax().day_name(), daily.max())

print(daily.tail(2))

hourly = timed.resample("h").size()
hours = hourly.index.hour
by_hour = hourly.groupby(hours).mean()
print("Busiest hour:", by_hour.idxmax())

weekly = timed.resample("W").size()
print(weekly)

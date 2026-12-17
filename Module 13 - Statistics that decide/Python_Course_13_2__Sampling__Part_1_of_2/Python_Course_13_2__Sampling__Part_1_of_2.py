# Python Course 13.2: Sampling (Part 1 of 2)
# Every cell of the notebook, in order, as one script (run: python Python_Course_13_2__Sampling__Part_1_of_2.py)

# A sample: random rows that stand for all
import pandas as pd
orders = pd.read_csv("checkout_test.csv")
everyone = 100 * orders["bought"].mean()
print(everyone)

day = orders.sample(200, random_state=1)
print(day["bought"].sum())

def rates(n, times):
    """Buy rate in percent of many samples"""
    out = []
    for s in range(times):
        day = orders.sample(n, random_state=s)
        out.append(day["bought"].mean() * 100)
    return pd.Series(out)
print(rates(200, 5))

print(rates(20000, 5))

print(rates(2000, 5))

small = rates(200, 1000)
big = rates(2000, 1000)
print(small.min(), small.max())
print(big.min(), big.max())

import matplotlib.pyplot as plt
plt.hist(small, bins=16, range=(4, 20))
plt.hist(big, bins=16, range=(4, 20))
plt.axvline(everyone, c="black")
plt.xlabel("buy rate in percent")
plt.legend(["everyone", "200", "2,000"])
plt.show()

print(round(small.std(), 1))
print(round(big.std(), 1))

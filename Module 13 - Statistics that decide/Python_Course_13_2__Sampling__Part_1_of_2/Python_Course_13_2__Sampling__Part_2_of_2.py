# Python Course 13.2: Sampling (Part 2 of 2)
# Every cell of the notebook, in order, as one script (run: python Python_Course_13_2__Sampling__Part_2_of_2.py)

# ## One sample

# Confidence interval: a range for the truth
import pandas as pd
orders = pd.read_csv("checkout_test.csv")
day = orders.sample(2000, random_state=1)
paid = day["bought"] * 100
rate = paid.mean()
print(rate)

# ## The usual miss

# the usual miss, from one sample
from scipy import stats
se = stats.sem(paid)
print(round(se, 1))

# ## Our first range

# a range we are 95 percent sure of
low, high = stats.norm.interval(95, rate, se)
print(round(low, 1), round(high, 1))

# 95 percent as a share: 0.95
low, high = stats.norm.interval(0.95, rate, se)
print(round(low, 1), round(high, 1))

# ## A range recipe

def trust(n, seed):
    """A 95 percent range from one sample"""
    day = orders.sample(n, random_state=seed)
    paid = day["bought"] * 100
    rate, se = paid.mean(), stats.sem(paid)
    return stats.norm.interval(0.95, rate, se)
low, high = trust(200, 1)
print(round(low, 1), round(high, 1))

# ## Test 100 ranges

# 100 samples, 100 ranges, one truth
import matplotlib.pyplot as plt
for s in range(100):
    low, high = trust(200, s)
    hit = low < 10.8 < high
    color = "silver" if hit else "red"
    plt.vlines(s, low, high, colors=color)
plt.axhline(10.8, c="black")
plt.ylabel("buy rate in percent")
plt.show()

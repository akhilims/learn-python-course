# Describe Data: Mean, Median, Spread and Histogram
# Every cell of the notebook, in order, as one script (run: python Describe_Data__Mean__Median__Spread_and_Histogram.py)

# Mean: add every value, divide by how many
import pandas as pd
orders = pd.read_csv("checkout_test.csv")
print(orders["basket"].mean())

sales = orders[orders["bought"] = 1]
basket = sales["basket"]
print(basket.sum(), len(basket))
average = basket.mean()
print(average)

sales = orders[orders["bought"] == 1]
basket = sales["basket"]
print(basket.sum(), len(basket))
average = basket.mean()
print(average)

usual = basket.median()
print(usual)

print(round(basket.std(), 2))

import matplotlib.pyplot as plt
plt.hist(basket, bins=20, range=(0, 5000))
plt.xlabel("basket in rupees")
plt.ylabel("orders")
plt.show()

plt.hist(basket, bins=20, range=(0, 5000))
plt.axvline(average, c="gold", label="mean")
plt.axvline(usual, c="green", label="median")
plt.legend()
plt.show()

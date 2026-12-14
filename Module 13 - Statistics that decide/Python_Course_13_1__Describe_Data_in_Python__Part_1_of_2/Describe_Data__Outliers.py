# Describe Data: Outliers
# Every cell of the notebook, in order, as one script (run: python Describe_Data__Outliers.py)

# Quartiles: cut sorted values into 4 groups
import pandas as pd
orders = pd.read_csv("checkout_test.csv")
# keep only the visitors who paid
paid = orders[orders["bought"] == 1]
basket = paid["basket"]
# values under 25%, 50% and 75% of baskets
quartiles = basket.quantile([.25, .5, .75])
print(quartiles)

# first and third quartile
q1 = basket.quantile(25)
q3 = basket.quantile(75)
print(q1, q3)

# a quarter is 0.25, three quarters 0.75
q1 = basket.quantile(0.25)
q3 = basket.quantile(0.75)
iqr = q3 - q1
print(q1, q3, iqr)

# the fence: 1.5 IQR above Q3
top = q3 + 1.5 * iqr
big = basket[basket > top]
print(top, len(big))

# the three biggest outliers
print(big.sort_values().tail(3))

# middle half as a box, outliers as dots
import matplotlib.pyplot as plt
plt.boxplot(basket, orientation="horizontal")
plt.xscale("log")
ticks = [100, 1000, round(top), 10000, 30000]
plt.xticks(ticks, ticks)
plt.xlabel("basket in rupees")
plt.show()

# a report of every column
from skrub import TableReport
report = TableReport(paid, verbose=0)
report.write_html("report.html")
print("report saved")

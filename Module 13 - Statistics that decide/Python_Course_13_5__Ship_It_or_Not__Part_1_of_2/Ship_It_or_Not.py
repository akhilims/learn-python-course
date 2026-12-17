# Ship It or Not
# Every cell of the notebook, in order, as one script (run: python Ship_It_or_Not.py)

# ## Check the test

# is the test fair? compare the two halves
import pandas as pd
orders = pd.read_csv("checkout_test.csv")
halves = orders.groupby("button")["device"]
print(halves.value_counts(normalize=True))

# ## Win in money

# the win in money, for each visitor
from scipy import stats
def extra(visits, limit=None):
    """Extra rupees per visitor: low, high"""
    money = visits["basket"].clip(upper=limit)
    is_new = visits["button"] == "new"
    new, old = money[is_new], money[~is_new]
    test = stats.ttest_ind(new, old)
    return test.confidence_interval()
print(extra(orders))

# no manager reads that many digits
ends = extra(orders)
print(round(ends))

# no manager reads that many digits
ends = extra(orders)
print(round(ends.low), round(ends.high))

# ## Find the giants

# who makes the range so wide?
giants = orders.nlargest(6, "basket")
print(giants[["button", "basket"]])

# the same win, every order cut at 5,000
low, high = extra(orders, limit=5000)
print(round(low), round(high))

# ## The rule as code

# the rule, written before we argue
FEE = 5
def decide(visits):
    """Ship only if the worst case pays"""
    low, high = extra(visits, limit=5000)
    if low > FEE:
        return "ship it"
    if high < FEE:
        return "keep the old button"
    return "test longer"
print(decide(orders))

# ## Phones only?

# the boss asks: and on phones only?
phones = orders[orders["device"] == "mobile"]
print(decide(phones))
rows = [extra(orders, 5000), extra(phones, 5000)]
names = ["everybody", "phones"]
result = pd.DataFrame(rows, names)
result.round().to_csv("result.csv")

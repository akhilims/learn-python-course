# Python Course 13.4: Correlation (Part 1 of 2)
# Every cell of the notebook, in order, as one script (run: python Python_Course_13_4__Correlation__Part_1_of_2.py)

# correlation: how two things move together
import pandas as pd
days = pd.read_csv("shop_days.csv")
sent = days["messages"]
orders = days["orders"]
link = sent.corr(orders)
print(round(link, 2))

# one dot is one day of the shop
import matplotlib.pyplot as plt
plt.scatter(sent, orders, color="silver")
plt.xlabel("messages, in thousands")
plt.ylabel("orders that day")
plt.show()

# what else moves together with orders?
table = days.corr()
print(table["orders"].round(2))

# what else moves together with orders?
table = days.corr(numeric_only=True)
print(table["orders"].round(2))

# what is special on the busy days?
kinds = days.groupby("weekend")
pair = ["messages", "orders"]
print(kinds[pair].mean().round())

# the fair look: one kind of day at a time
def link_of(part):
    """How messages and orders move here"""
    move = part["messages"].corr(part["orders"])
    return round(move, 2)
for kind, part in kinds:
    print(kind, link_of(part))

# the same days, the two kinds apart
for kind, part in kinds:
    plt.scatter("messages", "orders", data=part)
plt.legend(["week day", "weekend"])
plt.xlabel("messages, in thousands")
plt.ylabel("orders that day")
plt.show()

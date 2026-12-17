# A/B testing: hypothesis and p-value
# Every cell of the notebook, in order, as one script (run: python A_B_testing__hypothesis_and_p-value.py)

# A/B test: two versions, one fair comparison
import pandas as pd
orders = pd.read_csv("checkout_test.csv")
groups = orders.groupby("button")
rate = groups["bought"].mean() * 100
print(rate)

# the gap between the buttons, in points
gap = round(rate["new"] - rate["old"], 2)
print(gap)

# null hypothesis: the button changes nothing
paid = orders["bought"]
def lucky(seed):
    """The gap when luck picks the groups"""
    mix = paid.sample(frac=1, random_state=seed)
    left, right = mix[:5000], mix[5000:]
    chance = left.mean() - right.mean()
    return round(chance * 100, 2)
print(lucky(1), lucky(2), lucky(3))

# a thousand tests where only luck plays
luck = [lucky(seed) for seed in range(1000)]
far = abs(luck) >= gap
print(far.sum())

# a Series does math on every value at once
luck = pd.Series(luck)
far = abs(luck) >= gap
print(far.sum())

# p-value: how often luck makes such a gap
p_value = far.mean()
print(p_value)
print(p_value < 0.05)

# the luck picture, with our real gap in red
import matplotlib.pyplot as plt
plt.hist(luck, 20, range=(-2, 2), color="silver")
plt.axvline(gap, c="red")
plt.axvline(-gap, c="red")
plt.xlabel("gap made by luck, in points")
plt.show()

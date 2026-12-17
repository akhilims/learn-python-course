# A/B Testing, Part 2: effect size, sample size, stopping early
# Every cell of the notebook, in order, as one script (run: python A_B_Testing__Part_2__effect_size__sample_size__sto.py)

# ## Effect size

# Effect size: how big the win really is
import pandas as pd
orders = pd.read_csv("checkout_test.csv")
paid = orders["bought"] * 100
new = paid[orders["button"] == "new"]
old = paid[orders["button"] == "old"]
print(new.mean(), old.mean())

# ## One-line test

# the whole test in one line
import pingouin as pg
test = pg.ttest(new, old)
print(test.T)

# ## Cohen's d

# Cohen's d: the win next to the spread
gap = new.mean() - old.mean()
print(round(gap/paid.std(), 2))

# ## Sample size

# sample size: how many visitors?
pg.power_ttest(d=0.05, n=5000, power=0.8)

# leave n out: it is our question
for size in [0.05, 0.1, 0.2]:
    need = pg.power_ttest(d=size, power=0.8)
    print(size, round(need))

# ## Stopping early

# a common mistake: stopping too early
luck = paid.sample(frac=1, random_state=10)
def peek(n):
    """The p-value after n visitors"""
    left, right = luck[:n:2], luck[1:n:2]
    test = pg.ttest(left, right)
    return round(test["p_val"].iloc[0], 3)
print(peek(2500), peek(10000))

# ## Twenty looks

# twenty looks, no real winner
import matplotlib.pyplot as plt
looks = range(500, 10001, 500)
seen = [peek(n) for n in looks]
plt.plot(looks, seen, c="silver")
plt.axhline(0.05, c="red")
plt.xlabel("visitors so far")
plt.ylabel("p-value")
plt.show()

# Python Course 13.4: Correlation (Part 2 of 2)
# Every cell of the notebook, in order, as one script (run: python Python_Course_13_4__Correlation__Part_2_of_2.py)

# how much does the shop pay for ads?
import pandas as pd
days = pd.read_csv("shop_days.csv")
ads = days["ads"]
print(ads.min(), ads.max())

# regression: the line closest to all dots
import statsmodels.formula.api as smf
line = smf.ols("orders ~ ads", days)
print(line.params.round(1))

# regression: the line closest to all dots
import statsmodels.formula.api as smf
line = smf.ols("orders ~ ads", days).fit()
print(line.params.round(1))

# the line, drawn through all the days
import matplotlib.pyplot as plt
plt.scatter(ads, days["orders"])
plt.plot(ads, line.predict(), color="red")
plt.xlabel("ads, in thousand rupees")
plt.ylabel("orders that day")
plt.show()

# what does one thing bring, judged alone?
def brings(what):
    """Orders for one more thousand"""
    model = smf.ols("orders ~ " + what, days)
    return model.fit().params.round(1)
print(brings("messages"))

# the fair look: the weekend counts too
print(brings("messages + ads + weekend"))

# how sure are we?
fair = smf.ols("orders ~ ads + weekend", days)
print(fair.fit().conf_int().round(1))

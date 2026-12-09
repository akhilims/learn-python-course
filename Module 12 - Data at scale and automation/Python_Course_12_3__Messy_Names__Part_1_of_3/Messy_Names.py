# Messy Names
# Every cell of the notebook, in order, as one script (run: python Messy_Names.py)

# ## Messy names

# Regex: a pattern that describes text
import pandas as pd
rides = pd.read_csv("rides_may.csv")
names = rides["Start station"]
print(names.str.contains(" ,").head(5))
print(names.str.contains(" ,").sum())

# ## See one

messy = names[names.str.contains(" ,")]
print(messy.iloc[0])

# ## Tidy function

def tidy(text):
    """Remove the extra spaces in names."""
    text = text.str.replace(" +,", ",", regex=True)
    return text.str.replace(" {2,}", " ", regex=True)

clean = tidy(names)
print(clean[messy.index[0]])
print(clean.str.contains(" ,").sum())

# ## Split a name

print(messy.iloc[0].split(","))

# ## Fuzzy match

from rapidfuzz import fuzz, process
streets = clean.str.split(",").str[0].unique()
lower = [name.lower() for name in streets]
bad = ["hide park corner", "liverpol street"]
print(process.extractOne(
    bad[0], lower, scorer=fuzz.ratio))

# ## Check the score

for typed in bad:
    name, score, _ = process.extractOne(
        typed, lower, scorer=fuzz.ratio)
    ok = score > 90
    print(typed, ":", name, round(score), ok)

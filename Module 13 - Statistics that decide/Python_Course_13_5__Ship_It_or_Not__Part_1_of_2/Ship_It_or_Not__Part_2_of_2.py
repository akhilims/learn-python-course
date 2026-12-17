# Ship It or Not (Part 2 of 2)
# Every cell of the notebook, in order, as one script (run: python Ship_It_or_Not__Part_2_of_2.py)

# what Part 1 saved for us
import pandas as pd
result = pd.read_csv("result.csv")
# the first column has no name yet
result.columns = ["Who", "low", "high"]
print(result)

# put the answer next to its proof
import numpy as np
FEE = 5
ship = result["low"] > FEE
keep = result["high"] < FEE
rules = [ship, keep]
words = ["ship it", "keep the old button"]
answer = np.select(rules, words, "test longer")
result["Answer"] = answer
print(result)

# the names a manager understands
from great_tables import GT
page = GT(result)
page = page.cols_label(high="Best case")
page = page.cols_label(Low="Worst case")
print("names are ready")

# the names a manager understands
from great_tables import GT
page = GT(result)
page = page.cols_label(high="Best case")
page = page.cols_label(low="Worst case")
print("names are ready")

# money must look like money
money = ["low", "high"]
page = page.fmt_currency(money, currency="INR", decimals=0)
# one file that any browser can open
page.write_raw_html("result.html", make_page=True)
print("first page saved")

# the answer first, the proof under it
title = "Ship the new button"
test = "10,000 visitors, fee 5 rupees"
page = page.tab_header(title, test)
note = "Extra rupees for each visitor"
page = page.tab_source_note(note)
# big enough for a meeting room
page = page.tab_options(table_font_size=30)
page.write_raw_html("result.html", make_page=True)
print("page saved")

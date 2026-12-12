import pandas as pd
import pandera.pandas as pa
rule = pa.SeriesSchema(int, pa.Check.ge(0))
print(rule.validate(pd.Series([7, 9])).tolist())

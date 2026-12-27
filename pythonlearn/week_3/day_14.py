import pandas as pd
import numpy as np

bad = pd.read_csv(
    "D:/Projects/data science/pythonlearn/week_3/data/customers_export.csv"
)
print(bad.shape, list(bad.columns)[0][:30])
cust = pd.read_csv(
    "data/customers_export.csv",
    sep=";",
    encoding="utf-8-sig",
    dtype={"phone": str},
)
print(cust)

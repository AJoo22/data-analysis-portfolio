import pandas as pd
import numpy as np

df = pd.read_csv("budgetting2023.csv", index_col=0)
df.replace("nan", np.nan, inplace=True)
df = df[~df.index.isna()]
df = df.fillna(0)


def convert_to_float(value):
    if isinstance(value, str):
        value = value.replace('€', '').replace(' ', '').replace(',', '.')
    try:
        return float(value)
    except ValueError:
        return np.nan


df = df.apply(lambda col: col.apply(convert_to_float))
df = df.fillna(0)

print(df.info())

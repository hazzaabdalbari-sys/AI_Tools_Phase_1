import numpy as np
import pandas as pd

df = pd.read_csv("data/Daily Household Transactions.csv")

print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isna().sum())

df["Subcategory"] = df["Subcategory"].fillna("Unknown")

df["Note"] = df["Note"].fillna("No note")

print(df.isna().sum())

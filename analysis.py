import numpy as np
import pandas as pd

df = pd.read_csv("data/Daily Household Transactions.csv")

print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isna().sum())

# Fill missing subcategories with "Unknown" because the subcategory was not recorded.
df["Subcategory"] = df["Subcategory"].fillna("Unknown")

# Fill missing notes with "No note" to preserve transactions without notes.
df["Note"] = df["Note"].fillna("No note")

print(df.isna().sum())

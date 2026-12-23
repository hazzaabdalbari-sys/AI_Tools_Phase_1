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

# Select rows using loc (label-based indexing)
print(df.loc[0:4, ["Category", "Amount"]])

# Select rows using iloc (position-based indexing)
print(df.iloc[0:5,0:3])

# Filter transactions with Amount greater than 100 and Income/Expense equal to Expense
filtered_df = df[(df["Amount"] >100 )&(df["Income/Expense"] == "Expense")]

print(filtered_df.head())

# Calculate amount after adding 10% tax
df["Amount_with_tax"] = df["Amount"] * 1.10

print(df[["Amount", "Amount_with_tax"]].head())

# Sort transactions by amount in descending order
sorted_df = df.sort_values(by="Amount", ascending=False)

print(sorted_df.head(5))

# Group transactions by category and calculate sum and mean
grouped_df = df.groupby("Category")["Amount"].agg(["sum", "mean"])

print(grouped_df)

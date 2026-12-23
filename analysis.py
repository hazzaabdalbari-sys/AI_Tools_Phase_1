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

# Convert Amount column to NumPy array
amount_array = df["Amount"].to_numpy()

print(amount_array)

# Calculate statistical values using NumPy
print("Mean:", np.mean(amount_array))
print("Standard Deviation:", np.std(amount_array))
print("Maximum:", np.max(amount_array))
print("Index of Maximum:", np.argmax(amount_array))


# Find amounts greater than 10000
high_amounts = np.where(amount_array > 10000)

print("Indexes of amounts greater than 10000:", high_amounts)
print("Values greater than 10000:", amount_array[high_amounts])

# Pandas std() uses ddof=1 by default (sample standard deviation).
# NumPy std() uses ddof=0 by default (population standard deviation).

# Normalize amounts using NumPy broadcasting
normalized_amounts = (amount_array - amount_array.mean()) / amount_array.std()

print("Normalized amounts:", normalized_amounts)

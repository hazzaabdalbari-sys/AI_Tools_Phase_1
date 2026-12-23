# Daily Household Transactions Analysis

## Project Description
This project analyzes a real-world household transactions dataset using Python, Pandas, and NumPy.

## Dataset
- Name: Daily Household Transactions
- Source: https://www.kaggle.com/datasets/prasad22/daily-transactions-dataset
- Number of rows: 2461
- Number of columns: 8
- Currency: INR (Indian Rupee)

## Libraries Used
- Pandas
- NumPy

## Analysis Performed
- Loaded and explored the dataset.
- Handled missing values.
- Selected and filtered data using Pandas.
- Created a calculated column.
- Sorted and grouped transactions.
- Calculated statistical measures using NumPy.
- Applied threshold filtering and normalization.

## Key Findings
- The dataset contains 2461 transactions and 8 columns.
- The average transaction amount is approximately 2751.15 INR.
- The maximum transaction amount is 250000 INR.
- The analysis grouped transactions by category and calculated sum and mean.

## Limitation
The dataset contains unusually large transaction amounts, which may affect the mean and standard deviation.

## How to Run
1. Install Python.
2. Install the required libraries:
   pip install pandas numpy
3. Run the script:
   python analysis.py

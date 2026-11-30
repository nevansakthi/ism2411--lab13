# SELF-ASSESSMENT
# 1. A boolean filter checks every row against a condition and keeps only the rows where the answer is True.
#
# 2. df["revenue"] returns a single column as a Series, while df[["revenue"]] returns a one-column DataFrame.
#    The distinction matters when a function or operation needs a DataFrame (2D) instead of a Series (1D).
#
# 3. Pandas can filter, calculate, and summarize thousands of rows in one line of code that I can rerun on new data,
#    instead of repeating manual steps in Excel.
import pandas as pd

# ---------- Exercise 1: Load it ----------
print("--- Exercise 1 ---")
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# ---------- Exercise 2: Filter by region ----------
print("\n--- Exercise 2 ---")
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# ---------- Exercise 3: Top 5 by revenue ----------
print("\n--- Exercise 3 ---")
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)  # index values are not 0-4 because the index wasn't reset

# ---------- Exercise 4: Two-condition filter ----------
print("\n--- Exercise 4 ---")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

# ---------- Exercise 5: A new column ----------
print("\n--- Exercise 5 ---")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

# ---------- Exercise 6: Unique values ----------
print("\n--- Exercise 6 ---")
print(df["region"].unique())
print(df["region"].value_counts())

# ---------- Exercise 7: Select columns ----------
print("\n--- Exercise 7 ---")
subset = df[["region", "product", "revenue"]]
print(subset.shape)

# ---------- Exercise 8: Save ----------
print("\n--- Exercise 8 ---")
df.to_csv("data/explored.csv", index=False)
print("Saved data/explored.csv")
import pandas as pd

# Load dataset
df = pd.read_csv("your_dataset.csv")

# ===================================================================
# 1. SORTING BY VALUES (SINGLE COLUMN)
# ===================================================================

print("--- Sort by Price (Ascending - Default) ---")
# Lowest to highest
print(df.sort_values(by="Price"))

print("\n--- Sort by Price (Descending) ---")
# Highest to lowest
print(df.sort_values(by="Price", ascending=False))


# ===================================================================
# 2. SORTING BY MULTIPLE COLUMNS
# ===================================================================

print("\n--- Sort by Category, then Price (Both Ascending) ---")
print(df.sort_values(by=["Category", "Price"]))

print("\n--- Sort by Category (Asc) and Price (Desc) ---")
# Pass a list of booleans to customize order per column
print(df.sort_values(by=["Category", "Price"], ascending=[True, False]))


# ===================================================================
# 3. SORTING BY INDEX
# ===================================================================

print("\n--- Sort by Index (Descending) ---")
# Useful after operations that shuffle the row numbers
print(df.sort_index(ascending=False))


# ===================================================================
# 4. SORTING A SINGLE SERIES (ONE COLUMN)
# ===================================================================

print("\n--- Standalone Series Sorting ---")
print(df["Price"].sort_values(ascending=False))


# ===================================================================
# 5. GETTING TOP / BOTTOM N VALUES (Quick Sorting Shortcuts)
# ===================================================================

print("\n--- Top 3 Highest Prices ---")
print(df.nlargest(3, "Price"))

print("\n--- Bottom 3 Smallest Stocks ---")
print(df.nsmallest(3, "Stock"))


# ===================================================================
# 6. SAVING THE SORTED DATAFRAME
# ===================================================================

# Option A: Assign to a new DataFrame variable
df_sorted = df.sort_values(by="Price", ascending=False)

# Option B: Modify the original DataFrame in place
# df.sort_values(by="Price", inplace=True)

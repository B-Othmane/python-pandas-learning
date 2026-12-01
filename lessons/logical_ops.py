import pandas as pd

# Load dataset
df = pd.read_csv("your_dataset.csv")

# ===================================================================
# SEARCH INDEX / KEYWORDS (Use Cmd + F to jump to a section):
# - SEARCH_AND_OPERATOR
# - SEARCH_OR_OPERATOR
# - SEARCH_NOT_OPERATOR
# - SEARCH_COMBINED_LOGIC
# - SEARCH_STRING_LOGIC
# ===================================================================


# ===================================================================
# 1. AND OPERATOR (&) [SEARCH_AND_OPERATOR]
# ===================================================================
# BOTH conditions must be True.
# IMPORTANT: Each individual condition MUST be wrapped in parentheses ().

print("--- AND (&): Category is Electronics AND Price > 100 ---")
print(df[(df["Category"] == "Electronics") & (df["Price"] > 100)])


# ===================================================================
# 2. OR OPERATOR (|) [SEARCH_OR_OPERATOR]
# ===================================================================
# AT LEAST ONE condition must be True.

print("\n--- OR (|): Category is Electronics OR Stock < 10 ---")
print(df[(df["Category"] == "Electronics") | (df["Stock"] < 10)])


# ===================================================================
# 3. NOT / NEGATION OPERATOR (~) [SEARCH_NOT_OPERATOR]
# ===================================================================
# Inverts a condition (True becomes False, False becomes True).

print("\n--- NOT (~): Category is NOT Electronics ---")
print(df[~(df["Category"] == "Electronics")])


# ===================================================================
# 4. COMBINING MULTIPLE OPERATORS [SEARCH_COMBINED_LOGIC]
# ===================================================================
# Combine AND, OR, and NOT together using proper grouping parentheses.

print("\n--- COMBINED: (Electronics OR Furniture) AND Price < 50 ---")
cond1 = (df["Category"] == "Electronics") | (df["Category"] == "Furniture")
cond2 = df["Price"] < 50
print(df[cond1 & cond2])

print("\n--- COMBINED: Price > 100 AND NOT Out of Stock ---")
print(df[(df["Price"] > 100) & ~(df["Stock"] == 0)])


# ===================================================================
# 5. LOGICAL FILTERING WITH STRING METHODS [SEARCH_STRING_LOGIC]
# ===================================================================
# String-based logic using .str accessor combined with logical operators.

print("\n--- STRING LOGIC: Product contains 'Phone' AND Price < 500 ---")
has_phone = df["Product"].str.contains("Phone", case=False, na=False)
cheap_price = df["Price"] < 500
print(df[has_phone & cheap_price])

print("\n--- STRING LOGIC: Category starts with 'E' OR ends with 's' ---")
starts_e = df["Category"].str.startswith("E", na=False)
ends_s = df["Category"].str.endswith("s", na=False)
print(df[starts_e | ends_s])

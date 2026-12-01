import pandas as pd

# -------------------------------------------------------------------
# LESSON: Initial Data Inspection & Info
# Load a CSV file into a DataFrame
# -------------------------------------------------------------------
df = pd.read_csv("penguins.csv")

# ===================================================================
# 1. STRUCTURAL METADATA (Shape, Columns, Index, Types)
# ===================================================================

print("--- DataFrame Shape (Rows, Columns) ---")
print(df.shape)

print("\n--- Column Names ---")
print(df.columns)

print("\n--- Index / Row Labels ---")
print(df.index)

print("\n--- Data Types per Column ---")
print(df.dtypes)


# ===================================================================
# 2. QUICK PREVIEWS (Head & Tail)
# ===================================================================

print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- Last 5 Rows ---")
print(df.tail())

# You can pass a number to see more or fewer rows:
print("\n--- First 3 Rows ---")
print(df.head(3))


# ===================================================================
# 3. ALL-IN-ONE OVERVIEWS
# ===================================================================

print("\n--- Full Technical Summary (Info) ---")
# Prints memory usage, row count, column names, data types, and non-null counts
df.info()

print("\n--- Quick Random Sample (3 Rows) ---")
print(df.sample(3))


# ===================================================================
# 4. SUMMARY STATISTICS & VALUES
# ===================================================================

print("\n--- Summary Statistics (Numeric Columns) ---")
# Generates mean, std, min, max, and percentiles
print(df.describe())

print("\n--- Summary Statistics (All Columns, including categorical) ---")
print(df.describe(include="all"))

print("\n--- Missing Values Count per Column ---")
print(df.isnull().sum())

print("\n--- Count of Unique Values per Column ---")
print(df.nunique())

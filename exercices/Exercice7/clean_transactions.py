import pandas as pd

df = pd.read_csv("transactions.csv")

# stores.csv cleaning:

# INITIAL RAW-DATA REPORT

print("\n================ RAW DATA REPORT ================\n")

print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nMissing values per column:")
print(df.isna().sum())

print(f"\nExact duplicate rows: {df.duplicated().sum()}")

print(
    f"Duplicate Customer_ID entries before normalization: "
    f"{df.duplicated(subset='transaction_id').sum()}"
)



# normalization:

columns = [
    "transaction_id",
    "store_id",
    "product_id"
]

for column in columns:
    df[column] = df[column].astype("string")
    df[column] = df[column].str.upper()
    df[column] = df[column].str.strip()


df.loc[df["quantity"] <= 0 , "quantity"] = pd.NA
df.loc[df["unit_price"] < 0 , "unit_price"] = pd.NA


# ----------- DATES --------------------------
date = df["date"]

opening_dates = pd.to_datetime(
    df["date"],
    errors="coerce",
    format="mixed",
)

missing_date_mask = date.isna()

invalid_date_mask = (
    date.notna()
    & opening_dates.isna()
)

print("\n================ DATE QUALITY ================\n")

print(f"Originally missing dates: {missing_date_mask.sum()}")
print(f"Invalid supplied dates:   {invalid_date_mask.sum()}")

if invalid_date_mask.any():
    print("\nInvalid date values:")

    invalid_dates_report = df.loc[
        invalid_date_mask,
        ["transaction_id"]
    ].copy()

    invalid_dates_report["Original_Date"] = (
        date[invalid_date_mask]
    )

    print(invalid_dates_report.to_string(index=False))


df["date"] = opening_dates

# Duplicates --------------------------------------------------------------------

duplicates = df[df.duplicated(keep=False)]

print(f" DUPPP EEE {duplicates.sort_values("store_id").head(30)}")

df = df.drop_duplicates().copy()

print(df.to_string())
# -------------------------------------------------------------------------------

# Dataset infos
print(df.info())
print("=================================")
print(df.isna().sum())
print("=================================")
print(df.duplicated().sum())
print("=================================")
print(df.shape)

df.to_csv('clean_transactions.csv', index=False)

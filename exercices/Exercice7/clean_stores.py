import pandas as pd

df = pd.read_csv("stores.csv")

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
    f"{df.duplicated(subset='store_id').sum()}"
)



# normalization:

stores_columns = [
    "city",
    "region"
]

for column in stores_columns:
    df[column] = df[column].astype("string") # change data type to string
    df[column] = df[column].str.strip() # Remove spaces (first and last)
    df[column] = df[column].replace("", pd.NA) # Replace space(empty) with nan
    df[column] = df[column].str.title() # Cpitalize names and surnames


df["store_id"] = df["store_id"].astype("string")
df["store_id"] = df["store_id"].str.upper()
df["store_id"] = df["store_id"].str.strip()

# ----------- DATES --------------------------
original_dates = df["opening_date"]

opening_dates = pd.to_datetime(
    df["opening_date"],
    errors="coerce",
    format="mixed",
)

missing_date_mask = original_dates.isna()

invalid_date_mask = (
    original_dates.notna()
    & opening_dates.isna()
)

print("\n================ DATE QUALITY ================\n")

print(f"Originally missing opening dates: {missing_date_mask.sum()}")
print(f"Invalid supplied opening dates:   {invalid_date_mask.sum()}")

if invalid_date_mask.any():
    print("\nInvalid date values:")

    invalid_dates_report = df.loc[
        invalid_date_mask,
        ["store_id"]
    ].copy()

    invalid_dates_report["Original_Opening_Date"] = (
        original_dates[invalid_date_mask]
    )

    print(invalid_dates_report.to_string(index=False))


df["opening_date"] = opening_dates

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

df.to_csv('clean_stores.csv', index=False)

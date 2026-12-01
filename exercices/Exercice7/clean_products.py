import pandas as pd

df = pd.read_csv("products.csv")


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
    f"{df.duplicated(subset='product_id').sum()}"
)



stores_columns = [
    "product_name",
    "category"
]

for column in stores_columns:
    df[column] = df[column].astype("string") # change data type to string
    df[column] = df[column].str.strip() # Remove spaces (first and last)
    df[column] = df[column].replace("", pd.NA) # Replace space(empty) with nan
    df[column] = df[column].str.title() # Cpitalize names and surnames


df["product_id"] = df["product_id"].astype("string")
df["product_id"] = df["product_id"].str.upper()
df["product_id"] = df["product_id"].str.strip()

df.loc[df["unit_cost"] < 0 , "unit_cost"] = pd.NA

# Duplicates --------------------------------------------------------------------

duplicates = df[df.duplicated(keep=False)]

print(f" DUPPP EEE {duplicates.sort_values("product_id").head(30)}")

df = df.drop_duplicates().copy()

print(df.to_string())

df.to_csv('clean_products.csv', index=False)

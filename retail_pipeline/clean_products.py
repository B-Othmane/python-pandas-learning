import pandas as pd
import utils as ut

df = pd.read_csv("raw_data/products.csv")

ut.raw_data_report(df, "product_id")

# ---------------------------------------------------------------------

columns1 = [
    "product_name",
    "category"
]

ut.normalize_names(df, columns1)

ut.normalize_string_ids(df, "product_id")

# Check ID anomalies and validation:-----------------------------------------

valid = df["product_id"].astype("string").str.match(r"^P\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

# ---------------------------------------------------------------------------

columns2 = [
    "unit_price",
    "unit_cost"
]

for column in columns2:
    df[column] = df[column].replace("", pd.NA)

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    ).astype(float)

df.loc[df["unit_cost"] < 0 , "unit_cost"] = pd.NA
df.loc[df["unit_price"] <= 0 , "unit_price"] = pd.NA



# Find / Remove exact duplicates: -------------------------------------------

df = ut.clean_exact_dupes(df, "product_id")

# Conflicting duplicates -----------------------------------------------------

df = ut.resolve_conflicting_ids(df, "product_id")

# Export valid / rejections --------------------------------------------------

products, rejected_products = ut.remove_missing_ids(
    df=df,
    id_columns=["product_id"],
    clean_output_path="clean_data/clean_products.csv",
    rejected_output_path="rejected_data/products_missing_ids.csv"
)

ut.clean_data_report(products, "product_id")

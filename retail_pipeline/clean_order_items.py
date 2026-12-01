import pandas as pd
import utils as ut

df = pd.read_csv("raw_data/order_items.csv")

ut.raw_data_report(df, "order_item_id")

# Numerics ------------------------------------------

ut.int_cleaning(df, "quantity")

df.loc[df["quantity"] <= 0 , "quantity"] = pd.NA

ut.float_cleaning(df, "unit_price")

df.loc[df["unit_price"] < 0 , "unit_price"] = pd.NA

# IDs: ----------------------------------------------

ut.normalize_string_ids(df, "order_item_id")

valid = df["order_item_id"].astype("string").str.match(r"^I\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

ut.normalize_string_ids(df, "order_id")

valid = df["order_id"].astype("string").str.match(r"^O\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

ut.normalize_string_ids(df, "product_id")

valid = df["product_id"].astype("string").str.match(r"^P\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

# Find / Remove exact duplicates: -------------------------------------------

df = ut.clean_exact_dupes(df, "order_item_id")

# Conflicting duplicates -----------------------------------------------------

df = ut.resolve_conflicting_ids(df, "order_item_id")

order_items, rejected_products = ut.remove_missing_ids(
    df=df,
    id_columns=["order_item_id","order_id","product_id"],
    clean_output_path="clean_data/clean_order_items.csv",
    rejected_output_path="rejected_data/order_items_missing_ids.csv"
)

ut.clean_data_report(order_items, "order_item_id")

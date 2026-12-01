import pandas as pd
import utils as ut

df = pd.read_csv("raw_data/customers.csv")

ut.raw_data_report(df, "customer_id")

# ---------------------------------------------------------------------

columns1 = [
    "customer_name",
    "city",
    "country"
]

ut.normalize_names(df, columns1)

ut.normalize_string_ids(df, "customer_id")

# Check ID anomalies and validation:-----------------------------------------

valid = df["customer_id"].astype("string").str.match(r"^C\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

# Dates -----------------------------------------------------------------------

df = ut.dates_cleaning(df, "customer_id", "signup_date")

# Find / Remove exact duplicates: -------------------------------------------

df = ut.clean_exact_dupes(df, "customer_id")

# Conflicting duplicates -----------------------------------------------------

df = ut.resolve_conflicting_ids(df, "customer_id")

# Export valid / rejections --------------------------------------------------

customers, rejected_customers = ut.remove_missing_ids(
    df=df,
    id_columns=["customer_id"],
    clean_output_path="clean_data/clean_customers.csv",
    rejected_output_path="rejected_data/customers_missing_ids.csv"
)

ut.clean_data_report(customers, "customer_id")

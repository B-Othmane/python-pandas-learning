import pandas as pd
import utils as ut

df = pd.read_csv("raw_data/orders.csv")

ut.raw_data_report(df, "order_id")

# IDs: ----------------------------------------------

ut.normalize_string_ids(df, "order_id")

valid = df["order_id"].astype("string").str.match(r"^O\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

ut.normalize_string_ids(df, "customer_id")

valid = df["customer_id"].astype("string").str.match(r"^C\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

# Dates -----------------------------------------------------------------------

df = ut.dates_cleaning(df, "order_id", "order_date")

# Status ----------------------------------------------------------------------

valid_status = [
        "completed",
        "cancelled",
        "pending",
        "refunded"
    ]

status_mapping = {
    # -------- COMPLETED --------
    "complete": "completed",
    "completed": "completed",
    "done": "completed",
    "finished": "completed",
    "finish": "completed",
    "fulfilled": "completed",
    "delivered": "completed",
    "success": "completed",
    "successful": "completed",
    "closed": "completed",
    "donee": "completed",

    # -------- CANCELLED --------
    "cancel": "cancelled",
    "cancelled": "cancelled",
    "canceled": "cancelled",
    "cancellation": "cancelled",
    "void": "cancelled",
    "voided": "cancelled",
    "rejected": "cancelled",
    "declined": "cancelled",

    # -------- PENDING --------
    "pending": "pending",
    "waiting": "pending",
    "wait": "pending",
    "processing": "pending",
    "in progress": "pending",
    "in_progress": "pending",
    "in-progress": "pending",
    "open": "pending",
    "queued": "pending",
    "created": "pending",
    "new": "pending",
    "awaiting": "pending",
    "on hold": "pending",
    "on_hold": "pending",

    # -------- REFUNDED --------
    "refund": "refunded",
    "refunded": "refunded",
    "returned": "refunded",
    "return": "refunded",
    "reimbursed": "refunded",
    "reimbursement": "refunded",
    "money back": "refunded",
}

ut.normalize_category(df= df, column="order_status", valid_values=valid_status, mapping=status_mapping)

# Find / Remove exact duplicates: -------------------------------------------

df = ut.clean_exact_dupes(df, "order_id")

# Conflicting duplicates -----------------------------------------------------

df = ut.resolve_conflicting_ids(df, "order_id")

# Export valid / rejections --------------------------------------------------

orders, rejected_orders = ut.remove_missing_ids(
    df=df,
    id_columns=["order_id", "customer_id"],
    clean_output_path="clean_data/clean_orders.csv",
    rejected_output_path="rejected_data/orders_missing_ids.csv"
)

ut.clean_data_report(orders, "order_id")

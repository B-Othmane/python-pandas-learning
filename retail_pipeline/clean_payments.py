import pandas as pd
import utils as ut

df = pd.read_csv("raw_data/payments.csv")

ut.raw_data_report(df, "payment_id")

# Numerics ------------------------------------------

ut.float_cleaning(df, "payment_amount")

df.loc[df["payment_amount"] < 0 , "payment_amount"] = pd.NA

# IDs: ----------------------------------------------

ut.normalize_string_ids(df, "order_id")

valid = df["order_id"].astype("string").str.match(r"^O\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

ut.normalize_string_ids(df, "payment_id")

valid = df["payment_id"].astype("string").str.match(r"^PAY\d+$", na=False)
anomalies = df[~valid]
print(f"Anomalies: {anomalies}")

# Dates -----------------------------------------------------------------------

df = ut.dates_cleaning(df, "payment_id", "payment_date")

# Payment method -------------------------------------------------------------

valid_method = [
    "digital_wallet",
    "credit_card",
    "paypal",
    "debit_card",
    "bank_transfer"
]

method_mapping = {

    # -------- DIGITAL WALLET --------
    "digital wallet": "digital_wallet",
    "digital-wallet": "digital_wallet",
    "ewallet": "digital_wallet",
    "e-wallet": "digital_wallet",
    "e wallet": "digital_wallet",
    "wallet": "digital_wallet",
    "mobile wallet": "digital_wallet",
    "apple pay": "digital_wallet",
    "applepay": "digital_wallet",
    "google pay": "digital_wallet",
    "googlepay": "digital_wallet",
    "gpay": "digital_wallet",
    "samsung pay": "digital_wallet",

    # -------- CREDIT CARD --------
    "credit card": "credit_card",
    "credit-card": "credit_card",
    "creditcard": "credit_card",
    "credit": "credit_card",
    "cc": "credit_card",
    "visa credit": "credit_card",
    "mastercard credit": "credit_card",
    "master card credit": "credit_card",

    # -------- PAYPAL --------
    "pay pal": "paypal",
    "pay-pal": "paypal",
    "paypal payment": "paypal",

    # -------- DEBIT CARD --------
    "debit card": "debit_card",
    "debit-card": "debit_card",
    "debitcard": "debit_card",
    "debit": "debit_card",
    "dc": "debit_card",
    "visa debit": "debit_card",
    "mastercard debit": "debit_card",
    "master card debit": "debit_card",

    # -------- BANK TRANSFER --------
    "bank transfer": "bank_transfer",
    "bank-transfer": "bank_transfer",
    "banktransfer": "bank_transfer",
    "bank": "bank_transfer",
    "wire transfer": "bank_transfer",
    "wire": "bank_transfer",
    "bank wire": "bank_transfer",
    "electronic transfer": "bank_transfer",
    "electronic bank transfer": "bank_transfer",
    "direct transfer": "bank_transfer",
}

ut.normalize_category(df, "payment_method", valid_method, method_mapping)


valid_status = [
    "paid",
    "cancelled",
    "pending",
    "refunded"
]

status_mapping = {

    # -------- PAID --------
    "pay": "paid",
    "payed": "paid",
    "payment complete": "paid",
    "payment completed": "paid",
    "payment successful": "paid",
    "successful": "paid",
    "success": "paid",
    "completed": "paid",
    "complete": "paid",
    "done": "paid",
    "settled": "paid",

    # -------- CANCELLED --------
    "cancel": "cancelled",
    "canceled": "cancelled",
    "cancellation": "cancelled",
    "void": "cancelled",
    "voided": "cancelled",
    "rejected": "cancelled",
    "declined": "cancelled",

    # -------- PENDING --------
    "waiting": "pending",
    "wait": "pending",
    "processing": "pending",
    "in progress": "pending",
    "in_progress": "pending",
    "in-progress": "pending",
    "awaiting": "pending",
    "open": "pending",
    "unpaid": "pending",

    # -------- REFUNDED --------
    "refund": "refunded",
    "returned": "refunded",
    "return": "refunded",
    "reimbursed": "refunded",
    "reimbursement": "refunded",
    "money back": "refunded",
}

ut.normalize_category(df, "payment_status", valid_status, status_mapping)

# Find / Remove exact duplicates: -------------------------------------------

df = ut.clean_exact_dupes(df, "payment_id")

# Conflicting duplicates -----------------------------------------------------

df = ut.resolve_conflicting_ids(df, "payment_id")

# Export valid / rejections --------------------------------------------------

payments, rejected_payments = ut.remove_missing_ids(
    df=df,
    id_columns=["payment_id", "order_id"],
    clean_output_path="clean_data/clean_payments.csv",
    rejected_output_path="rejected_data/payments_missing_ids.csv"
)

ut.clean_data_report(payments, "order_id")

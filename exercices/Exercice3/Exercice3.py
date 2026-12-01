"""
Exercise 3 — Dirty Customer File
Fully commented reference solution.

IMPORTANT:
This is not the only valid way to clean the dataset.

Data cleaning depends on BUSINESS RULES.
The code below makes those rules explicit so you can see the difference between:

    "Pandas can do this"
and
    "The business has decided we SHOULD do this"

Business assumptions used in this example
-----------------------------------------
1. Customer_ID must exist and must uniquely identify one customer.
2. Name must exist.
3. Signup_Date is critical because the business wants reliable signup/lifecycle analysis.
   Rows with missing or invalid signup dates are removed from the final analytical dataset.
4. Age is useful but NOT critical.
   Invalid/missing ages remain missing instead of causing the whole customer row to be deleted.
5. City is useful but NOT critical.
   Missing city does not delete the row.
6. Membership is useful but NOT critical.
   Missing membership does not delete the row.
7. The business owner has CONFIRMED that every customer in this extract is from Morocco.
   Therefore a missing Country value may safely be filled with "Morocco".
8. Conflicting rows with the same Customer_ID are NOT resolved automatically.
   They are exported for manual investigation and excluded from the trusted cleaned dataset.

If the owner gave different rules, the cleaning decisions should change.
"""

from pathlib import Path
import pandas as pd


# ============================================================
# 1. FILE PATHS
# ============================================================
# Using a path relative to this script is safer than assuming
# the terminal is currently opened in the correct folder.

BASE_DIR = Path(__file__).resolve().parent

RAW_FILE = BASE_DIR / "customers.csv"
CLEAN_FILE = BASE_DIR / "clean_customers.csv"
CONFLICT_FILE = BASE_DIR / "customer_id_conflicts.csv"
REJECTED_FILE = BASE_DIR / "rejected_customers.csv"


# ============================================================
# 2. LOAD RAW DATA
# ============================================================

raw_df = pd.read_csv(RAW_FILE)

# Keep raw_df untouched.
# This is important: if something goes wrong during cleaning,
# we still have the original imported data in memory.
clean_df = raw_df.copy()


# ============================================================
# 3. INITIAL RAW-DATA REPORT
# ============================================================

print("\n================ RAW DATA REPORT ================\n")

print(f"Rows: {raw_df.shape[0]}")
print(f"Columns: {raw_df.shape[1]}")

print("\nColumn names:")
print(raw_df.columns.tolist())

print("\nData types:")
print(raw_df.dtypes)

print("\nMissing values per column:")
print(raw_df.isna().sum())

print(f"\nExact duplicate rows: {raw_df.duplicated().sum()}")

# This duplicate-ID count is only a FIRST LOOK.
# We will check IDs again AFTER normalizing spaces/capitalization,
# because "C039" and " C039 " should logically be the same ID.
print(
    f"Duplicate Customer_ID entries before normalization: "
    f"{raw_df.duplicated(subset='Customer_ID').sum()}"
)
# Count dates that were provided but cannot be parsed as valid calendar dates.
invalid_dates = raw_df["Signup_Date"].notna() & pd.to_datetime(
    raw_df["Signup_Date"], errors="coerce", format="mixed"
).isna()

print(f"Invalid signup dates: {invalid_dates.sum()}")

# ============================================================
# 4. NORMALIZE BASIC TEXT FIRST
# ============================================================
# ORDER MATTERS.
#
# We normalize identifiers and text BEFORE making final duplicate
# or category decisions.
#
# Example:
#     " C039 "
# and
#     "C039"
#
# should not be treated as two different customer IDs.

text_columns = [
    "Customer_ID",
    "Name",
    "City",
    "Country",
    "Membership",
]

for column in text_columns:
    # Convert to pandas' dedicated string dtype.
    # It handles missing values better than forcing everything
    # into ordinary Python strings.
    clean_df[column] = clean_df[column].astype("string")

    # Remove spaces before/after the real value.
    clean_df[column] = clean_df[column].str.strip()

    # A value containing only spaces becomes "" after strip().
    # Treat that as genuinely missing.
    clean_df[column] = clean_df[column].replace("", pd.NA)


# Normalize ID formatting.
clean_df["Customer_ID"] = clean_df["Customer_ID"].str.upper()

# Normalize names for presentation.
clean_df["Name"] = clean_df["Name"].str.title()

# Normalize common categorical/location fields.
clean_df["City"] = clean_df["City"].str.title()
clean_df["Country"] = clean_df["Country"].str.title()
clean_df["Membership"] = clean_df["Membership"].str.title()


# ============================================================
# 5. STANDARDIZE KNOWN BUSINESS ALIASES
# ============================================================
# Automatic text cleanup cannot know that two DIFFERENT spellings
# represent the same real-world place.
#
# "Marrakesh" and "Marrakech" are not equal strings.
#
# Only apply mappings like this when the business has confirmed
# the canonical value.

CITY_ALIASES = {
    "Marrakesh": "Marrakech",
}

clean_df["City"] = clean_df["City"].replace(CITY_ALIASES)


# ============================================================
# 6. COUNTRY BUSINESS RULE
# ============================================================
# The owner has explicitly confirmed that this extract contains
# Moroccan customers only.
#
# Therefore filling a missing Country with "Morocco" is justified.
#
# If that assumption had NOT been confirmed, filling the value
# would be inventing data and we should leave it missing instead.

clean_df["Country"] = clean_df["Country"].fillna("Morocco")


# ============================================================
# 7. REMOVE TRUE DUPLICATE ROWS
# ============================================================
# An exact duplicate means the entire customer row is repeated.
#
# These are normally safe to deduplicate because the duplicate
# contains no additional information.

rows_before_exact_dedup = len(clean_df)

clean_df = clean_df.drop_duplicates().copy()

exact_duplicates_removed = rows_before_exact_dedup - len(clean_df)


# ============================================================
# 8. INVESTIGATE DUPLICATE CUSTOMER IDs
# ============================================================
# A repeated ID is NOT automatically the same as an exact duplicate.
#
# Example:
#     C014 | Hajar | Age 28 | Standard
#     C014 | Hajar | Age 29 | Premium
#
# Which row is correct?
# Pandas cannot know.
#
# Silently using drop_duplicates("Customer_ID") would make an
# unsupported business decision.
#
# Our business rule:
#     conflicting duplicate IDs must be manually reviewed.
#
# So:
# 1. save all conflicting rows;
# 2. remove them from the trusted analytical dataset for now.

duplicate_id_mask = clean_df.duplicated(
    subset="Customer_ID",
    keep=False
)

id_conflicts = clean_df.loc[duplicate_id_mask].copy()

if not id_conflicts.empty:
    print("\n================ ID CONFLICTS ================\n")
    print(
        id_conflicts
        .sort_values("Customer_ID")
        .to_string(index=False)
    )

    id_conflicts.to_csv(CONFLICT_FILE, index=False)

    print(
        f"\nConflicting customer records saved to:\n"
        f"{CONFLICT_FILE}"
    )

# Remove ALL unresolved conflicting versions from the trusted data.
clean_df = clean_df.loc[~duplicate_id_mask].copy()


# ============================================================
# 9. CLEAN / VALIDATE AGE
# ============================================================
# First preserve the text version so we can tell the difference
# between:
#
#     originally missing
# and
#     present but invalid
#
# Examples from this dataset:
#     "unknown"
#     "31 years"
#     "forty"
#
# Here we use a STRICT rule:
# Age should contain a number directly.
# Invalid representations become missing.
#
# We do NOT delete the customer because Age is not a critical field.

age_original = clean_df["Age"].copy()

clean_df["Age"] = pd.to_numeric(
    clean_df["Age"],
    errors="coerce",
)

invalid_age_mask = (
    age_original.notna()
    & clean_df["Age"].isna()
)

print("\n================ INVALID AGES ================\n")

if invalid_age_mask.any():
    print(
        clean_df.loc[
            invalid_age_mask,
            ["Customer_ID", "Name"]
        ]
        .assign(Original_Age=age_original[invalid_age_mask])
        .to_string(index=False)
    )
else:
    print("No invalid ages found.")


# Optional business validation:
# This company only accepts adult customers and treats values
# above 120 as impossible.
#
# Values outside the accepted range become missing.
# Again, we keep the customer row because Age is optional.

invalid_age_range_mask = (
    clean_df["Age"].notna()
    & ~clean_df["Age"].between(18, 120)
)

clean_df.loc[invalid_age_range_mask, "Age"] = pd.NA


# ============================================================
# 10. PARSE AND VALIDATE SIGNUP DATES
# ============================================================
# Dates arrive from CSV as text.
#
# pd.to_datetime(..., errors="coerce") attempts to parse them.
#
# Valid date:
#     "2024-01-15"
#       ↓
#     real pandas Timestamp
#
# Invalid date:
#     "2024-02-30"
#       ↓
#     NaT
#
# NaT means "Not a Time" and is Pandas' datetime equivalent
# of a missing value.

signup_original = clean_df["Signup_Date"].copy()

parsed_signup_dates = pd.to_datetime(
    clean_df["Signup_Date"],
    errors="coerce",
    format="mixed",
)


# ------------------------------------------------------------
# Missing date vs invalid date
# ------------------------------------------------------------
#
# Missing:
#     original value did not exist
#
# Invalid:
#     original value DID exist,
#     but pandas could not interpret it as a real calendar date.

missing_date_mask = signup_original.isna()

invalid_date_mask = (
    signup_original.notna()
    & parsed_signup_dates.isna()
)

print("\n================ DATE QUALITY ================\n")

print(f"Originally missing signup dates: {missing_date_mask.sum()}")
print(f"Invalid supplied signup dates:   {invalid_date_mask.sum()}")

if invalid_date_mask.any():
    print("\nInvalid date values:")

    invalid_dates_report = clean_df.loc[
        invalid_date_mask,
        ["Customer_ID", "Name"]
    ].copy()

    invalid_dates_report["Original_Signup_Date"] = (
        signup_original[invalid_date_mask]
    )

    print(invalid_dates_report.to_string(index=False))


# Store the successfully parsed dates.
# Invalid values become NaT automatically.
clean_df["Signup_Date"] = parsed_signup_dates


# ============================================================
# 11. VALIDATE MEMBERSHIP CATEGORIES
# ============================================================
# After normalization we expect only these categories.
#
# Missing membership is allowed by our business assumptions.
# Unexpected non-missing values are converted to missing so they
# do not become fake extra categories in analysis.

VALID_MEMBERSHIPS = {
    "Basic",
    "Standard",
    "Premium",
}

invalid_membership_mask = (
    clean_df["Membership"].notna()
    & ~clean_df["Membership"].isin(VALID_MEMBERSHIPS)
)

if invalid_membership_mask.any():
    print("\n================ INVALID MEMBERSHIPS ================\n")

    print(
        clean_df.loc[
            invalid_membership_mask,
            ["Customer_ID", "Membership"]
        ].to_string(index=False)
    )

    clean_df.loc[
        invalid_membership_mask,
        "Membership"
    ] = pd.NA


# ============================================================
# 12. APPLY CRITICAL-FIELD BUSINESS RULES
# ============================================================
# This is one of the MOST IMPORTANT ideas in data cleaning.
#
# We should not write:
#     clean_df.dropna()
#
# just because missing values exist.
#
# Whether a row should be dropped depends on WHAT is missing.
#
# The owner says these fields are essential:
#     Customer_ID
#     Name
#     Signup_Date
#
# If one is missing, the row cannot be trusted for the intended
# customer lifecycle analysis.
#
# Age, City, and Membership are useful but optional.

CRITICAL_COLUMNS = [
    "Customer_ID",
    "Name",
    "Signup_Date",
]

critical_missing_mask = clean_df[
    CRITICAL_COLUMNS
].isna().any(axis=1)

rejected_customers = clean_df.loc[
    critical_missing_mask
].copy()

if not rejected_customers.empty:
    rejected_customers.to_csv(
        REJECTED_FILE,
        index=False,
    )

    print("\n================ REJECTED ROWS ================\n")

    print(
        rejected_customers[
            [
                "Customer_ID",
                "Name",
                "Signup_Date",
            ]
        ].to_string(index=False)
    )

    print(
        f"\nRejected rows saved to:\n"
        f"{REJECTED_FILE}"
    )

clean_df = clean_df.loc[
    ~critical_missing_mask
].copy()


# ============================================================
# 13. FINAL INTEGRITY CHECKS
# ============================================================

final_duplicate_ids = clean_df.duplicated(
    subset="Customer_ID",
    keep=False,
)

final_invalid_dates = clean_df["Signup_Date"].isna()


# ============================================================
# 14. FINAL CLEANING REPORT
# ============================================================

print("\n================ FINAL CLEANING REPORT ================\n")

print(f"Raw rows:                         {len(raw_df)}")
print(f"Clean rows:                       {len(clean_df)}")
print(f"Exact duplicate rows removed:     {exact_duplicates_removed}")
print(f"Conflict rows sent for review:    {len(id_conflicts)}")
print(f"Rows rejected for critical data:  {len(rejected_customers)}")

print("\nMissing values in final dataset:")
print(clean_df.isna().sum())

print(
    f"\nDuplicate IDs remaining: "
    f"{final_duplicate_ids.sum()}"
)

print(
    f"Invalid/missing critical dates remaining: "
    f"{final_invalid_dates.sum()}"
)

print("\nFinal data types:")
print(clean_df.dtypes)


# ============================================================
# 15. SAVE THE TRUSTED CLEAN DATASET
# ============================================================

clean_df.to_csv(
    CLEAN_FILE,
    index=False,
)

print(
    f"\nClean dataset saved to:\n"
    f"{CLEAN_FILE}"
)


# ============================================================
# 16. OPTIONAL PREVIEW
# ============================================================

print("\n================ CLEAN DATA PREVIEW ================\n")

print(clean_df.head(10).to_string(index=False))


"""
KEY LESSONS FROM THIS EXERCISE
==============================

1. Cleaning order matters.
   Normalize identifiers BEFORE relying on duplicate-ID checks.

2. Exact duplicate row != conflicting duplicate ID.
   One is usually safe to deduplicate.
   The other requires investigation.

3. Missing and invalid are not always the same.
   A missing date means no value was supplied.
   An invalid date means a value was supplied but it was not valid.

4. errors="coerce" is useful because it converts unparseable data
   into missing values that can then be inspected and handled.

5. Never drop every row containing any NaN by default.
   Ask which columns are actually critical to the business.

6. Never fill missing data just because you know how.
   Filling Country with Morocco is justified HERE only because the
   fictional owner explicitly confirmed that rule.

7. Preserve raw data.
   The raw input is evidence. Cleaning should create a new version.

8. Preserve unresolved problems.
   Conflicting IDs are exported instead of silently destroyed.

9. Pandas syntax is only half of data cleaning.
   The other half is deciding what the data SHOULD mean.
"""

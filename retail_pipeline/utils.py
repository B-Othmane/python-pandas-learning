import os
from pathlib import Path

import pandas as pd

def raw_data_report(df, id):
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
        f"Duplicate {id} entries before normalization: "
        f"{df.duplicated(subset=id).sum()}"
    )

def clean_data_report(df, id):
    print("\n================ CLEAN DATA REPORT ================\n")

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
        f"Duplicate {id} entries after cleaning: "
        f"{df.duplicated(subset=id).sum()}"
    )

def int_cleaning(df, col):

    df[col] = df[col].replace("", pd.NA)

    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    ).astype("Int64")

def float_cleaning(df, col):

    df[col] = df[col].replace("", pd.NA)

    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    ).astype(float)

def normalize_names(df, columns):

    for column in columns:
        df[column] = df[column].astype("string") # change data type to string
        df[column] = df[column].str.strip() # Remove spaces (first and last)
        df[column] = df[column].replace("", pd.NA) # Replace space(empty) with nan
        df[column] = df[column].str.title() # Cpitalize names and surnames

def normalize_category(df, column, valid_values, mapping=None):

    # -------- NORMALIZE TEXT --------
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", " ", regex=True)
        .str.replace(r"[?!.,]+$", "", regex=True)
    )

    # Empty strings -> NA
    df[column] = df[column].replace("", pd.NA)

    # -------- APPLY MAPPING --------
    if mapping is not None:
        df[column] = df[column].replace(mapping)

    # -------- FIND INVALID VALUES --------
    invalid_mask = (
        df[column].notna()
        & ~df[column].isin(valid_values)
    )

    if invalid_mask.any():
        print(f"\nUnknown values in '{column}':")

        print(
            df.loc[invalid_mask, column]
            .value_counts()
        )

    # Invalid values -> NA
    df.loc[invalid_mask, column] = pd.NA

    return df

def normalize_string_ids(df, column):

    df[column] = df[column].astype("string") # change data type to string
    df[column] = df[column].str.strip() # Remove spaces (first and last)
    df[column] = df[column].replace("", pd.NA) # Replace space(empty) with nan
    df[column] = df[column].str.upper() # Upper letters

def dates_cleaning(df, id, column):

    # ----------- DATES --------------------------
    date = df[column]

    dates = pd.to_datetime(
        df[column],
        errors="coerce",
        format="mixed",
    )

    missing_date_mask = date.isna()

    invalid_date_mask = (
        date.notna()
        & dates.isna()
    )

    print("\n================ DATE QUALITY ================\n")

    print(f"Originally missing dates: {missing_date_mask.sum()}")
    print(f"Invalid supplied dates:   {invalid_date_mask.sum()}")

    if invalid_date_mask.any():
        print("\nInvalid date values:")

        invalid_dates_report = df.loc[
            invalid_date_mask,
            [id]
        ].copy()

        invalid_dates_report["Original_Date"] = (
            date[invalid_date_mask]
        )

        print(invalid_dates_report.to_string(index=False))


    df[column] = dates
    return df

def clean_exact_dupes(df, id):
    duplicates = df[df.duplicated(keep=False)]

    print(f"Duplicates: {duplicates.sort_values(id).head(30)}")

    df = df.drop_duplicates().copy()

    return df

def export_cleaned_df(df, file_name):
    df.to_csv(file_name, index=False)

def resolve_conflicting_ids(df, id):
    duplicate_mask = df[id].notna() & df.duplicated(
        subset=id,
        keep=False
    )

    duplicate_rows = df[duplicate_mask].copy()

    if duplicate_rows.empty:
        print("No conflicting IDs found.")
        return df

    if os.getenv("RETAIL_CONFLICT_POLICY", "interactive") == "reject":
        reject_path = Path("rejected_data") / f"{id}_conflicts.csv"
        reject_path.parent.mkdir(exist_ok=True)
        duplicate_rows["rejection_reason"] = f"Conflicting rows for {id}"
        duplicate_rows.to_csv(reject_path, index=False)
        print(f"Quarantined {len(duplicate_rows)} conflicting rows in {reject_path}")
        return df.loc[~duplicate_mask].copy()

    resolved_rows = []

    for duplicate_id, group in duplicate_rows.groupby(id):

        print("\n" + "=" * 50)
        print(f"Resolving: {duplicate_id}")
        print("=" * 50)

        print(group.to_string(index=False))

        conflicting_columns = []

        for column in group.columns:

            if column == id:
                continue

            if group[column].nunique(dropna=False) > 1:
                conflicting_columns.append(column)

        # Exact duplicate: just keep one copy.
        if len(conflicting_columns) == 0:
            resolved_rows.append(
                group.iloc[0].copy()
            )
            continue

        trusted_row = group.iloc[0].copy()

        for column in conflicting_columns:

            existing_values = (
                group[column]
                .drop_duplicates()
                .tolist()
            )

            print(f"\nColumn: {column}")
            print(f"Existing values: {existing_values}")

            user_value = input(
                f"Enter trusted value for {column}: "
            )

            # Keep datatype consistent.
            if pd.api.types.is_integer_dtype(df[column]):
                user_value = int(user_value)

            elif pd.api.types.is_float_dtype(df[column]):
                user_value = float(user_value)

            elif pd.api.types.is_datetime64_any_dtype(df[column]):
                user_value = pd.to_datetime(
                    user_value,
                    errors="raise"
                )

            trusted_row[column] = user_value

        resolved_rows.append(trusted_row)

    # Remove only the conflicting records. Missing IDs reach their own rejection step.
    clean_df = df.loc[~duplicate_mask].copy()

    # Add the resolved versions.
    resolved_df = pd.DataFrame(resolved_rows)

    clean_df = pd.concat(
        [clean_df, resolved_df],
        ignore_index=True
    )

    return clean_df

def remove_missing_ids(
    df,
    id_columns,
    clean_output_path,
    rejected_output_path
):
    """
    Remove rows that are missing any required ID column.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame to validate.

    id_columns : list[str]
        ID columns that must not be missing.
        Example:
        ["order_item_id", "order_id", "product_id"]

    clean_output_path : str
        Where to save accepted rows.

    rejected_output_path : str
        Where to save rows rejected because of missing IDs.

    Returns
    -------
    clean_df, rejected_df
    """

    df = df.copy()

    # -----------------------------------------
    # Check that requested columns actually exist
    # -----------------------------------------
    missing_columns = [
        col for col in id_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Columns not found in DataFrame: {missing_columns}"
        )

    # -----------------------------------------
    # Treat empty/whitespace-only IDs as missing
    # -----------------------------------------
    for col in id_columns:
        df[col] = df[col].replace(
            r"^\s*$",
            pd.NA,
            regex=True
        )

    # -----------------------------------------
    # True when ANY required ID is missing
    # -----------------------------------------
    missing_id_mask = df[id_columns].isna().any(axis=1)

    # Rejected rows
    rejected_df = df[missing_id_mask].copy()

    # Trusted rows
    clean_df = df[~missing_id_mask].copy()

    # -----------------------------------------
    # Record why each rejected row was rejected
    # -----------------------------------------
    if rejected_df.empty:
        rejected_df["rejection_reason"] = pd.Series(dtype="string")
    else:

        rejected_df["rejection_reason"] = (
            rejected_df[id_columns]
            .isna()
            .apply(
                lambda row:
                "Missing: " +
                ", ".join(
                    row.index[row].tolist()
                ),
                axis=1
            )
        )

    # -----------------------------------------
    # Create folders automatically if necessary
    # -----------------------------------------
    Path(clean_output_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    Path(rejected_output_path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # -----------------------------------------
    # Export
    # -----------------------------------------
    clean_df.to_csv(
        clean_output_path,
        index=False
    )

    rejected_df.to_csv(
        rejected_output_path,
        index=False
    )

    # -----------------------------------------
    # Report
    # -----------------------------------------
    print("=" * 50)
    print("MISSING ID VALIDATION")
    print("=" * 50)
    print(f"Required IDs: {id_columns}")
    print(f"Rows before: {len(df)}")
    print(f"Accepted:    {len(clean_df)}")
    print(f"Rejected:    {len(rejected_df)}")
    print("=" * 50)

    return clean_df, rejected_df

def assert_primary_key(df, key_column, table_name="table"):
    """Fail if a table still has missing or duplicate primary keys."""

    if key_column not in df.columns:
        raise ValueError(
            f"{table_name}: column '{key_column}' does not exist."
        )

    missing_count = df[key_column].isna().sum()

    duplicate_rows = df[
        df[key_column].duplicated(keep=False)
    ]

    duplicate_ids = (
        duplicate_rows[key_column]
        .dropna()
        .unique()
        .tolist()
    )

    problems = []

    if missing_count > 0:
        problems.append(
            f"{missing_count} missing '{key_column}' value(s)"
        )

    if duplicate_ids:
        problems.append(
            f"{len(duplicate_ids)} duplicated '{key_column}' ID(s). "
            f"Examples: {duplicate_ids[:10]}"
        )

    if problems:
        raise ValueError(
            f"{table_name} failed primary-key validation:\n- "
            + "\n- ".join(problems)
        )

    print(
        f"{table_name}: primary key '{key_column}' passed "
        f"({len(df)} rows, 0 missing, 0 duplicates)."
    )

def validate_foreign_keys(child_df, relationships):
    """
    Split a child table into trusted and rejected rows.

    relationships is a list of dictionaries like:

    {
        "child_column": "customer_id",
        "parent_df": customers,
        "parent_column": "customer_id",
        "parent_name": "customers"
    }

    A row is rejected if any checked foreign key is missing or is
    not found in the corresponding parent table.

    If a row fails multiple relationships, all reasons are kept in
    the 'rejection_reason' column.
    """

    df = child_df.copy()

    rejection_reason = pd.Series(
        "",
        index=df.index,
        dtype="string",
    )

    rejected_mask = pd.Series(
        False,
        index=df.index,
    )

    for relationship in relationships:
        child_column = relationship["child_column"]
        parent_df = relationship["parent_df"]
        parent_column = relationship["parent_column"]
        parent_name = relationship.get(
            "parent_name",
            "parent_table",
        )

        if child_column not in df.columns:
            raise ValueError(
                f"Child column '{child_column}' does not exist."
            )

        if parent_column not in parent_df.columns:
            raise ValueError(
                f"Parent column '{parent_column}' does not exist "
                f"in {parent_name}."
            )

        valid_parent_ids = (
            parent_df[parent_column]
            .dropna()
            .unique()
        )

        missing_mask = df[child_column].isna()

        if missing_mask.any():
            message = f"Missing {child_column}"

            rejection_reason.loc[missing_mask] = (
                rejection_reason.loc[missing_mask]
                .apply(
                    lambda current:
                    f"{current} | {message}"
                    if current
                    else message
                )
            )

        unknown_mask = (
            df[child_column].notna()
            & ~df[child_column].isin(valid_parent_ids)
        )

        if unknown_mask.any():
            message = (
                f"{child_column} not found in {parent_name}"
            )

            rejection_reason.loc[unknown_mask] = (
                rejection_reason.loc[unknown_mask]
                .apply(
                    lambda current:
                    f"{current} | {message}"
                    if current
                    else message
                )
            )

        rejected_mask = (
            rejected_mask
            | missing_mask
            | unknown_mask
        )

    trusted_df = df[
        ~rejected_mask
    ].copy()

    rejected_df = df[
        rejected_mask
    ].copy()

    rejected_df["rejection_reason"] = (
        rejection_reason.loc[rejected_df.index]
    )

    trusted_df.reset_index(drop=True, inplace=True)
    rejected_df.reset_index(drop=True, inplace=True)

    return trusted_df, rejected_df

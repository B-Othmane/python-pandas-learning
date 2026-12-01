import pandas as pd

def resolve_conflicting_ids(df, id_column):
    duplicate_mask = df.duplicated(
        subset=id_column,
        keep=False
    )

    duplicate_rows = df[duplicate_mask].copy()

    if duplicate_rows.empty:
        print("No conflicting IDs found.")
        return df

    resolved_rows = []

    for duplicate_id, group in duplicate_rows.groupby(id_column):

        print("\n" + "=" * 50)
        print(f"Resolving: {duplicate_id}")
        print("=" * 50)

        print(group.to_string(index=False))

        conflicting_columns = []

        for column in group.columns:

            if column == id_column:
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

    # Get every duplicated ID.
    duplicate_ids = duplicate_rows[id_column].unique()

    # Remove all old conflicting rows.
    clean_df = df[
        ~df[id_column].isin(duplicate_ids)
    ].copy()

    # Add the resolved versions.
    resolved_df = pd.DataFrame(resolved_rows)

    clean_df = pd.concat(
        [clean_df, resolved_df],
        ignore_index=True
    )

    return clean_df

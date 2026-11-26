
import pandas as pd


def clean_data(df, id_column, numeric_columns, text_columns,
               numeric_strategy="median", text_strategy="unknown"):

    if df is None or df.empty:
        print("No data available for cleaning.")
        return None

    data = df.copy()
    rows_before = len(data)

    print("\nMissing values before cleaning:")
    print(data.isna().sum())

    missing_before = data.isna().sum()

    # Remove exact duplicate rows
    data = data.drop_duplicates()
    exact_duplicates = rows_before - len(data)

    # Remove duplicate IDs
    before_id_check = len(data)
    data = data.drop_duplicates(subset=[id_column], keep="first")
    duplicate_ids = before_id_check - len(data)

    # Convert numeric columns and identify invalid marks
    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

        if column in ["maths", "science", "english"]:
            data.loc[
                (data[column] < 0) | (data[column] > 100),
                column
            ] = pd.NA

        if column == "quantity":
            data.loc[data[column] < 0, column] = pd.NA

    # Fill missing numeric values
    numeric_filled = 0

    for column in numeric_columns:
        count = data[column].isna().sum()

        if numeric_strategy == "mean":
            fill_value = data[column].mean()
        elif numeric_strategy == "median":
            fill_value = data[column].median()
        elif numeric_strategy == "zero":
            fill_value = 0
        else:
            raise ValueError("Choose mean, median or zero.")

        if pd.isna(fill_value):
            fill_value = 0

        data[column] = data[column].fillna(fill_value)
        numeric_filled += count

    # Fill missing text values
    text_filled = 0

    for column in text_columns:
        count = data[column].isna().sum()

        if text_strategy == "unknown":
            data[column] = data[column].fillna("Unknown")
        elif text_strategy == "drop":
            data = data.dropna(subset=[column])
        else:
            raise ValueError("Choose unknown or drop.")

        if text_strategy == "unknown":
            text_filled += count

    print("\n========== CLEANING SUMMARY ==========")
    print("Rows before cleaning:", rows_before)
    print("Exact duplicates removed:", exact_duplicates)
    print("Duplicate IDs removed:", duplicate_ids)
    print("Missing values before cleaning:", missing_before.to_dict())
    print("Numeric values filled:", numeric_filled)
    print("Text values filled:", text_filled)
    print("Rows after cleaning:", len(data))
    print("======================================")

    return data

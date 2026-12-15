
import pandas as pd
import numpy as np


def clean_data(df):

    print("\n========== DATA CLEANING ==========")

    df = df.copy()

    # Remove duplicate show IDs
    df = df.drop_duplicates(subset=["show_id"])

    # Clean text columns
    text_columns = [
        "type", "title", "director", "cast",
        "country", "rating", "duration",
        "listed_in", "description"
    ]

    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()

    # Replace blank strings with missing values
    df[text_columns] = df[text_columns].replace("", pd.NA)

    # Fill missing descriptive fields
    fill_columns = ["director", "cast", "country", "rating"]

    for col in fill_columns:
        df[col] = df[col].fillna("Unknown")

    # Convert date column
    df["date_added"] = pd.to_datetime(
        df["date_added"].str.strip(),
        format="%B %d, %Y",
        errors="coerce"
    )

    # Convert release year to numeric
    df["release_year"] = pd.to_numeric(
        df["release_year"],
        errors="coerce"
    )

    # Extract numeric duration
    df["duration_value"] = pd.to_numeric(
        df["duration"].str.extract(r"(\d+)")[0],
        errors="coerce"
    )

    # Extract duration unit
    df["duration_unit"] = df["duration"].str.extract(
        r"([A-Za-z]+)"
    )[0]

    # Extract year added
    df["year_added"] = df["date_added"].dt.year

    # Create content age
    df["content_age"] = (
        df["year_added"] - df["release_year"]
    )

    print("Cleaning completed!")
    print("Rows after cleaning:", len(df))
    print("\nRemaining missing values:")
    print(df.isnull().sum())

    return df


import os
import pandas as pd
import numpy as np


def advanced_pandas_analysis(df):

    os.makedirs("reports", exist_ok=True)

    print("\n========== ADVANCED PANDAS ANALYSIS ==========")

    # 1. GROUPBY + AGG
    print("\n1. Content Type Summary")

    type_summary = df.groupby("type").agg(
        total_titles=("show_id", "count"),
        average_release_year=("release_year", "mean"),
        unique_directors=(
            "director",
            lambda x: x[x != "Unknown"].nunique()
        )
    ).reset_index()

    print(type_summary)

    type_summary.to_csv(
        "reports/advanced_type_summary.csv",
        index=False
    )

    # 2. PIVOT TABLE
    print("\n2. Year-wise Movie and TV Show Pivot")

    year_pivot = pd.pivot_table(
        df,
        index="release_year",
        columns="type",
        values="show_id",
        aggfunc="count",
        fill_value=0
    )

    print(year_pivot.tail(10))

    year_pivot.to_csv(
        "reports/year_type_pivot.csv"
    )

    # 3. CROSSTAB: Rating vs Content Type
    print("\n3. Rating vs Content Type")

    rating_table = pd.crosstab(
        df["rating"],
        df["type"]
    )

    print(rating_table)

    rating_table.to_csv(
        "reports/rating_type_crosstab.csv"
    )

    # 4. TRANSFORM: Percentage within content type
    print("\n4. Content Type Percentage")

    df_copy = df.copy()

    type_counts = df_copy.groupby("type")[
        "show_id"
    ].transform("count")

    df_copy["type_percentage"] = (
        100 / type_counts
    )

    print(
        df_copy[
            ["title", "type", "type_percentage"]
        ].head()
    )

    # 5. APPLY: Classify release periods
    print("\n5. Release Period Classification")

    def classify_period(year):

        if pd.isna(year):
            return "Unknown"

        year = int(year)

        if year < 2000:
            return "Before 2000"

        elif year < 2010:
            return "2000-2009"

        elif year < 2020:
            return "2010-2019"

        else:
            return "2020 onwards"

    df_copy["release_period"] = (
        df_copy["release_year"].apply(classify_period)
    )

    print(df_copy["release_period"].value_counts())

    period_report = (
        df_copy.groupby(
            ["release_period", "type"]
        )["show_id"]
        .count()
        .reset_index(name="total_titles")
    )

    period_report.to_csv(
        "reports/release_period_report.csv",
        index=False
    )

    # 6. EXPLODE: Individual genres
    print("\n6. Genre Analysis")

    genre_df = df_copy[
        df_copy["listed_in"].notna()
    ].copy()

    genre_df["genre"] = genre_df[
        "listed_in"
    ].str.split(",")

    genre_df = genre_df.explode("genre")

    genre_df["genre"] = genre_df[
        "genre"
    ].str.strip()

    genre_df = genre_df[
        genre_df["genre"] != ""
    ]

    genre_report = (
        genre_df.groupby(["genre", "type"])
        .size()
        .reset_index(name="total_titles")
    )

    print(
        genre_report.sort_values(
            "total_titles",
            ascending=False
        ).head(15)
    )

    genre_report.to_csv(
        "reports/advanced_genre_report.csv",
        index=False
    )

    # 7. MERGE: Combine genre and type summaries
    print("\n7. Merge Genre and Type Data")

    merged_report = pd.merge(
        genre_report,
        type_summary[["type", "total_titles"]],
        on="type",
        how="left",
        suffixes=("_genre", "_type")
    )

    print(merged_report.head(10))

    merged_report.to_csv(
        "reports/merged_genre_report.csv",
        index=False
    )

    # 8. TOP DIRECTORS
    print("\n8. Top 10 Directors")

    director_df = df_copy[
        df_copy["director"] != "Unknown"
    ].copy()

    director_df["director"] = (
        director_df["director"].str.split(",")
    )

    director_df = director_df.explode("director")

    director_df["director"] = (
        director_df["director"].str.strip()
    )

    top_directors = (
        director_df["director"]
        .value_counts()
        .head(10)
    )

    print(top_directors)

    top_directors.to_csv(
        "reports/top_directors.csv"
    )

    # 9. DURATION ANALYSIS BY CONTENT TYPE
    print("\n9. Duration Summary")

    duration_summary = (
        df_copy.dropna(subset=["duration_value"])
        .groupby("type")
        .agg(
            average_duration=("duration_value", "mean"),
            maximum_duration=("duration_value", "max"),
            minimum_duration=("duration_value", "min"),
            total_records=("show_id", "count")
        )
        .reset_index()
    )

    print(duration_summary)

    duration_summary.to_csv(
        "reports/advanced_duration_summary.csv",
        index=False
    )

    print("\nAdvanced Pandas Analysis Completed!")

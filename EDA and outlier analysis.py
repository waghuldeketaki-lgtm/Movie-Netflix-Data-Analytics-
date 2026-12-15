
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def run_eda(df):

    os.makedirs("reports", exist_ok=True)

    print("\n========== EXPLORATORY DATA ANALYSIS ==========")

    # 1. Dataset overview
    print("\n1. Dataset Overview")

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("Duplicate show IDs:", df["show_id"].duplicated().sum())

    print("\nData types:")
    print(df.dtypes)

    # 2. Missing and unknown values
    print("\n2. Missing and Unknown Values")

    missing_report = pd.DataFrame({
        "Missing_Count": df.isna().sum(),
        "Missing_Percentage": (
            df.isna().mean() * 100
        ).round(2)
    })

    print(missing_report)

    missing_report.to_csv(
        "reports/eda_missing_values.csv"
    )

    unknown_report = {}

    for column in ["director", "cast", "country", "rating"]:
        if column in df.columns:
            unknown_report[column] = (
                df[column].eq("Unknown").sum()
            )

    print("\nUnknown values:")
    print(pd.Series(unknown_report))

    # 3. Release year distribution
    print("\n3. Release Year Statistics")

    years = df["release_year"].dropna().to_numpy()

    print("Mean:", np.mean(years))
    print("Median:", np.median(years))
    print("Standard deviation:", np.std(years))
    print("25th percentile:", np.percentile(years, 25))
    print("75th percentile:", np.percentile(years, 75))

    # 4. Movie duration outliers using IQR
    print("\n4. Movie Duration Outlier Analysis")

    movie_durations = df.loc[
        df["type"] == "Movie",
        "duration_value"
    ].dropna()

    q1 = movie_durations.quantile(0.25)
    q3 = movie_durations.quantile(0.75)

    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    outliers = movie_durations[
        (movie_durations < lower_limit) |
        (movie_durations > upper_limit)
    ]

    print("Q1:", q1)
    print("Q3:", q3)
    print("IQR:", iqr)
    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)
    print("Potential outliers:", len(outliers))

    outliers.to_csv(
        "reports/movie_duration_outliers.csv",
        index=False
    )

    # 5. TV show seasons
    print("\n5. TV Show Season Analysis")

    tv_seasons = df.loc[
        df["type"] == "TV Show",
        "duration_value"
    ].dropna()

    if not tv_seasons.empty:
        print("Average seasons:", tv_seasons.mean())
        print("Maximum seasons:", tv_seasons.max())
        print("Minimum seasons:", tv_seasons.min())

    # 6. Movie duration distribution
    plt.figure(figsize=(10, 5))

    sns.histplot(
        movie_durations,
        bins=30,
        kde=True
    )

    plt.title("Movie Duration Distribution")
    plt.xlabel("Duration in Minutes")
    plt.ylabel("Number of Movies")

    plt.tight_layout()
    plt.savefig("reports/08_eda_movie_duration.png")
    plt.close()

    # 7. Movie duration boxplot
    plt.figure(figsize=(10, 4))

    sns.boxplot(x=movie_durations)

    plt.title("Movie Duration - Outlier Detection")
    plt.xlabel("Duration in Minutes")

    plt.tight_layout()
    plt.savefig("reports/09_movie_duration_boxplot.png")
    plt.close()

    # 8. Release year distribution
    plt.figure(figsize=(10, 5))

    sns.histplot(
        years,
        bins=30,
        kde=True
    )

    plt.title("Content Release Year Distribution")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")

    plt.tight_layout()
    plt.savefig("reports/10_release_year_distribution.png")
    plt.close()

    # 9. Correlation analysis for movies only
    print("\n6. Movie Release Year and Duration Correlation")

    movie_data = df.loc[
        df["type"] == "Movie",
        ["release_year", "duration_value"]
    ].dropna()

    if len(movie_data) > 1:

        correlation = movie_data.corr(
            method="spearman"
        )

        print(correlation)

        plt.figure(figsize=(6, 4))

        sns.heatmap(
            correlation,
            annot=True,
            cmap="coolwarm",
            fmt=".2f"
        )

        plt.title("Movie Data Correlation")

        plt.tight_layout()
        plt.savefig("reports/11_movie_correlation.png")
        plt.close()

        correlation.to_csv(
            "reports/movie_correlation.csv"
        )

    print("\nEDA completed successfully!")
    print("EDA reports and charts saved!")

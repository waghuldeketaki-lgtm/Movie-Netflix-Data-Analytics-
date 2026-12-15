
import pandas as pd
import numpy as np


def basic_analysis(df):

    print("\n========== BASIC ANALYSIS ==========")

    print("Total content:", len(df))

    print("\nContent types:")
    print(df["type"].value_counts())

    print("\nRelease year statistics:")
    print(df["release_year"].describe())

    print("\nUnique directors:", df["director"].nunique())

    print("\nUnique countries:", df.loc[
        df["country"] != "Unknown", "country"
    ].nunique())

    print("\nUnique genres:", df["listed_in"].nunique())


def content_type_analysis(df):

    print("\n========== MOVIES VS TV SHOWS ==========")

    counts = df["type"].value_counts()

    percentages = df["type"].value_counts(normalize=True) * 100

    result = pd.DataFrame({
        "Count": counts,
        "Percentage": percentages.round(2)
    })

    print(result)

    return result


def yearly_analysis(df):

    print("\n========== YEARLY RELEASE ANALYSIS ==========")

    result = (
        df.groupby(["release_year", "type"])
        .size()
        .unstack(fill_value=0)
        .sort_index()
    )

    print(result.tail(15))

    return result


def rating_analysis(df):

    print("\n========== RATING ANALYSIS ==========")

    result = df["rating"].value_counts()

    print(result)

    return result


def genre_analysis(df):

    print("\n========== GENRE ANALYSIS ==========")

    genres = (
        df.assign(
            genre=df["listed_in"].str.split(",")
        )
        .explode("genre")
    )

    genres["genre"] = genres["genre"].str.strip()

    result = genres["genre"].value_counts()

    print("\nTop 15 Genres:")
    print(result.head(15))

    return result


def country_analysis(df):

    print("\n========== COUNTRY ANALYSIS ==========")

    countries = (
        df.loc[df["country"] != "Unknown"]
        .assign(
            country=df.loc[
                df["country"] != "Unknown", "country"
            ].str.split(",")
        )
        .explode("country")
    )

    countries["country"] = countries["country"].str.strip()

    result = countries["country"].value_counts()

    print("\nTop 15 Countries:")
    print(result.head(15))

    return result


def duration_analysis(df):

    print("\n========== DURATION ANALYSIS ==========")

    movies = df[df["type"] == "Movie"]

    tv_shows = df[df["type"] == "TV Show"]

    print("\nMovie duration statistics:")
    print(movies["duration_value"].describe())

    print("\nTV Show season statistics:")
    print(tv_shows["duration_value"].describe())


def numpy_analysis(df):

    print("\n========== NUMPY STATISTICS ==========")

    years = df["release_year"].dropna().to_numpy()

    durations = df["duration_value"].dropna().to_numpy()

    print("Average release year:", np.mean(years))

    print("Median release year:", np.median(years))

    print("Standard deviation:", np.std(years))

    print("Minimum release year:", np.min(years))

    print("Maximum release year:", np.max(years))

    print("Average duration value:", np.mean(durations))

    print("Maximum duration value:", np.max(durations))

    print("Minimum duration value:", np.min(durations))


def save_reports(df):

    df.to_csv(
        "reports/cleaned_amazon_prime.csv",
        index=False
    )

    print("\nCleaned dataset exported successfully!")

    # Export genre report
    genre_data = (
        df.assign(genre=df["listed_in"].str.split(","))
        .explode("genre")
    )

    genre_data["genre"] = genre_data["genre"].str.strip()

    genre_report = genre_data["genre"].value_counts()

    genre_report.to_csv("reports/genre_report.csv")

    # Export rating report
    df["rating"].value_counts().to_csv(
        "reports/rating_report.csv"
    )

    print("Analysis reports exported successfully!")

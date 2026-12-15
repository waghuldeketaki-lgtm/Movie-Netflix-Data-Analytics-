
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os


sns.set_theme(style="darkgrid")


def create_visualizations(df):

    os.makedirs("reports", exist_ok=True)

    # 1. Movies vs TV Shows
    plt.figure(figsize=(8, 5))

    sns.countplot(
        data=df,
        x="type"
    )

    plt.title("Movies vs TV Shows")
    plt.xlabel("Content Type")
    plt.ylabel("Number of Titles")

    plt.savefig("reports/01_content_types.png")
    plt.close()


    # 2. Top 10 Genres
    genres = (
        df.assign(genre=df["listed_in"].str.split(","))
        .explode("genre")
    )

    genres["genre"] = genres["genre"].str.strip()

    top_genres = genres["genre"].value_counts().head(10)

    plt.figure(figsize=(10, 6))

    sns.barplot(
        x=top_genres.values,
        y=top_genres.index
    )

    plt.title("Top 10 Amazon Prime Genres")
    plt.xlabel("Number of Titles")
    plt.ylabel("Genre")

    plt.tight_layout()
    plt.savefig("reports/02_top_genres.png")
    plt.close()


    # 3. Top 10 Countries
    country_df = df[df["country"] != "Unknown"]

    countries = (
        country_df.assign(
            country=country_df["country"].str.split(",")
        )
        .explode("country")
    )

    countries["country"] = countries["country"].str.strip()

    top_countries = countries["country"].value_counts().head(10)

    plt.figure(figsize=(10, 6))

    sns.barplot(
        x=top_countries.values,
        y=top_countries.index
    )

    plt.title("Top 10 Content-Producing Countries")
    plt.xlabel("Number of Titles")
    plt.ylabel("Country")

    plt.tight_layout()
    plt.savefig("reports/03_top_countries.png")
    plt.close()


    # 4. Ratings
    plt.figure(figsize=(10, 6))

    rating_counts = df["rating"].value_counts().head(10)

    sns.barplot(
        x=rating_counts.index,
        y=rating_counts.values
    )

    plt.title("Content Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Number of Titles")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("reports/04_ratings.png")
    plt.close()


    # 5. Release year trend
    yearly = df.groupby("release_year").size()

    plt.figure(figsize=(12, 5))

    yearly.plot(kind="line")

    plt.title("Content Release Year Trend")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")

    plt.tight_layout()
    plt.savefig("reports/05_release_trend.png")
    plt.close()


    # 6. Movie duration distribution
    movies = df[df["type"] == "Movie"]

    movie_duration = movies["duration_value"].dropna()

    plt.figure(figsize=(10, 5))

    sns.histplot(
        movie_duration,
        bins=30,
        kde=True
    )

    plt.title("Movie Duration Distribution")
    plt.xlabel("Duration in Minutes")
    plt.ylabel("Number of Movies")

    plt.tight_layout()
    plt.savefig("reports/06_movie_duration.png")
    plt.close()


    # 7. TV show seasons
    shows = df[df["type"] == "TV Show"]

    seasons = shows["duration_value"].dropna()

    plt.figure(figsize=(10, 5))

    sns.countplot(
        x=seasons.astype(int)
    )

    plt.title("TV Show Season Distribution")
    plt.xlabel("Number of Seasons")
    plt.ylabel("Number of TV Shows")

    plt.tight_layout()
    plt.savefig("reports/07_tv_seasons.png")
    plt.close()


    print("\nAll 7 charts saved in reports folder!")

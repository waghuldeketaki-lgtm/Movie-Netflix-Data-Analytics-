
import os
import pandas as pd


def generate_business_insights(df):

    os.makedirs("reports", exist_ok=True)

    print("\n========== BUSINESS INTELLIGENCE ==========")

    insights = []

    # 1. Total content
    total = len(df)

    insights.append(
        f"Total content records analyzed: {total}"
    )

    # 2. Movie vs TV Show
    type_counts = df["type"].value_counts()

    for content_type, count in type_counts.items():

        percentage = (count / total) * 100

        message = (
            f"{content_type}: {count} titles "
            f"({percentage:.2f}% of the catalog)"
        )

        insights.append(message)

    # 3. Most popular genre by title count
    genre_data = df[
        df["listed_in"].notna()
    ].copy()

    genre_data["genre"] = (
        genre_data["listed_in"].str.split(",")
    )

    genre_data = genre_data.explode("genre")

    genre_data["genre"] = genre_data[
        "genre"
    ].str.strip()

    top_genre = genre_data["genre"].value_counts()

    if not top_genre.empty:

        insights.append(
            f"Most frequently listed genre: "
            f"{top_genre.index[0]} "
            f"({top_genre.iloc[0]} title-genre entries)"
        )

    # 4. Top country
    country_data = df[
        df["country"].notna() &
        (df["country"] != "Unknown")
    ].copy()

    country_data["country"] = (
        country_data["country"].str.split(",")
    )

    country_data = country_data.explode("country")

    country_data["country"] = (
        country_data["country"].str.strip()
    )

    top_country = country_data["country"].value_counts()

    if not top_country.empty:

        insights.append(
            f"Country with the most catalog entries: "
            f"{top_country.index[0]} "
            f"({top_country.iloc[0]} country-title entries)"
        )

    # 5. Most common rating
    ratings = df.loc[
        df["rating"].notna() &
        (df["rating"] != "Unknown"),
        "rating"
    ].value_counts()

    if not ratings.empty:

        insights.append(
            f"Most common content rating: "
            f"{ratings.index[0]} "
            f"({ratings.iloc[0]} titles)"
        )

    # 6. Average movie duration
    movie_duration = df.loc[
        df["type"] == "Movie",
        "duration_value"
    ].dropna()

    if not movie_duration.empty:

        insights.append(
            f"Average movie duration: "
            f"{movie_duration.mean():.2f} minutes"
        )

    # 7. Average TV show seasons
    tv_seasons = df.loc[
        df["type"] == "TV Show",
        "duration_value"
    ].dropna()

    if not tv_seasons.empty:

        insights.append(
            f"Average TV show length: "
            f"{tv_seasons.mean():.2f} seasons"
        )

    # 8. Most common release year
    release_years = df["release_year"].dropna()

    if not release_years.empty:

        common_year = release_years.value_counts()

        insights.append(
            f"Most frequent release year: "
            f"{common_year.index[0]} "
            f"({common_year.iloc[0]} titles)"
        )

    # 9. Content added by year
    added_years = df["year_added"].dropna()

    if not added_years.empty:

        yearly_added = added_years.value_counts().sort_index()

        insights.append(
            f"Year with the most additions in the dataset: "
            f"{yearly_added.idxmax()} "
            f"({yearly_added.max()} titles)"
        )

    # Display findings
    for number, insight in enumerate(insights, start=1):

        print(f"{number}. {insight}")

    # Save business report
    with open(
        "reports/business_insights.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "AMAZON PRIME BUSINESS INSIGHTS\n"
        )

        file.write("=" * 45 + "\n\n")

        for number, insight in enumerate(
            insights,
            start=1
        ):

            file.write(
                f"{number}. {insight}\n"
            )

    print("\nBusiness insights report exported!")

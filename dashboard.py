
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages


def create_dashboard(df):

    os.makedirs("reports", exist_ok=True)

    sns.set_theme(style="whitegrid")

    # Prepare data
    total_titles = len(df)

    type_counts = df["type"].value_counts()

    movie_count = type_counts.get("Movie", 0)
    tv_count = type_counts.get("TV Show", 0)

    # Genre analysis
    genre_data = df[
        df["listed_in"].notna()
    ].copy()

    genre_data["genre"] = (
        genre_data["listed_in"].str.split(",")
    )

    genre_data = genre_data.explode("genre")

    genre_data["genre"] = (
        genre_data["genre"].str.strip()
    )

    top_genres = (
        genre_data["genre"].value_counts().head(10)
    )

    # Country analysis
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

    top_countries = (
        country_data["country"].value_counts().head(10)
    )

    # Rating analysis
    rating_counts = (
        df.loc[df["rating"] != "Unknown", "rating"]
        .value_counts()
        .head(10)
    )

    # Year analysis
    yearly_data = (
        df.dropna(subset=["release_year"])
        .groupby("release_year")
        .size()
        .sort_index()
    )

    # Movie duration
    movie_duration = df.loc[
        df["type"] == "Movie",
        "duration_value"
    ].dropna()

    # Create dashboard
    fig, axes = plt.subplots(
        3, 2,
        figsize=(18, 19)
    )

    fig.suptitle(
        "AMAZON PRIME EXECUTIVE ANALYTICS DASHBOARD",
        fontsize=20,
        fontweight="bold"
    )

    # 1. KPI cards
    ax = axes[0, 0]

    ax.axis("off")

    kpis = [
        ("TOTAL TITLES", f"{total_titles:,}"),
        ("MOVIES", f"{movie_count:,}"),
        ("TV SHOWS", f"{tv_count:,}")
    ]

    for i, (label, value) in enumerate(kpis):

        x = 0.16 + i * 0.34

        ax.text(
            x, 0.65, value,
            fontsize=24,
            fontweight="bold",
            ha="center",
            transform=ax.transAxes
        )

        ax.text(
            x, 0.42, label,
            fontsize=11,
            ha="center",
            transform=ax.transAxes
        )

    ax.set_title("KEY PERFORMANCE INDICATORS")

    # 2. Movies vs TV Shows
    sns.barplot(
        x=type_counts.index,
        y=type_counts.values,
        ax=axes[0, 1]
    )

    axes[0, 1].set_title("MOVIES VS TV SHOWS")
    axes[0, 1].set_xlabel("Content Type")
    axes[0, 1].set_ylabel("Number of Titles")

    # 3. Top Genres
    sns.barplot(
        x=top_genres.values,
        y=top_genres.index,
        ax=axes[1, 0]
    )

    axes[1, 0].set_title("TOP 10 GENRES")
    axes[1, 0].set_xlabel("Number of Genre Entries")
    axes[1, 0].set_ylabel("Genre")

    # 4. Top Countries
    sns.barplot(
        x=top_countries.values,
        y=top_countries.index,
        ax=axes[1, 1]
    )

    axes[1, 1].set_title("TOP 10 COUNTRIES")
    axes[1, 1].set_xlabel("Number of Country Entries")
    axes[1, 1].set_ylabel("Country")

    # 5. Release Year Trend
    axes[2, 0].plot(
        yearly_data.index,
        yearly_data.values,
        marker="o"
    )

    axes[2, 0].set_title("CONTENT RELEASE YEAR TREND")
    axes[2, 0].set_xlabel("Release Year")
    axes[2, 0].set_ylabel("Number of Titles")

    # 6. Movie Duration
    sns.histplot(
        movie_duration,
        bins=30,
        kde=True,
        ax=axes[2, 1]
    )

    axes[2, 1].set_title("MOVIE DURATION DISTRIBUTION")
    axes[2, 1].set_xlabel("Duration in Minutes")
    axes[2, 1].set_ylabel("Number of Movies")

    # Rating summary in subtitle
    if not rating_counts.empty:

        common_rating = rating_counts.index[0]

        fig.text(
            0.5, 0.025,
            f"Most common rating: {common_rating}",
            ha="center",
            fontsize=12
        )

    plt.tight_layout(rect=[0, 0.04, 1, 0.96])

    # Save PNG
    png_path = "reports/amazon_prime_dashboard.png"

    fig.savefig(
        png_path,
        dpi=300,
        bbox_inches="tight"
    )

    # Save PDF
    pdf_path = "reports/amazon_prime_dashboard.pdf"

    with PdfPages(pdf_path) as pdf:
        pdf.savefig(
            fig,
            bbox_inches="tight"
        )

    plt.close(fig)

    print("\nDashboard created successfully!")
    print("PNG:", png_path)
    print("PDF:", pdf_path)

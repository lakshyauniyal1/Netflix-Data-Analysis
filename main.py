# ==========================================
# NETFLIX DATA ANALYSIS
# Author : Lakshya
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------------
# Load Dataset
# ------------------------------------------

try:
    df = pd.read_csv("data/netflix_titles.csv")
    print("\nDataset Loaded Successfully!\n")

except FileNotFoundError:
    print("Dataset not found!")
    exit()

# ------------------------------------------
# Basic Information
# ------------------------------------------

print("=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

print("\nRows and Columns")
print(df.shape)

print("\nColumn Names")
print(df.columns.tolist())

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows")
print(df.duplicated().sum())

print("\nFirst Five Rows")
print(df.head())

# ------------------------------------------
# Remove Duplicate Records
# ------------------------------------------

df.drop_duplicates(inplace=True)

print("\nDuplicates Removed Successfully!")

# ------------------------------------------
# Missing Value Handling
# ------------------------------------------

df["director"] = df["director"].fillna("Unknown")

df["cast"] = df["cast"].fillna("Unknown")

df["country"] = df["country"].fillna("Unknown")

df["rating"] = df["rating"].fillna("Not Rated")

df["date_added"] = df["date_added"].fillna("Unknown")

# ------------------------------------------
# Date Cleaning
# ------------------------------------------
df["date_added"] = (
    df["date_added"]
    .fillna("")
    .astype(str)
    .str.strip()
)

df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

print("\nDate Column Cleaned Successfully!")

# ------------------------------------------
# Final Missing Values
# ------------------------------------------

print("\nRemaining Missing Values")

print(df.isnull().sum())

# ------------------------------------------
# Save Clean Dataset
# ------------------------------------------

df.to_csv("data/netflix_cleaned.csv", index=False)

print("\nClean Dataset Saved Successfully!")

print("\nPROJECT PART-1 COMPLETED")


print("\n" + "="*60)
print("MOVIES VS TV SHOWS")
print("="*60)

type_count = df["type"].value_counts()

print(type_count)

plt.figure(figsize=(6,5))

sns.countplot(data=df, x="type", hue="type", palette="Set2", legend=False)

plt.title("Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Count")

plt.tight_layout()
plt.show()

print("\n" + "="*60)
print("TOP 10 COUNTRIES")
print("="*60)

top_country = df["country"].value_counts().head(10)

print(top_country)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_country.values,
    y=top_country.index,
    hue=top_country.index,
    palette="viridis",
    legend=False
)

plt.title("Top 10 Countries")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()
plt.show()

print("\n" + "="*60)
print("CONTENT RATINGS")
print("="*60)

ratings = df["rating"].value_counts()

print(ratings)

plt.figure(figsize=(12,6))

sns.countplot(
    data=df,
    y="rating",
    order=df["rating"].value_counts().index,
    hue="rating",
    palette="coolwarm",
    legend=False
)

plt.title("Content Ratings")

plt.tight_layout()

plt.show()

print("\n" + "="*60)
print("LATEST RELEASE YEARS")
print("="*60)

print(df["release_year"].value_counts().head(10))

plt.figure(figsize=(14,6))

top_year = df["release_year"].value_counts().head(15)

sns.barplot(
    x=top_year.index,
    y=top_year.values,
    hue=top_year.index,
    palette="magma",
    legend=False
)

plt.title("Top Release Years")

plt.xlabel("Year")

plt.ylabel("Titles")

plt.tight_layout()

plt.show() 

print("\n" + "="*60)
print("TOP 10 DIRECTORS")
print("="*60)

top_directors = (
    df[df["director"] != "Unknown"]["director"]
    .value_counts()
    .head(10)
)

print(top_directors)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_directors.values,
    y=top_directors.index,
    hue=top_directors.index,
    palette="rocket",
    legend=False
)

plt.title("Top 10 Directors on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Director")

plt.tight_layout()
plt.show()

genres = (
    df["listed_in"]
    .str.split(", ")
    .explode()
)

top_genres = genres.value_counts().head(10)

print("\nTop Genres\n")
print(top_genres)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index,
    hue=top_genres.index,
    palette="mako",
    legend=False
)

plt.title("Top 10 Genres on Netflix")
plt.xlabel("Titles")
plt.ylabel("Genre")

plt.tight_layout()
plt.show()

movies = df[df["type"] == "Movie"]

movie_year = movies["release_year"].value_counts().sort_index()

plt.figure(figsize=(15,6))

plt.plot(
    movie_year.index,
    movie_year.values,
    linewidth=2
)

plt.title("Movies Released Per Year")

plt.xlabel("Year")

plt.ylabel("Number of Movies")

plt.grid(True)

plt.tight_layout()

plt.show()

shows = df[df["type"] == "TV Show"]

show_year = shows["release_year"].value_counts().sort_index()

plt.figure(figsize=(15,6))

plt.plot(
    show_year.index,
    show_year.values,
    linewidth=2
)

plt.title("TV Shows Released Per Year")

plt.xlabel("Year")

plt.ylabel("Number of TV Shows")

plt.grid(True)

plt.tight_layout()

plt.show()

print("\n" + "="*60)
print("BUSINESS INSIGHTS")
print("="*60)

print(f"Total Titles : {len(df)}")

print(f"Movies : {(df['type']=='Movie').sum()}")

print(f"TV Shows : {(df['type']=='TV Show').sum()}")

print(f"Top Country : {df['country'].value_counts().idxmax()}")

print(f"Top Director : {top_directors.index[0]}")

print(f"Top Genre : {top_genres.index[0]}")

print(f"Most Common Rating : {df['rating'].value_counts().idxmax()}")

plt.figure(figsize=(7,7))

df["type"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Movies vs TV Shows Distribution")

plt.ylabel("")

plt.show()

content_added = (
    df.dropna(subset=["date_added"])
    .groupby(df["date_added"].dt.year)
    .size()
)

plt.figure(figsize=(14,6))

plt.plot(
    content_added.index,
    content_added.values,
    marker="o",
    linewidth=2
)

plt.title("Content Added to Netflix Over the Years")

plt.xlabel("Year")

plt.ylabel("Titles Added")

plt.grid(True)

plt.tight_layout()

plt.show()

movie_duration = (
    df[df["type"]=="Movie"]["duration"]
    .str.replace(" min","",regex=False)
)

movie_duration = pd.to_numeric(
    movie_duration,
    errors="coerce"
)

plt.figure(figsize=(12,6))

sns.histplot(
    movie_duration,
    bins=25,
    kde=True
)

plt.title("Movie Duration Distribution")

plt.xlabel("Minutes")

plt.ylabel("Movies")

plt.tight_layout()

plt.show()

rating_data = df["rating"].value_counts().head(10)

plt.figure(figsize=(8,8))

plt.pie(
    rating_data.values,
    labels=rating_data.index,
    autopct="%1.1f%%"
)

plt.title("Top Content Ratings")

plt.show()

# -----------------------------
# Dashboard Summary
# -----------------------------

# Count unique countries correctly
countries = (
    df["country"]
    .dropna()
    .str.split(", ")
    .explode()
    .str.strip()
)

countries = countries[countries != "Unknown"]

print("\n")
print("=" * 70)
print("NETFLIX DASHBOARD SUMMARY")
print("=" * 70)

print(f"📺 Total Content : {len(df)}")

print(f"🎬 Movies : {(df['type'] == 'Movie').sum()}")

print(f"📽 TV Shows : {(df['type'] == 'TV Show').sum()}")

print(f"🌍 Countries : {countries.nunique()}")

print(f"🎭 Genres : {genres.nunique()}")

print(f"🎬 Directors : {df[df['director'] != 'Unknown']['director'].nunique()}")

print(f"⭐ Ratings : {df['rating'].nunique()}")

print("=" * 70)

actors = (
    df["cast"]
    .str.split(", ")
    .explode()
)

actors = actors[actors!="Unknown"]

top_actor = actors.value_counts().head(15)

plt.figure(figsize=(13,7))

sns.barplot(
    x=top_actor.values,
    y=top_actor.index,
    hue=top_actor.index,
    palette="crest",
    legend=False
)

plt.title("Top 15 Actors on Netflix")

plt.xlabel("Titles")

plt.ylabel("Actor")

plt.tight_layout()

plt.show()

print("\n" + "="*60)
print("TOP 10 COUNTRIES")
print("="*60)

country_data = (
    df["country"]
    .dropna()
    .str.split(", ")
    .explode()
    .str.strip()
)

country_data = country_data[country_data != "Unknown"]

top_country = country_data.value_counts().head(10)

print(top_country)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_country.values,
    y=top_country.index,
    hue=top_country.index,
    palette="viridis",
    legend=False
)

plt.title("Top 10 Countries on Netflix")
plt.xlabel("Titles")
plt.ylabel("Country")

plt.tight_layout()
plt.show()

added_year = (
    df.dropna(subset=["date_added"])
)

added_year["year_added"] = added_year["date_added"].dt.year

top_added = added_year["year_added"].value_counts().sort_index()

plt.figure(figsize=(14,6))

sns.lineplot(
    x=top_added.index,
    y=top_added.values,
    marker="o"
)

plt.title("Content Added Per Year")

plt.xlabel("Year")

plt.ylabel("Titles Added")

plt.grid(True)

plt.tight_layout()

plt.show()

movie_percent = round(
    (df["type"]=="Movie").sum()/len(df)*100,
    2
)

tv_percent = round(
    (df["type"]=="TV Show").sum()/len(df)*100,
    2
)

print("\n")
print("="*60)

print("CONTENT DISTRIBUTION")

print("="*60)

print(f"Movies : {movie_percent}%")

print(f"TV Shows : {tv_percent}%")

print("\n")
print("="*60)
print("OLDEST MOVIES")
print("="*60)

old_movies = (
    df[df["type"]=="Movie"]
    .sort_values("release_year")
    [["title","release_year"]]
    .head(10)
)

print(old_movies)

print("\n")
print("="*60)
print("LATEST MOVIES")
print("="*60)

latest_movies = (
    df[df["type"]=="Movie"]
    .sort_values("release_year",ascending=False)
    [["title","release_year"]]
    .head(10)
)

print(latest_movies)

genre_data = genres.value_counts().head(15)

plt.figure(figsize=(9,9))

plt.pie(
    genre_data.values,
    labels=genre_data.index,
    autopct="%1.1f%%"
)

plt.title("Top Genres")

plt.show()

print("\n")
print("="*70)
print("EXECUTIVE SUMMARY")
print("="*70)

print("Netflix dataset analyzed successfully.")

print(f"Total records analyzed : {len(df)}")

print(f"Most common genre : {genres.value_counts().idxmax()}")

print(f"Top producing country : {country_data.value_counts().idxmax()}")

print(f"Most common rating : {df['rating'].value_counts().idxmax()}")

print(f"Top director : {top_directors.index[0]}")

print("="*70)

from wordcloud import WordCloud

print("\nGenerating Genre WordCloud...")

genre_text = " ".join(genres.dropna())

wordcloud = WordCloud(
    width=1200,
    height=600,
    background_color="white"
).generate(genre_text)

plt.figure(figsize=(15,7))

plt.imshow(wordcloud)

plt.axis("off")

plt.title("Netflix Genre WordCloud")

plt.show()

actor_text = " ".join(
    actors.dropna()
)

wordcloud = WordCloud(
    width=1200,
    height=600,
    background_color="black"
).generate(actor_text)

plt.figure(figsize=(15,7))

plt.imshow(wordcloud)

plt.axis("off")

plt.title("Most Popular Actors")

plt.show()

df.to_csv(
    "Netflix_Cleaned_Data.csv",
    index=False
)

print("Dataset exported successfully.")

top_country.to_csv(
    "Top_Countries.csv"
)

print("Top Countries exported.")

top_directors.to_csv(
    "Top_Directors.csv"
)

print("Top Directors exported.")

print("\n")

print("="*70)

print("FINAL PROJECT REPORT")

print("="*70)

print("Project Name : Netflix Data Analysis")

print("Language : Python")

print("Libraries :")

print("✔ Pandas")

print("✔ NumPy")

print("✔ Matplotlib")

print("✔ Seaborn")

print("✔ WordCloud")

print()

print("Dataset Successfully Cleaned")

print("Exploratory Data Analysis Completed")

print("Visualizations Generated")

print("Business Insights Generated")

print("CSV Reports Exported")

print()

print("STATUS : PROJECT COMPLETED")

print("="*70)
#%% Introduction

# This is my first Video Game Sales EDA project, combining my Pandas, NumPy and Matplotlib skills.
# The goal is to extract useful insights and visualizations from this dataset.
# This dataset focuses mainly on sales and categorical information.
# It does not include prices, ratings, reviews, player counts, or development costs,
# so the analysis cannot fully explain why certain games sold better beyond platform, genre, publisher, year, and region.
# I will be explaining more about this in the last section of this file, which is the Limitations section!

#%% Imports

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)

os.makedirs("figures", exist_ok=True)

#%% Data Loading

df = pd.read_csv("vgsales.csv")
print(df.head(10))

#%% Initial Inspection

print("Shape of the Sales DataFrame:", df.shape)

print("DataFrame Columns:")
print(df.columns)

print("A sample of 5 different rows:")
print(df.sample(5))

print("Missing values per column:")
print(df.isna().sum())

print("Infinite values per numeric column:")
print(np.isinf(df.select_dtypes(include=[np.number])).sum())

print("Number of duplicated rows:")
print(df.duplicated().sum())

# We can conclude from the number of missing values that most missing values are in the "Year" and "Publisher" columns.
# The rest of the columns seem to have no missing values.

print("Important statistical values about the Sales DataFrame:")
print(df.describe())

#%% Data Cleaning

# In this part, I mainly focused on cleaning the "Year" and "Publisher" columns since they're the only columns with missing values.

df_clean = df.drop_duplicates().copy()

# I will not be filling missing values of the "Year" column with the average,
# because that wouldn't make sense logically and would create fake historical data.

df_clean["Rank"] = df_clean["Rank"].astype(int)

df_clean["Publisher"] = df_clean["Publisher"].fillna("Unknown Publisher")

sales_columns = ["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales", "Global_Sales"]
df_clean[sales_columns] = df_clean[sales_columns].round(2)

#%% Exploratory Analysis

# This part is the part that matters the most out of all the rest,
# as we will get most of our inferences from the EDA.

average_global_sales = df_clean["Global_Sales"].mean()

conditions = [
    df_clean["Global_Sales"] >= average_global_sales,
    df_clean["Global_Sales"] < average_global_sales
]

choices = ["Above Average Sales", "Below Average Sales"]

df_clean["Global_Sales_Status"] = np.select(conditions, choices, default="Unknown")

# Platform analysis: total sales and average sales per game answer different questions,
# so I wanted to look at both.

platform_analysis = df_clean.groupby("Platform").agg(
    total_global_sales=("Global_Sales", "sum"),
    avg_global_sales=("Global_Sales", "mean"),
    total_na_sales=("NA_Sales", "sum"),
    total_eu_sales=("EU_Sales", "sum"),
    total_jp_sales=("JP_Sales", "sum"),
    total_other_sales=("Other_Sales", "sum"),
    nb_games=("Name", "count")
).reset_index().sort_values(by="total_global_sales", ascending=False)

print("Top 5 Selling Platforms Globally:")
print(platform_analysis.head())

platform_avg_analysis = df_clean.groupby("Platform").agg(
    avg_global_sales=("Global_Sales", "mean"),
    avg_na_sales=("NA_Sales", "mean"),
    avg_eu_sales=("EU_Sales", "mean"),
    avg_jp_sales=("JP_Sales", "mean"),
    avg_other_sales=("Other_Sales", "mean"),
    nb_games=("Name", "count")
).reset_index().sort_values(by="avg_global_sales", ascending=False)

print("Top 5 Platforms that had the highest average game sales globally:")
print(platform_avg_analysis.head())

# Year analysis
# I'm only removing missing years for the year based analysis, not from the whole dataset, as this can be pretty tricky..

year_df = df_clean.dropna(subset=["Year"]).copy()
year_df["Year"] = year_df["Year"].astype(int)

year_analysis = year_df.groupby("Year").agg(
    total_global_sales=("Global_Sales", "sum"),
    avg_global_sales=("Global_Sales", "mean"),
    nb_games=("Name", "count")
).reset_index()

top_years_by_total_sales = year_analysis.sort_values(
    by="total_global_sales",
    ascending=False
)

top_years_by_avg_sales = year_analysis.sort_values(
    by="avg_global_sales",
    ascending=False
)

year_region_sales = year_df.groupby("Year").agg(
    total_na_sales=("NA_Sales", "sum"),
    total_eu_sales=("EU_Sales", "sum")
).reset_index().sort_values(by="Year")

print("Year Region Sales:")
print(year_region_sales.head(10))

print("Top 5 Selling Release Years Globally:")
print(top_years_by_total_sales.head())

print("Top 5 Years that had the highest average game sales globally:")
print(top_years_by_avg_sales.head())

# Genre analysis

genre_analysis = df_clean.groupby("Genre").agg(
    total_global_sales=("Global_Sales", "sum"),
    avg_global_sales=("Global_Sales", "mean"),
    nb_games=("Name", "count")
).reset_index().sort_values(by="total_global_sales", ascending=False)

print("Top 5 Selling Genres Globally:")
print(genre_analysis.head())

# Publisher analysis

publisher_analysis = df_clean.groupby("Publisher").agg(
    total_global_sales=("Global_Sales", "sum"),
    avg_global_sales=("Global_Sales", "mean"),
    nb_games=("Name", "count")
).reset_index().sort_values(by="total_global_sales", ascending=False)

print("Top 5 Selling Publishers Globally:")
print(publisher_analysis.head())

# Basic EDA Checks

print("Number of Unique Genres:", df_clean["Genre"].nunique())

print("Unique Genres:")
print(df_clean["Genre"].unique())

print("Number of Unique Games Sold:", df_clean["Name"].nunique())

print("Number of Games with above average/below average sales:")
print(df_clean["Global_Sales_Status"].value_counts())

print("Number of games released per year:")
print(year_df.groupby("Year")["Name"].count())

#%% Visualizations

# Bar Plot 1: Platform Analysis

avg_global_sales_platform = platform_analysis["total_global_sales"].mean()

color_conditions = [
    platform_analysis["total_global_sales"] >= avg_global_sales_platform,
    platform_analysis["total_global_sales"] < avg_global_sales_platform
]

color_choices = ["green", "red"]

colors_bar1 = np.select(color_conditions, color_choices, default="red")

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    platform_analysis["Platform"],
    platform_analysis["total_global_sales"],
    color=colors_bar1
)

ax.set_xlabel("Platform")
ax.set_ylabel("Total Global Sales (millions)")
ax.set_title("Total Global Sales per Platform")
ax.axhline(
    y=avg_global_sales_platform,
    linestyle="--",
    label="Average Global Sales"
)
ax.tick_params(axis="x", rotation=45)
ax.legend()

plt.tight_layout()
plt.savefig("figures/global_sales_per_platform.png", dpi=300, bbox_inches="tight")
plt.show()

# This bar chart suggests that, in this dataset, PS2 games contributed the highest total global sales among all platforms.

# Bar Plot 2: Year Analysis

top_10_years = top_years_by_total_sales.head(10)

avg_global_sales_year = top_10_years["total_global_sales"].mean()

color_conditions = [
    top_10_years["total_global_sales"] >= avg_global_sales_year,
    top_10_years["total_global_sales"] < avg_global_sales_year
]

color_choices = ["green", "red"]

colors_bar2 = np.select(color_conditions, color_choices, default="red")

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    top_10_years["Year"].astype(str),
    top_10_years["total_global_sales"],
    color=colors_bar2
)

ax.set_xlabel("Game Release Year")
ax.set_ylabel("Total Global Sales (millions)")
ax.set_title("Top 10 Release Years by Total Global Sales")
ax.axhline(
    y=avg_global_sales_year,
    linestyle="--",
    label="Average of Top 10 Years"
)
ax.tick_params(axis="x", rotation=45)
ax.legend()

plt.tight_layout()
plt.savefig("figures/top_release_years_by_global_sales.png", dpi=300, bbox_inches="tight")
plt.show()

# Plot 3: Genre Analysis

avg_global_sales_genre = genre_analysis["total_global_sales"].mean()

color_conditions = [
    genre_analysis["total_global_sales"] >= avg_global_sales_genre,
    genre_analysis["total_global_sales"] < avg_global_sales_genre
]

color_choices = ["green", "red"]

colors_bar3 = np.select(color_conditions, color_choices, default="red")

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    genre_analysis["Genre"],
    genre_analysis["total_global_sales"],
    color=colors_bar3
)

ax.set_xlabel("Genre")
ax.set_ylabel("Total Global Sales (millions)")
ax.set_title("Total Global Sales per Genre")
ax.axhline(
    y=avg_global_sales_genre,
    linestyle="--",
    label="Average Global Sales"
)
ax.tick_params(axis="x", rotation=45)
ax.legend()

plt.tight_layout()
plt.savefig("figures/global_sales_per_genre.png", dpi=300, bbox_inches="tight")
plt.show()

# Plot 4: NA vs EU sales by platform grouped bar chart

x = np.arange(len(platform_analysis["Platform"]))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(
    x - width / 2,
    platform_analysis["total_na_sales"],
    width,
    label="North America",
    color="#4C78A8"
)

ax.bar(
    x + width / 2,
    platform_analysis["total_eu_sales"],
    width,
    label="Europe",
    color="#F58518"
)

ax.set_xlabel("Platform")
ax.set_ylabel("Total Sales (millions)")
ax.set_title("Total NA vs EU Sales by Platform")
ax.set_xticks(x)
ax.set_xticklabels(platform_analysis["Platform"], rotation=45)
ax.legend()

plt.tight_layout()
plt.savefig("figures/platform_na_vs_eu_sales.png", dpi=300, bbox_inches="tight")
plt.show()

# In this dataset, North America generally contributes higher total sales than Europe across most major platforms.

# Plot 5: NA vs EU line chart by game release year

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(
    year_region_sales["Year"],
    year_region_sales["total_na_sales"],
    marker="o",
    label="North America",
    color="#4C78A8"
)

ax.plot(
    year_region_sales["Year"],
    year_region_sales["total_eu_sales"],
    marker="o",
    label="Europe",
    color="#F58518"
)

ax.set_xlabel("Game Release Year")
ax.set_ylabel("Total Sales (millions)")
ax.set_title("Total NA vs EU Sales by Game Release Year")
ax.legend()
ax.grid(True, axis="y")

plt.tight_layout()
plt.savefig("figures/year_na_vs_eu_sales.png", dpi=300, bbox_inches="tight")
plt.show()

# This line plot suggests that North America generally contributes higher total sales than Europe across most game release years.

#%% Important Conclusions

print("Important Conclusions:")
print()

print("1. Platform Performance")
print("In this dataset, PS2 games contributed the highest total global sales among all platforms.")
print("Other major platforms such as X360, PS3, Wii, and DS also had strong total sales.")
print()

print("2. Release-Year Insights")
print("The highest total global sales are concentrated around games released in the late 2000s, especially from 2007 to 2010.")
print("This does not mean those sales happened during those years; the Year column represents game release year. (limitation)")
print()

print("3. Regional Comparison")
print("North America generally contributes higher total sales than Europe across most major platforms and release years in this dataset.")
print()

print("4. Genre Performance")
print("Action contributed the highest total global sales among genres, followed by Sports, Shooter, and Role-Playing..")
print()

print("5. Publisher Performance")
print("Nintendo contributed the highest total global sales among publishers by a large margin, followed by Electronic Arts.")
print()

print("6. Dataset Interpretation")
print("The dataset is useful for comparing sales by platform, genre, publisher, region, and release year.")
print("However, it cannot explain why a game sold well because it does not include prices, reviews, player counts, marketing spend, or development costs. (Another limitation)")

#%% Limitations

print("Limitations:")
print("- The dataset is aggregated at the game level, not transaction level.")
print("- The Year column refers to game release year, not the year in which sales occurred.")
print("- Sales values are total regional/global sales in millions, not individual purchases.")
print("- The dataset does not include prices, reviews, ratings, player counts, development costs..")
print("- Because of these missing variables, the analysis can describe sales patterns but cannot fully explain the causes behind them.")
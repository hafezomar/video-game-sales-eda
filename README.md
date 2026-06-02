# Video Game Sales EDA

This is my first Exploratory Data Analysis project.
The goal of this project was to move beyond isolated Python exercises and start applying Pandas, NumPy, and Matplotlib on a real dataset.

I chose video game sales because gaming is something I am genuinely really interested in, and I wanted my first project to be based on a topic I actually care about, that way I will be more motivated to pursue it.

## Project Overview

In this project, I analyzed a video game sales dataset from Kaggle containing around 16,600 rows.
The dataset includes information about video games such as their platform, release year, genre, publisher, and sales across different regions.

The main goal was to clean and explore the dataset, then use Python to answer useful questions about video game sales patterns.

## Dataset Columns

The dataset includes the following columns:

* `Rank`
* `Name`
* `Platform`
* `Year`
* `Genre`
* `Publisher`
* `NA_Sales`
* `EU_Sales`
* `JP_Sales`
* `Other_Sales`
* `Global_Sales`

Sales values are measured in millions.

## Tools Used

* Python
* Pandas
* NumPy
* Matplotlib
* Spyder

## What I Did

First, I loaded and inspected the dataset using Pandas. I checked the shape of the data, column names, random samples, missing values, duplicated rows, infinite values, and basic descriptive statistics.

Then, I cleaned the dataset. The main missing values were in the `Year` and `Publisher` columns. I filled missing publishers with `"Unknown Publisher"`, but I did not fill missing years with an average year because that would create fake historical data. For year-based analysis, I only used rows where the release year was known.

After cleaning, I used groupby summaries, feature engineering, and visualizations to check sales patterns by platform, year, genre, publisher, and region.

## Questions Explored

Some of the main questions I explored were:

1. Which platforms generated the highest total global sales?
2. Which platforms had the highest average sales per game?
3. Which release years had the highest total global sales?
4. Which genres contributed the most global sales?
5. Which publishers contributed the most global sales?
6. How do North American and European sales compare across platforms?
7. How do North American and European sales compare across game release years?
8. How many games were above or below the average global sales value?

## Key Findings

* PS2 games contributed the highest total global sales among all platforms in this dataset.
* Other major platforms such as X360, PS3, Wii, and DS also showed strong total global sales.
* The highest total global sales were concentrated around games released in the late 2000s, especially from 2007 to 2010.
* Action was the genre with the highest total global sales, followed by Sports, Shooter, and Role-Playing.
* Nintendo was the publisher with the highest total global sales, followed by Electronic Arts.
* North America generally contributed higher total sales than Europe across most major platforms and release years in this dataset.

## Visualizations

The project includes several visualizations, including:

* Total global sales per platform
* Top release years by total global sales
* Total global sales per genre
* NA vs EU sales by platform
* NA vs EU sales by game release year

The plots were created using Matplotlib and saved inside the `figures/` folder.

## Important Notes

The `Year` column represents the game release year, not the year in which sales happened.
This means that year-based analysis shows the total sales of games released in each year, not actual sales transactions that occurred during that year.

## Limitations

This dataset is aggregated at the game level, not the transaction level. Each row represents a game, not an individual sale.

The dataset also does not include important variables such as:

* Game prices
* Reviews
* Ratings
* Player counts
* Development costs
* Marketing budgets
* Release dates beyond the year

Because of this, the analysis can describe sales patterns, but it cannot fully explain why certain games sold better than others.

## What I Learned

This project helped me understand the difference between doing exercises and doing actual data analysis. In exercises, the questions are usually already defined. In a project, I had to inspect the data, decide what mattered, choose the right summaries, create visualizations, and explain the results clearly.

It also helped me practice data storytelling, because the goal was not only to write code, but to make the results understandable to other people.

## Future Improvements

Possible improvements for this project include:

* Rebuilding it in a Jupyter Notebook format
* Adding Seaborn visualizations
* Comparing regional sales shares instead of only total sales
* Using a richer dataset that includes prices, ratings, reviews, and player counts
* Creating a cleaner dashboard-style version later

Thank you for checking it out :)

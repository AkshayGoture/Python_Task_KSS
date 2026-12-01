# ====================================================================================
# PROJECT NAME : HOUSE SALES - A Data Journey Across King County
# DATASET      : kc_house_data.csv  (id, price, bedrooms, bathrooms, sqft_living, ...)
# TOOLS USED   : Pandas (data), NumPy (maths), Matplotlib (graphs)
# STORY: King County's housing market spans modest starter homes to multi-million-
#        dollar estates. In this project we load the data, clean missing values,
#        group properties into price tiers, draw graphs, and finally answer three
#        questions:
#        "Which bedroom category has the most expensive houses? Which price category
#         is most common? What is the distribution pattern of house prices?"
#
#                 /\            /\/\
#            /\  /  \    /\    /    \  /\
#           /  \/    \  /  \  /      \/  \
#   ~~~~~~~/          \/    \/            \~~~~~~~
#
# HOW TO RUN : keep this main.py and the CSV file in the same folder, then
#              python main.py
# NOTE       : Graphs are saved in the current folder (and summary charts in
#              "graphs" if created below)
# ====================================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
df = pd.read_csv(r"C:\Python_Tasks\Analytics\Project4\kc_house_data.csv")
folder = Path(r"C:\Python_Tasks\Analytics\Project4")

# SCENARIO 1: DATA LOADING & BASIC CLEANING

print("========== SCENARIO 1 ==========")
print("\nFirst 5 Rows:")
print(df.head())
print("\nColumn Names:")
print(df.columns.tolist())
columns = ['bedrooms', 'bathrooms', 'sqft_living', 'price']
print("\nMissing Values:")
print(df[columns].isnull().sum())

# Convert columns into numeric
for col in columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Fill missing values
df['bedrooms'] = df['bedrooms'].fillna(df['bedrooms'].mode()[0])
df['bathrooms'] = df['bathrooms'].fillna(df['bathrooms'].mean())
df['sqft_living'] = df['sqft_living'].fillna(df['sqft_living'].mean())
df['price'] = df['price'].fillna(df['price'].mean())

print("\nCleaned Data:")
print(df[columns].head())

print("\nMissing Values After Cleaning:")
print(df[columns].isnull().sum())


# SCENARIO 2: LINE GRAPH + SAVE

print("\n========== SCENARIO 2 ==========")

house_data = df[['id', 'price']].head(10)

print("\nFirst 10 Houses:")
print(house_data)

prices = house_data['price'].to_numpy()

plt.figure(figsize=(8, 5))
plt.plot(range(10), prices, marker='o')

plt.title("House Prices - First 10 Houses")
plt.xlabel("Index")
plt.ylabel("Price")
plt.grid(True)

plt.tight_layout()
plt.savefig(folder / "house_prices_line.png")
plt.show()
plt.close()


# SCENARIO 3: FILTERING + BAR CHART + SAVE

print("\n========== SCENARIO 3 ==========")

expensive_houses = df[df['price'] > 1000000]

print("\nExpensive Houses:")
print(expensive_houses.head())

print("\nTotal Expensive Houses:", len(expensive_houses))

bedroom_counts = expensive_houses['bedrooms'].value_counts().head(10).sort_index()

bedrooms = bedroom_counts.index.to_numpy()
counts = bedroom_counts.values

print("\nBedroom Counts:")
print(bedroom_counts)

plt.figure(figsize=(9, 5))
plt.bar(bedrooms.astype(str), counts)

plt.title("Expensive Houses by Bedrooms")
plt.xlabel("Bedrooms")
plt.ylabel("Number of Houses")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig(folder / "expensive_houses_bar.png")
plt.show()
plt.close()


# SCENARIO 4: PIE CHART + SAVE

print("\n========== SCENARIO 4 ==========")

bedroom_distribution = df['bedrooms'].value_counts().head(5)

labels = bedroom_distribution.index.astype(str)
values = bedroom_distribution.values

print("\nTop 5 Bedroom Categories:")
print(bedroom_distribution)

plt.figure(figsize=(8, 6))
plt.pie(
    values,
    labels=labels,
    autopct='%1.1f%%',
    startangle=90
)

plt.title("Top 5 Bedroom Categories Distribution")

plt.tight_layout()
plt.savefig(folder / "bedroom_distribution.png")
plt.show()
plt.close()


# SCENARIO 5: ADVANCED ANALYSIS

print("\n========== SCENARIO 5 ==========")


# PART 1: FEATURE CREATION

conditions = [
    df['price'] >= 1000000,
    (df['price'] >= 500000) & (df['price'] < 1000000),
    df['price'] < 500000
]

categories = ['Luxury', 'Mid Range', 'Affordable']

df['Price Category'] = np.select(
    conditions,
    categories,
    default='Affordable'
)

print("\nPrice Categories:")
print(df[['price', 'Price Category']].head())


# PART 2: NUMPY USAGE

price_array = df['price'].to_numpy()

price_differences = np.diff(price_array)

print("\nPrice Array (First 10):")
print(price_array[:10])

print("\nPrice Differences (First 10):")
print(price_differences[:10])


# PART 3: LINE GRAPH

plt.figure(figsize=(10, 5))

plt.plot(price_array)

plt.title("Price Trend of All Houses")
plt.xlabel("House Index")
plt.ylabel("Price")
plt.grid(True)

plt.tight_layout()
plt.savefig(folder / "price_trend.png")
plt.show()
plt.close()


# PART 4: STACKED BAR CHART

stacked_data = pd.crosstab(
    df['bedrooms'],
    df['Price Category']
)

stacked_data.plot(
    kind='bar',
    stacked=True,
    figsize=(10, 6)
)

plt.title("Price Category per Bedroom")
plt.xlabel("Bedrooms")
plt.ylabel("Number of Houses")
plt.xticks(rotation=45)
plt.legend(title="Price Category")

plt.tight_layout()
plt.savefig(folder / "price_category_stacked.png")
plt.show()
plt.close()


# PART 5: HISTOGRAM

plt.figure(figsize=(9, 5))

plt.hist(
    df['price'],
    bins=30,
    edgecolor='black'
)

plt.title("Distribution of House Prices")
plt.xlabel("House Price")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig(folder / "price_histogram.png")
plt.show()
plt.close()


# PART 6: FINAL INSIGHTS

print("\n========== FINAL DATA ANALYSIS ==========")


# 1. Bedroom category with most expensive houses

print("\n1. Bedroom Category with Highest Average Price:")

expensive_analysis = (
    expensive_houses.groupby('bedrooms')['price']
    .agg(['count', 'mean', 'max'])
    .sort_values('mean', ascending=False)
)

print(expensive_analysis.head(10))


# 2. Most common price category

print("\n2. Most Common Price Category:")

category_counts = df['Price Category'].value_counts()

print(category_counts)

print("\nMost Common Category:")
print(category_counts.idxmax())


# 3. House price distribution

print("\n3. House Price Distribution:")

print("Mean Price:", df['price'].mean())
print("Median Price:", df['price'].median())
print("Skewness:", df['price'].skew())

if df['price'].skew() > 0:
    print("House prices are Right-Skewed.")

elif df['price'].skew() < 0:
    print("House prices are Left-Skewed.")

else:
    print("House prices are Normally Distributed.")


print("\n========== ANALYSIS COMPLETED SUCCESSFULLY ==========")
print("\nAll 6 graphs have been saved in the Project4 folder.")

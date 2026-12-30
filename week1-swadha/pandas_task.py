
import pandas as pd
import os

# 1. Load real Indian state-wise population dataset
url = "https://gist.githubusercontent.com/HarryStevens/9d052eec2ab33d0a84a4475030ede896/raw/india_state_population.csv"

df = pd.read_csv(url)

# Print basic information
print("Shape:", df.shape)
print("\nData Types:")
print(df.dtypes)
print("\nFirst 10 Rows:")
print(df.head(10))


# 2. Filter: Select states with population above 1 crore
filtered = df[df["population"] > 10000000]
print("\nFiltered Data:")
print(filtered)


# 3. GroupBy: Find total population by region
# Add a region column for grouping
regions = {
    "Karnataka": "South",
    "Kerala": "South",
    "Tamil Nadu": "South",
    "Andhra Pradesh": "South",
    "Telangana": "South",
    "Maharashtra": "West",
    "Gujarat": "West",
    "Rajasthan": "North",
    "Punjab": "North",
    "Haryana": "North",
    "Bihar": "East",
    "West Bengal": "East",
    "Odisha": "East"
}

df["region"] = df["state"].map(regions).fillna("Other")

grouped = df.groupby("region")["population"].sum()
print("\nPopulation by Region:")
print(grouped)


# 4. Merge: Combine population and area data
area_data = df[["state", "area"]]

# 4. Merge: Combine population and area data
population_data = df[["state", "population"]]
area_data = df[["state", "area"]]

merged = pd.merge(population_data, area_data, on="state")

print("\nMerged Data:")
print(merged.head())


# 5. Pivot Table: Compare rural and urban population
pivot = df.pivot_table(
    index="region",
    values=["population_rural", "population_urban"],
    aggfunc="sum"
)
print("\nPivot Table:")
print(pivot)


# 6. Export cleaned data to CSV
df.to_csv("cleaned_india.csv", index=False)

# 7. Export cleaned data to Parquet
df.to_parquet("cleaned_india.parquet", index=False)


# 8. Compare file sizes
csv_size = os.path.getsize("cleaned_india.csv")
parquet_size = os.path.getsize("cleaned_india.parquet")

print("\nFile Size Comparison:")
print("CSV Size:", csv_size, "bytes")
print("Parquet Size:", parquet_size, "bytes")



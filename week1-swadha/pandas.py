
import pandas as pd
import os

# Load dataset
df = pd.read_csv("data.csv")

# Display details
print("Shape:", df.shape)
print("Data Types:\n", df.dtypes)
print("First 10 Rows:\n", df.head(10))

# Filter
print("\nFilter:")
print(df[df["Math"] > 50])

# GroupBy
df["Result"] = df["Math"].apply(lambda x: "Pass" if x >= 35 else "Fail")
print("\nGroupBy:")
print(df.groupby("Result")[["Math", "Science"]].mean())

# Merge
a = df[["Math"]]
b = df[["Science"]]
merged = pd.concat([a, b], axis=1)
print("\nMerge:")
print(merged.head())

# Pivot Table
print("\nPivot Table:")
print(df.pivot_table(index="Result", values=["Math", "Science"], aggfunc="mean"))

# Export files
df.to_csv("cleaned.csv", index=False)
df.to_parquet("cleaned.parquet", index=False)

# Compare file sizes
print("\nCSV Size:", os.path.getsize("cleaned.csv"), "bytes")
print("Parquet Size:", os.path.getsize("cleaned.parquet"), "bytes")

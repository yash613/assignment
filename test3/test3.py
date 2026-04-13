import pandas as pd

# read input CSV
df = pd.read_csv("sales-data.csv")

# remove rows where sqft is 0 or null
df = df[df["sq__ft"] > 0]


df["price_per_sqft"] = df["price"] / df["sq__ft"]

# calculate average price per sqft
avg_price_per_sqft = df["price_per_sqft"].mean()

# filter properties below average
filtered_df = df[df["price_per_sqft"] < avg_price_per_sqft]

# write to new CSV
filtered_df.to_csv("output.csv", index=False)

print("Filtered file created: output.csv")
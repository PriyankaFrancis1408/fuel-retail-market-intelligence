import pandas as pd

# Load the three processed datasets
stations = pd.read_csv("data/processed/stations.csv")
prices = pd.read_csv("data/processed/prices.csv")
shortages = pd.read_csv("data/processed/shortages.csv")

# 1. Check row counts
print("--- ROW COUNTS ---")
print("Stations:", len(stations))
print("Prices:", len(prices))
print("Shortages:", len(shortages))

# 2. Check for duplicate records
print("\n--- DUPLICATE CHECK ---")
print("Duplicate station IDs:", stations["id"].duplicated().sum())
print("Duplicate price rows:", prices.duplicated().sum())
print("Duplicate shortage rows:", shortages.duplicated().sum())

# 3. Check missing values
print("\n--- MISSING VALUES ---")
print("\nStations:")
print(stations.isnull().sum())

print("\nPrices:")
print(prices.isnull().sum())

print("\nShortages:")
print(shortages.isnull().sum())

# 4. Check whether every price and shortage record
# has a matching station ID
station_ids = set(stations["id"])

price_orphans = (~prices["id"].isin(station_ids)).sum()
shortage_orphans = (~shortages["id"].isin(station_ids)).sum()

print("\n--- STATION ID CHECK ---")
print("Price records without a matching station:", price_orphans)
print("Shortage records without a matching station:", shortage_orphans)

print("\nValidation completed.")

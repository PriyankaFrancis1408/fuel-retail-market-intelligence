import os
import sqlite3

import pandas as pd


# Load the processed CSV files.
stations = pd.read_csv("data/processed/stations.csv")
prices = pd.read_csv("data/processed/prices.csv")
shortages = pd.read_csv("data/processed/shortages.csv")

# Create the database folder if needed.
os.makedirs("data/database", exist_ok=True)

# Load each dataset into a SQL table.
with sqlite3.connect("data/database/fuel_market.db") as connection:
	stations.to_sql("stations", connection, if_exists="replace", index=False)
	prices.to_sql("prices", connection, if_exists="replace", index=False)
	shortages.to_sql("shortages", connection, if_exists="replace", index=False)

	print("--- SQL DATABASE SUMMARY ---")
	cursor = connection.cursor()
	for table in ("stations", "prices", "shortages"):
		cursor.execute(f"SELECT COUNT(*) FROM {table}")
		count = cursor.fetchone()[0]
		print(f"{table}: {count:,} rows")

print("\nSQLite database created successfully.")

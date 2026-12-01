import pandas as pd

# 1. Load the processed datasets
prices = pd.read_csv("data/processed/prices.csv")

# 2. Convert price values into numeric format
prices["Prix"] = pd.to_numeric(prices["Prix"], errors="coerce")

# 3. Analyse prices by fuel type
fuel_summary = (
	prices.groupby("Carburant")["Prix"]
	.agg(
		Record_Count="count",
		Average_Price="mean",
		Minimum_Price="min",
		Maximum_Price="max"
	)
	.round(3)
	.reset_index()
)

# 4. Display the results
print("--- FUEL PRICE SUMMARY ---")
print(fuel_summary.to_string(index=False))

print("\nPrice analysis completed.")

# 5. Identify unusual prices using the IQR method

print("\n--- PRICE OUTLIER ANALYSIS ---")

for fuel in prices["Carburant"].dropna().unique():

    fuel_prices = prices.loc[
        prices["Carburant"] == fuel, "Prix"
    ].dropna()

    Q1 = fuel_prices.quantile(0.25)
    Q3 = fuel_prices.quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = fuel_prices[
        (fuel_prices < lower_limit) |
        (fuel_prices > upper_limit)
    ]

    print(f"\nFuel: {fuel}")
    print("Lower limit:", round(lower_limit, 3))
    print("Upper limit:", round(upper_limit, 3))
    print("Potential outliers:", len(outliers))

# 6. Inspect potential outlier records

stations = pd.read_csv("data/processed/stations.csv")

# Connect price records with station information
price_details = prices.merge(
    stations[["id", "ville", "Région", "Code postal"]],
    on="id",
    how="left"
)

print("\n--- HIGHEST PRICE RECORDS ---")

for fuel in ["Gazole", "SP95", "E85", "GPLc", "E10", "SP98"]:

    fuel_data = price_details[
        price_details["Carburant"] == fuel
    ]

    print(f"\nFuel: {fuel}")

    print(
        fuel_data.nlargest(5, "Prix")[
            ["ville", "Région", "Prix", "Mise à jour des prix"]
        ].to_string(index=False)
    )


# 7. Check price update freshness

print("\n--- PRICE DATA FRESHNESS ---")

# Convert update dates into datetime format
price_details["update_date"] = pd.to_datetime(
    price_details["Mise à jour des prix"],
    errors="coerce",
    utc=True
)

# Use 30 November 2026 as the analysis reference date
reference_date = pd.Timestamp("2026-11-30", tz="UTC")

# Calculate how many days old each price record is
price_details["days_since_update"] = (
    reference_date - price_details["update_date"]
).dt.days

# Summarise freshness by fuel type
freshness_summary = (
    price_details.groupby("Carburant")
    .agg(
        Total_Records=("id", "count"),
        Median_Age_Days=("days_since_update", "median"),
        Older_Than_7_Days=(
            "days_since_update",
            lambda x: (x > 7).sum()
        ),
        Older_Than_30_Days=(
            "days_since_update",
            lambda x: (x > 30).sum()
        ),
        Older_Than_60_Days=(
            "days_since_update",
            lambda x: (x > 60).sum()
        )
    )
    .round(1)
    .reset_index()
)

print(freshness_summary.to_string(index=False))

# Check invalid or future update dates
print("\nRecords with missing update dates:",
      price_details["update_date"].isna().sum())

print("Records with future update dates:",
      (price_details["days_since_update"] < 0).sum())

# 8. Regional fuel price benchmarking
# Use only records updated within the last 7 days

recent_prices = price_details[
    (price_details["days_since_update"] >= 0) &
    (price_details["days_since_update"] <= 7) &
    (price_details["Région"].notna())
].copy()


regional_summary = (
    recent_prices.groupby(["Région", "Carburant"])
    .agg(
        Record_Count=("Prix", "count"),
        Station_Count=("id", "nunique"),
        Average_Price=("Prix", "mean"),
        Median_Price=("Prix", "median")
    )
    .round(3)
    .reset_index()
)


print("\n--- REGIONAL FUEL PRICE BENCHMARKING ---")

print(
    regional_summary.sort_values(
        ["Carburant", "Average_Price"],
        ascending=[True, False]
    ).to_string(index=False)
)

print("\nRecent price records:", len(recent_prices))
print("Regional price groups:", len(regional_summary))

# Export the regional analysis
regional_summary.to_csv(
    "data/processed/regional_price_summary.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nRegional analysis saved successfully.")

# 9. Compare regional prices with national averages

national_summary = (
    recent_prices.groupby("Carburant")["Prix"]
    .mean()
    .reset_index(name="National_Average")
)

regional_comparison = regional_summary.merge(
    national_summary,
    on="Carburant",
    how="left"
)

# Calculate differences using unrounded values
regional_comparison["Difference_EUR"] = (
    regional_comparison["Average_Price"]
    - regional_comparison["National_Average"]
)

regional_comparison["Difference_Percent"] = (
    regional_comparison["Difference_EUR"]
    / regional_comparison["National_Average"] * 100
)

# Round only after calculations are complete
regional_comparison["Difference_EUR"] = (
    regional_comparison["Difference_EUR"].round(3)
)

regional_comparison["Difference_Percent"] = (
    regional_comparison["Difference_Percent"].round(2)
)
# Save the enriched comparison
regional_comparison.to_csv(
    "data/processed/regional_price_comparison.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nNational benchmark comparison saved successfully.")

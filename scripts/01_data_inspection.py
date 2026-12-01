import pandas as pd
from pathlib import Path

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate the dataset
file_path = PROJECT_DIR / "data" / "prix-carburants-quotidien.csv"

# Check whether the file exists
if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found: {file_path}")

print("Loading dataset...")

# Read the CSV
df = pd.read_csv(
    file_path,
    sep=None,
    engine="python",
    encoding="utf-8-sig"
)

print("\n--- DATASET DIMENSIONS ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- FIRST FIVE RECORDS ---")
print(df.head().to_string())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum().sort_values(ascending=False))


print("\n--- ROW STRUCTURE ---")

print("Total rows:", len(df))
print("Unique stations:", df["id"].nunique())
print("Unique fuel types:", df["Carburant"].nunique())

print("\nFuel types:")
print(df["Carburant"].value_counts(dropna=False))

print("\n--- REPEATED STATION-FUEL COMBINATIONS ---")

station_fuel_counts = (
    df.groupby(["id", "Carburant"], dropna=False)
      .size()
      .reset_index(name="row_count")
      .sort_values("row_count", ascending=False)
)

print("Number of station-fuel combinations:", len(station_fuel_counts))
print("\nMost repeated combinations:")
print(station_fuel_counts.head(15).to_string(index=False))

print("\n--- ROWS WITHOUT PRICES ---")

missing_price = df[df["Prix"].isna()]

print("Rows without prices:", len(missing_price))
print(
    missing_price[
        ["id", "ville", "Carburant", "Prix",
         "Mise à jour des prix", "Carburant en rupture", "rupture"]
    ].head(10).to_string(index=False)
)

print("\n--- RUPTURE FIELD VALUES ---")

for column in ["Carburant en rupture", "rupture"]:
    print(f"\n{column}:")
    print(df[column].value_counts(dropna=False).head(15))

print("\n--- EXACT DUPLICATE ROWS ---")
print("Exact duplicates:", df.duplicated().sum())

print("\n--- DETAILED REPEATED RECORDS ---")

repeated = station_fuel_counts[
    (station_fuel_counts["row_count"] > 1) &
    (station_fuel_counts["Carburant"].notna())
]

if not repeated.empty:
    example = repeated.iloc[0]

    station_id = example["id"]
    fuel_type = example["Carburant"]

    print(f"\nExample station: {station_id}")
    print(f"Fuel type: {fuel_type}")
    print(f"Number of records: {example['row_count']}")

    details = df[
        (df["id"] == station_id) &
        (df["Carburant"] == fuel_type)
    ]

    columns_to_show = [
        "id", "ville", "Carburant", "Prix",
        "Mise à jour des prix", "prix_id",
        "Carburant en rupture", "Début rupture",
        "Fin rupture", "rupture"
    ]

    print(details[columns_to_show].to_string(index=False))

print("\n--- STATION RECORDS WITHOUT A FUEL PRICE ---")

no_price_by_station = (
    df[df["Prix"].isna()]
    .groupby("id")
    .size()
    .sort_values(ascending=False)
)

print("Stations with at least one row without a price:",
      no_price_by_station.size)

print("\nStations with the most rows without prices:")
print(no_price_by_station.head(10))

print("\n--- PRICE DATA ANALYSIS ---")

price_records = df[
    df["Prix"].notna() &
    df["Carburant"].notna()
].copy()

price_key = [
    "id", "Carburant", "Prix",
    "Mise à jour des prix", "prix_id"
]

print("Rows containing price information:", len(price_records))
print("Unique price records:", len(price_records.drop_duplicates(subset=price_key)))
print("Repeated price records:",
      price_records.duplicated(subset=price_key).sum())

print("\n--- SHORTAGE EVENT ANALYSIS ---")

shortage_records = df[
    df["Carburant en rupture"].notna()
].copy()

shortage_key = [
    "id", "Carburant en rupture",
    "Début rupture", "Fin rupture", "rupture"
]

print("Rows containing shortage information:", len(shortage_records))
print("Unique shortage events:",
      len(shortage_records.drop_duplicates(subset=shortage_key)))
print("Repeated shortage event records:",
      shortage_records.duplicated(subset=shortage_key).sum())

print("\nMost common shortage fuels:")
print(shortage_records["Carburant en rupture"].value_counts())

print("\n--- STATION-ONLY RECORDS ---")

station_only = df[
    df["Prix"].isna() &
    df["Carburant en rupture"].isna()
]

print("Rows without price or shortage information:", len(station_only))
print("Unique stations in these rows:", station_only["id"].nunique())

print("\n--- PRICE RECORDS BY FUEL ---")
print(price_records["Carburant"].value_counts())
print("\n--- STATION INFORMATION CONSISTENCY ---")

station_columns = [
    "Code postal",
    "pop",
    "adresse",
    "ville",
    "geom",
    "com_arm_code",
    "Code Officiel Région",
    "Région",
    "Numéro Département",
    "Département",
    "Commune / Arrondissement Municipal",
    "Services proposés",
    "Automate 24-24 (oui/non)",
    "horaires",
    "fermeture",
    "Code Officiel EPCI",
    "Nom Officiel EPCI"
]

for column in station_columns:

    variations = df.groupby("id")[column].nunique()

    inconsistent = variations[variations > 1]

    print(f"\n{column}")
    print("Stations with conflicting values:", len(inconsistent))

    if len(inconsistent) > 0:
        print(inconsistent.head(5))


print("\nInspection completed.")
print("\nInspection completed.")
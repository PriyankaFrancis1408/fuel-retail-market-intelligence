import os

import pandas as pd


# 1. Load the original dataset
file_path = "Data/prix-carburants-quotidien.csv"
df = pd.read_csv(
	file_path,
	sep=None,
	engine="python",
	encoding="utf-8-sig",
)

print("Original rows:", len(df))


# 2. Create the output folder
output_folder = "data/processed"
os.makedirs(output_folder, exist_ok=True)


# 3. Create the stations table
station_columns = [
	"id",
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
	"Nom Officiel EPCI",
]

stations = df[station_columns].drop_duplicates(subset=["id"]).copy()


# 4. Create the prices table
price_columns = [
	"id",
	"prix_id",
	"Carburant",
	"Prix",
	"Mise à jour des prix",
]

prices = (
	df.loc[df["Prix"].notna() & df["Carburant"].notna(), price_columns]
	.drop_duplicates()
	.copy()
)


# 5. Create the shortages table
shortage_columns = [
	"id",
	"Carburant en rupture",
	"Début rupture",
	"Fin rupture",
	"rupture",
]

shortages = (
	df.loc[df["Carburant en rupture"].notna(), shortage_columns]
	.drop_duplicates()
	.copy()
)


# 6. Export the three datasets
stations.to_csv(
	f"{output_folder}/stations.csv",
	index=False,
	encoding="utf-8-sig",
)

prices.to_csv(
	f"{output_folder}/prices.csv",
	index=False,
	encoding="utf-8-sig",
)

shortages.to_csv(
	f"{output_folder}/shortages.csv",
	index=False,
	encoding="utf-8-sig",
)


# 7. Display the results
print("\n--- PROCESSED DATA SUMMARY ---")
print("Stations:", len(stations))
print("Prices:", len(prices))
print("Shortages:", len(shortages))
print("\nFiles saved successfully in:", output_folder)

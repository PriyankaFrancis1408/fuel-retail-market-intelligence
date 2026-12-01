import sqlite3
import pandas as pd

# Connect to the SQLite database
connection = sqlite3.connect("data/database/fuel_market.db")

# SQL query: analyse prices by fuel type
query = """
SELECT
	Carburant AS Fuel_Type,
	COUNT(*) AS Price_Records,
	ROUND(AVG(CAST(Prix AS REAL)), 3) AS Average_Price,
	ROUND(MIN(CAST(Prix AS REAL)), 3) AS Minimum_Price,
	ROUND(MAX(CAST(Prix AS REAL)), 3) AS Maximum_Price
FROM prices
GROUP BY Carburant
ORDER BY Average_Price DESC;
"""

# Execute query and display results
fuel_analysis = pd.read_sql_query(query, connection)

print("--- FUEL PRICE ANALYSIS ---")
print(fuel_analysis.to_string(index=False))

connection.close()

import sqlite3
import pandas as pd

connection = sqlite3.connect("data/database/fuel_market.db")

query = """
SELECT 'stations' AS Table_Name, COUNT(*) AS Total_Records
FROM stations

UNION ALL

SELECT 'prices', COUNT(*)
FROM prices

UNION ALL

SELECT 'shortages', COUNT(*)
FROM shortages;
"""

database_check = pd.read_sql_query(query, connection)

print("\n--- DATABASE TABLE VALIDATION ---")
print(database_check.to_string(index=False))

connection.close()

import sqlite3
import pandas as pd

connection = sqlite3.connect("data/database/fuel_market.db")



# Regional price benchmarking using recent records

connection = sqlite3.connect("data/database/fuel_market.db")

query = """
SELECT
    s."Région" AS Region,
    p.Carburant AS Fuel_Type,
    COUNT(*) AS Price_Records,
    COUNT(DISTINCT p.id) AS Station_Count,
    ROUND(AVG(CAST(p.Prix AS REAL)), 3) AS Average_Price
FROM prices p
JOIN stations s
    ON p.id = s.id
WHERE
    s."Région" IS NOT NULL
    AND julianday('2026-11-30')
        - julianday(substr(p."Mise à jour des prix", 1, 10))
        BETWEEN 0 AND 7
GROUP BY
    s."Région",
    p.Carburant
ORDER BY
    p.Carburant,
    Average_Price DESC;
"""

regional_analysis = pd.read_sql_query(query, connection)

print("\n--- REGIONAL FUEL PRICE BENCHMARKING (LAST 7 DAYS) ---")
print(regional_analysis.to_string(index=False))

regional_analysis.to_csv(
    "data/processed/sql_regional_benchmark.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nRegional SQL analysis saved successfully.")



# Compare regional prices with national averages

comparison_query = """
WITH regional AS (
    SELECT
        s."Région" AS Region,
        p.Carburant AS Fuel_Type,
        COUNT(*) AS Price_Records,
        ROUND(AVG(CAST(p.Prix AS REAL)), 4) AS Regional_Average
    FROM prices p
    JOIN stations s ON p.id = s.id
    WHERE
        s."Région" IS NOT NULL
        AND julianday('2026-11-30')
            - julianday(substr(p."Mise à jour des prix", 1, 10))
            BETWEEN 0 AND 7
    GROUP BY s."Région", p.Carburant
),
national AS (
    SELECT
        Carburant AS Fuel_Type,
        AVG(CAST(Prix AS REAL)) AS National_Average
    FROM prices
    WHERE
        julianday('2026-11-30')
            - julianday(substr("Mise à jour des prix", 1, 10))
            BETWEEN 0 AND 7
    GROUP BY Carburant
)
SELECT
    r.Region,
    r.Fuel_Type,
    r.Price_Records,
    r.Regional_Average,
    ROUND(n.National_Average, 4) AS National_Average,
    ROUND(r.Regional_Average - n.National_Average, 4)
        AS Difference_EUR,
    ROUND(
        (r.Regional_Average - n.National_Average)
        / n.National_Average * 100, 2
    ) AS Difference_Percent
FROM regional r
JOIN national n ON r.Fuel_Type = n.Fuel_Type
ORDER BY r.Fuel_Type, Difference_Percent DESC;
"""

comparison = pd.read_sql_query(comparison_query, connection)

comparison.to_csv(
    "data/processed/sql_regional_comparison.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nNational comparison export completed.")
print(comparison.head(10).to_string(index=False))

connection.close()
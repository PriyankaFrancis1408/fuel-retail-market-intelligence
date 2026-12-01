# Fuel Retail Market Intelligence & Performance Reporting

## Project Overview

This project analyses publicly available French fuel-price data to understand fuel-price variation across regions, compare regional prices with national averages, and examine the freshness of published price information.

The project combines Python, SQL, SQLite and Power BI to build a data-processing and reporting workflow.

**Analysis reference date:** 30 November 2026  
**Data source:** French Government – data.gouv.fr  
**Dataset:** [Prix des carburants en France – flux quotidien](https://www.data.gouv.fr/datasets/prix-des-carburants-en-france-flux-quotidien-1)

## Business Objectives

- Compare average prices across six fuel types.
- Identify regional differences in fuel prices.
- Benchmark regional averages against national averages.
- Examine how recently fuel prices were updated.
- Analyse recorded fuel-shortage entries.
- Present key findings through interactive Power BI dashboards.

## Tools and Technologies

- **Python:** Pandas, NumPy
- **SQL:** SQLite
- **Data visualisation:** Power BI
- **Data preparation:** Power Query
- **Reporting:** DAX, Excel and Power BI

## Data Processing

The original dataset contained 74,177 rows and 26 columns.

Python was used to inspect, clean, validate and prepare the data into three separate datasets:

| Processed dataset | Records |
|---|---:|
| Stations | 9,952 |
| Prices | 32,768 |
| Shortages | 24,283 |

The processed datasets were checked for duplicate records, missing values and unmatched station references before being loaded into SQLite and Power BI.

## Analysis Performed

### 1. Fuel Price Analysis
Calculated average, minimum and maximum prices for Gazole, SP98, SP95, E10, GPLc and E85. Used the interquartile range (IQR) method to flag potential price outliers for further review.

### 2. Regional Price Benchmarking
Compared regional average prices using records updated within the seven days before the analysis reference date. Calculated each region's difference from the national average in euros and percentage terms.

### 3. Price Data Freshness
Measured the age of published price records and identified prices older than seven days. This helps highlight where price information may require additional attention.

### 4. Fuel Shortage Analysis
Examined recorded shortage entries by fuel type and region. Shortage entries are treated as records, not as confirmed counts of unique stations affected.

## Key Findings

Based on the analysed snapshot:

- Bretagne recorded the lowest average price for all six fuel types among the regional groups analysed.
- Regional price differences varied by fuel type, with the largest observed spread in Gazole prices.
- Corse recorded the highest regional average for Gazole, although its sample contained fewer stations than many other regions.
- GPLc had the highest share of price records older than seven days in the Power BI analysis, at approximately 41%, followed by E85 at approximately 37%.
- Overall, approximately 19% of price records were older than seven days.

## Power BI Dashboard

The Power BI report contains two pages:

**Page 1 – Fuel Market Overview**
- Key performance indicators for stations, price records and shortage records.
- Average price by fuel type and region.
- Recorded shortage entries by fuel type and region.
- Price freshness indicators.
- Interactive fuel-type and region filters.

**Page 2 – Regional Price Benchmarking**
- Regional versus national average fuel-price comparison.
- Regional price difference in percentage terms.
- Detailed regional benchmarking table.
- Interactive fuel-type filter.

## Important Data Limitations

- The source is a daily-feed dataset and represents a snapshot of published information; it is not a complete historical daily price series.
- Price-update dates vary between records.
- The dataset does not provide actual station sales volumes, revenue, profit margins or transaction data.
- Recorded shortage entries do not necessarily represent unique stations or currently active shortages.
- Statistical price outliers require investigation and are not automatically treated as errors.

The analysis uses public French government data and does not represent internal company or commercial data.

## Project Structure

- `Data/` – Original source dataset
- `scripts/` – Python scripts for inspection, processing, validation, price analysis and SQL analysis
- `data/processed/` – Cleaned datasets and analytical exports
- `data/database/` – SQLite database
- `Fuel_Retail_Market_Intelligence.pbix` – Power BI dashboard

## Project Outcome

The project demonstrates an end-to-end analytical workflow covering data inspection, data preparation, validation, SQL querying, regional benchmarking, data-quality analysis and interactive business reporting.
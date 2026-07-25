# Ocean Acidification & Coral Reef Monitoring — Dashboard & Database

## Dashboard Preview

![GBR Ocean Acidification Dashboard](<img width="1003" height="804" alt="Screenshot 2026-07-24 at 10 42 08 AM" src="https://github.com/user-attachments/assets/f9833f4e-f8ad-46dc-8c43-78df583c9438" />
)

## Overview

This project extends the original ML pipeline by adding a **MySQL relational database** and an **interactive Tableau dashboard** to visualize ocean acidification trends across the Great Barrier Reef (GBR) from 2014 to 2034.

The dashboard shows three key environmental indicators:
- **pH Decline** — Ocean surface pH dropping from 8.09 to below 8.00, indicating increasing acidification
- **SST Anomaly Rise** — Sea surface temperature anomalies trending upward from -0.5°C to over 1.0°C, confirming ocean warming
- **Chlorophyll Anomaly Shift** — Chlorophyll-a concentration changes reflecting ecosystem stress

Each chart separates **Historical (2014–2024)** data from **Projected (2025–2034)** data using color coding.

## Database Schema

Designed and built a MySQL database (`coral_reef_db`) with 6 tables and 631 total rows of real oceanographic data:

| Table | Description | Rows |
|-------|-------------|------|
| `gbr_monthly` | Merged monthly pH, SST anomaly, CHL anomaly (2014–2024) | 121 |
| `gbr_projections` | Ridge Regression projected values (2025–2034) | 120 |
| `sst_anomaly` | SST anomaly time series with source file tracking | 121 |
| `chl_anomaly` | Chlorophyll anomaly time series with source file tracking | 121 |
| `gbr_ph_raw` | Raw pH data with lat/lon coordinates (2013–2024) | 144 |
| `model_results` | ML model performance metrics (R², RMSE, MAE) | 4 |

## Model Performance

| Model | Target | R² | RMSE | MAE |
|-------|--------|-----|------|-----|
| Linear Regression | pH | -1.434 | 0.0448 | 0.0346 |
| Random Forest (Tuned) | pH | -0.853 | 0.0391 | 0.0274 |
| XGBoost | pH | -0.849 | 0.0391 | 0.0280 |
| Ridge Regression | SST Anomaly | 0.255 | 0.1734 | 0.1520 |

## Data Sources

- **NASA MODIS-Aqua** — Monthly SST and Chlorophyll-a satellite data (NetCDF, 4km resolution)
- **NOAA** — Global surface pH data (1770–2100, historical + RCP scenarios)

## Tech Stack

- **Python** — Pandas, NumPy, xarray, Scikit-learn, XGBoost, SciPy, Matplotlib
- **MySQL** — Relational database design, schema creation, data loading
- **Tableau** — Interactive dashboard with drill-down visualizations
- **Google Colab** — Model training and data processing

## How to Run

### 1. Set up MySQL Database

```bash
mysql -u root -p -e "CREATE DATABASE coral_reef_db;"
```

Then create tables:

```bash
mysql -u root -p coral_reef_db < coral_reef_schema.sql
```

### 2. Install Python Dependencies

```bash
python3 -m venv myenv
source myenv/bin/activate
pip install pandas mysql-connector-python
```

### 3. Load Data

Update your MySQL password in `load_data.py`, then:

```bash
python3 load_data.py
```

Expected output:

```
Connected!
gbr_monthly: 121 rows loaded
gbr_projections: 120 rows loaded
sst_anomaly: 121 rows loaded
chl_anomaly: 121 rows loaded
gbr_ph_raw: 144 rows loaded
```

### 4. Verify

```bash
mysql -u root -p -e "USE coral_reef_db; SELECT date, ph, sst_anom_c FROM gbr_monthly LIMIT 5;"
```

### 5. Dashboard

Open `GBR_Ocean_Dashboard.twbx` in Tableau, or load the CSV files from the `data/` folder into Tableau Public.

## Sample SQL Queries

**Average pH by year:**
```sql
SELECT YEAR(date) AS year, ROUND(AVG(ph), 4) AS avg_ph
FROM gbr_monthly
GROUP BY YEAR(date)
ORDER BY year;
```

**Months with extreme SST anomaly:**
```sql
SELECT date, sst_anom_c
FROM gbr_monthly
WHERE ABS(sst_anom_c) > 0.5
ORDER BY ABS(sst_anom_c) DESC;
```

**Historical vs Projected pH comparison:**
```sql
SELECT 'Historical' AS period, ROUND(AVG(ph), 4) AS avg_ph FROM gbr_monthly
UNION ALL
SELECT 'Projected', ROUND(AVG(ph_projected), 4) FROM gbr_projections;
```

## Project Structure

```
corals/
├── DSC_550_Masters.ipynb          # Original ML pipeline notebook
├── coral_reef_schema.sql          # MySQL schema (6 tables)
├── load_data.py                   # Python CSV → MySQL loader
├── data/
│   ├── GBR_merged_monthly_2014_2024.csv
│   ├── GBR_future_projection_2025_2034.csv
│   ├── GBR_SST_Anomaly_timeseries.csv
│   ├── GBR_CHL_Anomaly_timeseries.csv
│   └── GBR_pH_2013_2024.csv
├── dashboard/
│   ├── GBR_Ocean_Dashboard.twbx
│   └── GBR_Dashboard_Screenshot.png
└── README.md
```

## Author

**Vinayak Sonter**
MS in Data Science — University of Massachusetts Dartmouth

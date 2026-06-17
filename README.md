#  Ocean Acidification and Coral Reef Monitoring Using Machine Learning

**University of Massachusetts Dartmouth — DSC 550 Master's Project**  
**Authors:** Vinayak Sonter  
**Advisor:** Dr. Steven Lohrenz  
**Date:** August 2025

---

##  Project Overview

This project builds a satellite-driven machine learning pipeline to assess near-term ocean acidification risk for the **Great Barrier Reef (GBR)**. It integrates NASA satellite data (SST and Chlorophyll-a) with NOAA pH records to monitor and project coral reef stress from 2014 through 2034.

**Key findings:**
- GBR Sea Surface Temperature is rising at ~+0.49 °C/decade (2014–2024)
- GBR surface ocean pH is declining at ~–0.047/decade
- Ridge Regression was the most stable and interpretable model for this dataset
- SST anomaly is the strongest driver of pH change compared to Chlorophyll

---

##  Repository Structure

```
├── DSC_550_Masters_Project.ipynb   # Main analysis notebook
├── requirements.txt                # Python dependencies
├── .gitignore                      # Files excluded from version control
└── README.md                       # This file
```

>  **Note:** Raw NetCDF satellite data files are NOT included due to file size. See the Data section below for download instructions.

---

## ️ Data Sources

Download separately and place in Google Drive at `/content/drive/MyDrive/Datasets/`

| Dataset | Source | Coverage |
|---|---|---|
| Sea Surface Temperature (SST) | NASA Ocean Color — MODIS-Aqua L3 | Feb 2014 – Feb 2024 |
| Chlorophyll-a | NASA Ocean Color — MODIS-Aqua L3 | Feb 2014 – Feb 2024 |
| SST Climatology | NASA Ocean Color | Monthly climatology |
| Chlorophyll Climatology | NASA Ocean Color | Monthly climatology |
| Global Surface Ocean pH | NOAA PMEL | 1770–2100 (RCP scenarios) |
| GBR Monthly pH | Curated GBR dataset | 2013–2024 |

### Expected folder structure in Google Drive:
```
Datasets/
├── SST/
├── Chlorophyll/
├── SST_Climatology/
├── Chlorophyll_Climatology/
├── Surface_pH_1770_2100/
└── GBR_pH_2013_2024.csv
```

---

##  Methods

### Pipeline
1. **Ingest & Subset** — Crop global MODIS data to GBR bounding box (142–156°E, 25–9°S)
2. **Data Cleaning** — Z-score for SST; IQR in log-space for Chlorophyll-a
3. **Anomaly Computation** — Monthly value − same-month climatology
4. **Feature Engineering** — Lag features (1–3 months), rolling means (3/6 months), Fourier seasonality
5. **Modeling** — Ridge Regression (RidgeCV), trained on 2014–2024
6. **Validation** — Synthetic 2025–2034 projection

### Models Compared
| Model | Test R² | Notes |
|---|---|---|
| Linear Regression | ≈ −1.43 | Too weak for noisy short series |
| Random Forest | ≈ −0.83 | Overfits with ~120 monthly points |
| XGBoost | ≈ −0.85 (test) | Severe overfitting |
| **Ridge Regression** | **Best** | Stable, interpretable, captures trend 

---

##  How to Run

1. Open the notebook in Google Colab:
   https://colab.research.google.com/drive/1ntVtrcjo6jpb0BoippZLO33UQ636tWRW?usp=sharing

2. Mount Google Drive and place datasets in the correct folders

3. Install dependencies:
```bash
pip install xarray netCDF4 dask numpy pandas scipy matplotlib cartopy cmocean scikit-learn xgboost statsmodels seaborn joblib
```

4. Run cells sequentially

---

##  Key Results

- **Global pH trend:** −0.02 to −0.04/decade (scenario-dependent)
- **GBR pH trend:** −0.047/decade (2013–2024)
- **GBR SST trend:** +0.49 °C/decade (2014–2024)
- **Correlation (pH vs SST anomaly):** −0.24

---

##  References

1. NASA Ocean Color — oceandata.sci.gsfc.nasa.gov/l3
2. NOAA PMEL Ocean Acidification — pmel.noaa.gov/co2
3. Copernicus Marine — marine.copernicus.eu
4. IPCC AR6 WG2 Chapter 3

---

*Completed for academic purposes at the University of Massachusetts Dartmouth.*

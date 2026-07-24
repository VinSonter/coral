import os
import pandas as pd
import mysql.connector

DATASET_DIR = "/Users/vinayaksonter/Desktop/Terms/DataSets/GBR"

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL Password",  # ← PUT YOUR MYSQL PASSWORD HERE
    database="coral_reef_db"
)
cursor = conn.cursor()
print("Connected!\n")

# 1. Load merged monthly data
f = os.path.join(DATASET_DIR, "GBR_merged_monthly_2014_2024.csv")
if os.path.exists(f):
    df = pd.read_csv(f)
    df['Date'] = pd.to_datetime(df['Date'])
    for _, r in df.iterrows():
        cursor.execute(
            "INSERT INTO gbr_monthly (date, ph, sst_anom_c, chl_anom_mg_m3) VALUES (%s,%s,%s,%s) ON DUPLICATE KEY UPDATE ph=VALUES(ph), sst_anom_c=VALUES(sst_anom_c), chl_anom_mg_m3=VALUES(chl_anom_mg_m3)",
            (r['Date'].strftime('%Y-%m-%d'), float(r['pH']) if pd.notna(r['pH']) else None, float(r['sst_anom_C']) if pd.notna(r['sst_anom_C']) else None, float(r['chl_anom_mg_m3']) if pd.notna(r['chl_anom_mg_m3']) else None)
        )
    conn.commit()
    print(f"gbr_monthly: {len(df)} rows loaded")
else:
    print(f"SKIP: {f} not found")

# 2. Load projections
f = os.path.join(DATASET_DIR, "GBR_future_projection_2025_2034.csv")
if os.path.exists(f):
    df = pd.read_csv(f)
    df['Date'] = pd.to_datetime(df['Date'])
    for _, r in df.iterrows():
        cursor.execute(
            "INSERT INTO gbr_projections (date, ph_projected, sst_projected, chl_projected) VALUES (%s,%s,%s,%s) ON DUPLICATE KEY UPDATE ph_projected=VALUES(ph_projected), sst_projected=VALUES(sst_projected), chl_projected=VALUES(chl_projected)",
            (r['Date'].strftime('%Y-%m-%d'), float(r['pH']) if pd.notna(r['pH']) else None, float(r['sst_anom_C']) if pd.notna(r['sst_anom_C']) else None, float(r['chl_anom_mg_m3']) if pd.notna(r['chl_anom_mg_m3']) else None)
        )
    conn.commit()
    print(f"gbr_projections: {len(df)} rows loaded")
else:
    print(f"SKIP: {f} not found")

# 3. Load SST anomaly
f = os.path.join(DATASET_DIR, "GBR_SST_Anomaly_timeseries.csv")
if os.path.exists(f):
    df = pd.read_csv(f)
    df['date'] = pd.to_datetime(df['date'])
    for _, r in df.iterrows():
        cursor.execute(
            "INSERT INTO sst_anomaly (date, sst_anom_c, monthly_file, clim_file) VALUES (%s,%s,%s,%s) ON DUPLICATE KEY UPDATE sst_anom_c=VALUES(sst_anom_c)",
            (r['date'].strftime('%Y-%m-%d'), float(r['sst_anom_C']) if pd.notna(r['sst_anom_C']) else None, str(r['monthly_file']), str(r['clim_file']))
        )
    conn.commit()
    print(f"sst_anomaly: {len(df)} rows loaded")
else:
    print(f"SKIP: {f} not found")

# 4. Load CHL anomaly
f = os.path.join(DATASET_DIR, "GBR_CHL_Anomaly_timeseries.csv")
if os.path.exists(f):
    df = pd.read_csv(f)
    df['date'] = pd.to_datetime(df['date'])
    for _, r in df.iterrows():
        cursor.execute(
            "INSERT INTO chl_anomaly (date, chl_anom_mg_m3, monthly_file, clim_file) VALUES (%s,%s,%s,%s) ON DUPLICATE KEY UPDATE chl_anom_mg_m3=VALUES(chl_anom_mg_m3)",
            (r['date'].strftime('%Y-%m-%d'), float(r['chl_anom_mg_m3']) if pd.notna(r['chl_anom_mg_m3']) else None, str(r['monthly_file']), str(r['clim_file']))
        )
    conn.commit()
    print(f"chl_anomaly: {len(df)} rows loaded")
else:
    print(f"SKIP: {f} not found")

# 5. Load raw pH
f = os.path.join(DATASET_DIR, "GBR_pH_2013_2024.csv")
if os.path.exists(f):
    df = pd.read_csv(f)
    df['Date'] = pd.to_datetime(df['Date'])
    for _, r in df.iterrows():
        cursor.execute(
            "INSERT INTO gbr_ph_raw (date, year, month, latitude, longitude, ph) VALUES (%s,%s,%s,%s,%s,%s) ON DUPLICATE KEY UPDATE ph=VALUES(ph)",
            (r['Date'].strftime('%Y-%m-%d'), int(r['Year']), int(r['Month']), float(r['Latitude']), float(r['Longitude']), float(r['pH']) if pd.notna(r['pH']) else None)
        )
    conn.commit()
    print(f"gbr_ph_raw: {len(df)} rows loaded")
else:
    print(f"SKIP: {f} not found")

# 6. Verify
print("\n--- VERIFICATION ---")
for t in ['gbr_monthly','gbr_projections','sst_anomaly','chl_anomaly','gbr_ph_raw']:
    cursor.execute(f"SELECT COUNT(*) FROM {t}")
    print(f"{t}: {cursor.fetchone()[0]} rows")

conn.close()
print("\nDone!")
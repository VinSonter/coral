CREATE DATABASE IF NOT EXISTS coral_reef_db;
USE coral_reef_db;

CREATE TABLE gbr_monthly (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    ph FLOAT,
    sst_anom_c FLOAT,
    chl_anom_mg_m3 FLOAT,
    UNIQUE KEY unique_date (date)
);

CREATE TABLE gbr_projections (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    ph_projected FLOAT,
    sst_projected FLOAT,
    chl_projected FLOAT,
    UNIQUE KEY unique_date (date)
);

CREATE TABLE sst_anomaly (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    sst_anom_c FLOAT,
    monthly_file VARCHAR(255),
    clim_file VARCHAR(255),
    UNIQUE KEY unique_date (date)
);

CREATE TABLE chl_anomaly (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    chl_anom_mg_m3 FLOAT,
    monthly_file VARCHAR(255),
    clim_file VARCHAR(255),
    UNIQUE KEY unique_date (date)
);

CREATE TABLE gbr_ph_raw (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    year INT,
    month INT,
    latitude FLOAT,
    longitude FLOAT,
    ph FLOAT,
    UNIQUE KEY unique_date (date)
);

CREATE TABLE model_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    model_name VARCHAR(50) NOT NULL,
    target_variable VARCHAR(30) NOT NULL,
    r2_score FLOAT,
    rmse FLOAT,
    mae FLOAT,
    train_start DATE,
    train_end DATE,
    test_start DATE,
    test_end DATE,
    notes TEXT
);

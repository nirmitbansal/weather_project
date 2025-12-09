-- sql/create_tables.sql

CREATE DATABASE IF NOT EXISTS weather_db;
USE weather_db;

CREATE TABLE IF NOT EXISTS weather_raw (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  date DATE,
  city VARCHAR(100),
  raw_temp FLOAT,
  raw_temp_unit VARCHAR(10),
  humidity FLOAT,
  wind_speed FLOAT,
  precipitation FLOAT,
  other_json JSON,
  source VARCHAR(255),
  ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS weather_cleaned (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  date DATE NOT NULL,
  city VARCHAR(100) NOT NULL,
  temp_c FLOAT,
  temp_f FLOAT,
  humidity FLOAT,
  wind_kph FLOAT,
  precipitation_mm FLOAT,
  description VARCHAR(255),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uq_date_city (date, city)
);

CREATE SCHEMA IF NOT EXISTS demandiq;
CREATE TABLE IF NOT EXISTS demandiq.dim_product (product_id STRING NOT NULL, category STRING);
CREATE TABLE IF NOT EXISTS demandiq.dim_store (store_id STRING NOT NULL, region STRING);
-- Grain: one row per date, store and product
CREATE TABLE IF NOT EXISTS demandiq.fact_sales (
  date_key DATE NOT NULL, store_id STRING NOT NULL, product_id STRING NOT NULL,
  units_sold INT64, price NUMERIC, discount_pct FLOAT64, inventory INT64, revenue NUMERIC)
PARTITION BY date_key
CLUSTER BY store_id, product_id;

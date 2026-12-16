-- Full refresh from staging tables, safe to re-run
BEGIN TRANSACTION;
DELETE FROM demandiq.dim_product WHERE TRUE;
INSERT INTO demandiq.dim_product SELECT product_id, category FROM demandiq.stg_dim_product;
DELETE FROM demandiq.dim_store WHERE TRUE;
INSERT INTO demandiq.dim_store SELECT store_id, region FROM demandiq.stg_dim_store;
DELETE FROM demandiq.fact_sales WHERE TRUE;
INSERT INTO demandiq.fact_sales
SELECT date_key, store_id, product_id, units_sold, ROUND(CAST(price AS NUMERIC), 2),
       discount_pct, inventory, ROUND(CAST(revenue AS NUMERIC), 2)
FROM demandiq.stg_fact_sales;
COMMIT TRANSACTION;

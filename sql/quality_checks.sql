ASSERT (SELECT COUNT(*) FROM demandiq.fact_sales) > 0 AS 'fact_sales is empty';
ASSERT NOT EXISTS (SELECT 1 FROM demandiq.fact_sales GROUP BY date_key, store_id, product_id HAVING COUNT(*) > 1) AS 'duplicate rows';
ASSERT NOT EXISTS (SELECT 1 FROM demandiq.fact_sales f LEFT JOIN demandiq.dim_product p USING (product_id) WHERE p.product_id IS NULL) AS 'unknown product';
ASSERT NOT EXISTS (SELECT 1 FROM demandiq.fact_sales f LEFT JOIN demandiq.dim_store s USING (store_id) WHERE s.store_id IS NULL) AS 'unknown store';

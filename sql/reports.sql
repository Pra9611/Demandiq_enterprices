-- Month-on-month revenue growth
WITH monthly AS (
  SELECT DATE_TRUNC(date_key, MONTH) AS month, SUM(revenue) AS revenue
  FROM demandiq.fact_sales GROUP BY month)
SELECT month, revenue,
  ROUND(SAFE_DIVIDE(revenue - LAG(revenue) OVER (ORDER BY month),
                    LAG(revenue) OVER (ORDER BY month)) * 100, 2) AS growth_pct
FROM monthly ORDER BY month;

-- Top 3 products per category
SELECT p.category, f.product_id, SUM(f.revenue) AS revenue
FROM demandiq.fact_sales f JOIN demandiq.dim_product p USING (product_id)
GROUP BY p.category, f.product_id
QUALIFY RANK() OVER (PARTITION BY p.category ORDER BY SUM(f.revenue) DESC) <= 3
ORDER BY p.category, revenue DESC;

-- Running revenue by region
WITH daily AS (
  SELECT s.region, f.date_key, SUM(f.revenue) AS revenue
  FROM demandiq.fact_sales f JOIN demandiq.dim_store s USING (store_id)
  GROUP BY s.region, f.date_key)
SELECT region, date_key, SUM(revenue) OVER (PARTITION BY region ORDER BY date_key) AS running_revenue
FROM daily ORDER BY region, date_key;

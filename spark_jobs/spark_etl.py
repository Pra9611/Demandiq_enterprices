"""PySpark ETL: raw CSV -> star schema Parquet (dimensions + fact)."""
import argparse
from pyspark.sql import SparkSession, functions as F, types as T

SCHEMA = T.StructType([T.StructField(n, t) for n, t in [
    ('date', T.DateType()), ('store_id', T.StringType()), ('product_id', T.StringType()),
    ('category', T.StringType()), ('region', T.StringType()), ('price', T.DoubleType()),
    ('discount_pct', T.DoubleType()), ('competitor_price', T.DoubleType()),
    ('inventory', T.IntegerType()), ('weather_temp', T.DoubleType()),
    ('rainfall_mm', T.DoubleType()), ('holiday_flag', T.IntegerType()),
    ('event_flag', T.IntegerType()), ('units_sold', T.IntegerType()), ('revenue', T.DoubleType())]])
KEYS = ['date', 'store_id', 'product_id']

def main(src, out):
    spark = SparkSession.builder.appName('demandiq-etl').getOrCreate()
    raw = spark.read.csv(src, header=True, schema=SCHEMA, enforceSchema=False)
    valid = raw.dropna(subset=KEYS + ['units_sold', 'price']).filter('units_sold >= 0 AND price > 0')
    clean = valid.dropDuplicates(KEYS).cache()
    print(f'raw={raw.count()} valid={valid.count()} deduplicated={clean.count()}')

    fact = clean.select(F.col('date').alias('date_key'), 'store_id', 'product_id',
                        'units_sold', 'price', 'discount_pct', 'inventory', 'revenue')
    fact.write.mode('overwrite').parquet(f'{out}/fact_sales')
    clean.select('product_id', 'category').distinct().write.mode('overwrite').parquet(f'{out}/dim_product')
    clean.select('store_id', 'region').distinct().write.mode('overwrite').parquet(f'{out}/dim_store')
    spark.stop()

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--src', default='data/raw/retail_demand.csv')
    p.add_argument('--out', default='data/warehouse')
    a = p.parse_args()
    main(a.src, a.out)

"""Load Spark Parquet output into BigQuery, then run SQL transform and checks."""
from pathlib import Path
from google.cloud import bigquery

client = bigquery.Client()

def run(path):
    client.query(Path(path).read_text()).result()

run('sql/schema.sql')
for table in ['dim_product', 'dim_store', 'fact_sales']:
    target = f'demandiq.stg_{table}'
    client.delete_table(target, not_found_ok=True)
    for part in Path(f'data/warehouse/{table}').glob('*.parquet'):
        cfg = bigquery.LoadJobConfig(source_format='PARQUET', write_disposition='WRITE_APPEND')
        with part.open('rb') as f:
            client.load_table_from_file(f, target, job_config=cfg).result()
run('sql/transform.sql')
run('sql/quality_checks.sql')
print('Load and quality checks passed')

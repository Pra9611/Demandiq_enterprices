# Data pipeline
CSV -> PySpark -> Parquet -> BigQuery staging -> star schema -> quality checks -> reports

## Run (Java 17 recommended)
    pip install pyspark==3.5.3 setuptools pandas numpy google-cloud-bigquery
    python scripts/generate_dataset.py --rows 500000
    python spark_jobs/spark_etl.py
    gcloud auth application-default login
    python scripts/load_bigquery.py
Then run sql/reports.sql in the BigQuery console. Enable billing (DML) and set a budget alert.

## Airflow
Copy dags/demandiq_dag.py to your dags folder and set DEMANDIQ_HOME.

## Notes
The data is synthetic. Each run is a full refresh.

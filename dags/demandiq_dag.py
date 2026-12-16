import os
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

ROOT = os.environ.get('DEMANDIQ_HOME', '/opt/demandiq')

with DAG('demandiq_pipeline', start_date=datetime(2026, 1, 1), schedule='@daily', catchup=False,
         max_active_runs=1, default_args={'retries': 2, 'retry_delay': timedelta(minutes=5)}) as dag:
    etl = BashOperator(task_id='spark_etl', bash_command=f'cd {ROOT} && python spark_jobs/spark_etl.py')
    load = BashOperator(task_id='load_and_check', bash_command=f'cd {ROOT} && python scripts/load_bigquery.py')
    etl >> load

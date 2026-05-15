from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from scripts.etl import run_etl

default_args = {
    'owner': 'kamran',
    'start_date': datetime(2024, 1, 1)
}

with DAG(
    dag_id='job_etl_pipeline',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    etl_task = PythonOperator(
        task_id='run_etl',
        python_callable=run_etl
    )